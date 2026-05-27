import time

from loguru import logger

from app.domain.models import IngestionReport, SupportArticle
from app.embeddings.protocols import EmbeddingModel
from app.embeddings.utils import format_article_for_embedding
from app.infrastructure.sqlite_repository import SQLiteRepository
from app.infrastructure.weaviate_adapter import WeaviateAdapter


class IngestionPipeline:
    def __init__(
        self,
        repository: SQLiteRepository,
        weaviate: WeaviateAdapter,
        embedding_model: EmbeddingModel,
    ) -> None:
        self._repo = repository
        self._weaviate = weaviate
        self._embedding = embedding_model

    def run(self) -> IngestionReport:
        start = time.monotonic()
        errors: list[str] = []
        indexed = 0

        articles: list[SupportArticle] = self._repo.get_all()
        logger.info(f"Lidos {len(articles)} artigos do SQLite")

        if not self._weaviate.collection_exists():
            self._weaviate.create_collection()
        else:
            logger.info("Collection já existe, pulando criação")

        texts = [format_article_for_embedding(a) for a in articles]
        try:
            vectors = self._embedding.embed_batch(texts)
        except Exception as e:
            msg = f"Falha ao gerar embeddings em batch: {e}"
            logger.error(msg)
            return IngestionReport(
                total_articles=len(articles),
                indexed=0,
                failed=len(articles),
                duration_seconds=time.monotonic() - start,
                embedding_model=self._embedding.model_name,
                errors=[msg],
            )

        articles_to_index: list[SupportArticle] = []
        vectors_to_index: list[list[float]] = []

        for i, (article, vector) in enumerate(zip(articles, vectors, strict=True)):
            try:
                articles_to_index.append(article)
                vectors_to_index.append(vector)
                if (i + 1) % 5 == 0:
                    logger.info(f"Preparados {i + 1}/{len(articles)} artigos")
            except Exception as e:
                msg = f"Erro no artigo id={article.id}: {e}"
                logger.error(msg)
                errors.append(msg)

        try:
            self._weaviate.index_batch(articles_to_index, vectors_to_index)
            indexed = len(articles_to_index)
        except Exception as e:
            msg = f"Erro ao indexar batch no Weaviate: {e}"
            logger.error(msg)
            errors.append(msg)

        duration = time.monotonic() - start
        return IngestionReport(
            total_articles=len(articles),
            indexed=indexed,
            failed=len(articles) - indexed,
            duration_seconds=round(duration, 3),
            embedding_model=self._embedding.model_name,
            errors=errors,
        )
