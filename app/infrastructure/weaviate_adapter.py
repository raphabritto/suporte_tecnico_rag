from __future__ import annotations

from types import TracebackType

import weaviate
import weaviate.classes as wvc
from loguru import logger
from weaviate.client import WeaviateClient
from weaviate.collections import Collection

from app.config import get_settings
from app.domain.models import SearchResult, SupportArticle


class WeaviateAdapter:
    def __init__(self) -> None:
        self._settings = get_settings()
        self._client: WeaviateClient | None = None

    def connect(self) -> None:
        self._client = weaviate.connect_to_local(
            host=self._settings.weaviate_host,
            port=self._settings.weaviate_port,
        )
        logger.info(
            f"Conectado ao Weaviate em {self._settings.weaviate_host}:{self._settings.weaviate_port}"
        )

    def disconnect(self) -> None:
        if self._client:
            self._client.close()
            self._client = None
            logger.info("Desconectado do Weaviate")

    def __enter__(self) -> WeaviateAdapter:
        self.connect()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        self.disconnect()

    def _collection(self) -> Collection:  # type: ignore[type-arg]
        if not self._client:
            raise RuntimeError("WeaviateAdapter não conectado. Use connect() ou context manager.")
        return self._client.collections.get(self._settings.weaviate_collection)

    def collection_exists(self) -> bool:
        if not self._client:
            raise RuntimeError("WeaviateAdapter não conectado.")
        return self._client.collections.exists(self._settings.weaviate_collection)

    def create_collection(self) -> None:
        if not self._client:
            raise RuntimeError("WeaviateAdapter não conectado.")
        self._client.collections.create(
            name=self._settings.weaviate_collection,
            vectorizer_config=wvc.config.Configure.Vectorizer.none(),
            properties=[
                wvc.config.Property(
                    name="article_id",
                    data_type=wvc.config.DataType.INT,
                ),
                wvc.config.Property(
                    name="titulo",
                    data_type=wvc.config.DataType.TEXT,
                ),
                wvc.config.Property(
                    name="conteudo",
                    data_type=wvc.config.DataType.TEXT,
                ),
                wvc.config.Property(
                    name="categoria",
                    data_type=wvc.config.DataType.TEXT,
                ),
                wvc.config.Property(
                    name="data_atualizacao",
                    data_type=wvc.config.DataType.TEXT,
                ),
            ],
        )
        logger.info(f"Collection '{self._settings.weaviate_collection}' criada")

    def delete_collection(self) -> None:
        if not self._client:
            raise RuntimeError("WeaviateAdapter não conectado.")
        self._client.collections.delete(self._settings.weaviate_collection)
        logger.info(f"Collection '{self._settings.weaviate_collection}' deletada")

    def index_document(self, article: SupportArticle, vector: list[float]) -> None:
        col = self._collection()
        col.data.insert(
            properties={
                "article_id": article.id,
                "titulo": article.titulo,
                "conteudo": article.conteudo,
                "categoria": article.categoria,
                "data_atualizacao": article.data_atualizacao.isoformat(),
            },
            vector=vector,
        )

    def index_batch(
        self, articles: list[SupportArticle], vectors: list[list[float]]
    ) -> None:
        col = self._collection()
        with col.batch.dynamic() as batch:
            for article, vector in zip(articles, vectors, strict=True):
                batch.add_object(
                    properties={
                        "article_id": article.id,
                        "titulo": article.titulo,
                        "conteudo": article.conteudo,
                        "categoria": article.categoria,
                        "data_atualizacao": article.data_atualizacao.isoformat(),
                    },
                    vector=vector,
                )
        logger.info(f"{len(articles)} documentos indexados no Weaviate")

    def hybrid_search(
        self,
        query_vector: list[float],
        query_text: str,
        top_k: int,
        alpha: float,
    ) -> list[SearchResult]:
        col = self._collection()
        response = col.query.hybrid(
            query=query_text,
            vector=query_vector,
            alpha=alpha,
            limit=top_k,
            return_metadata=wvc.query.MetadataQuery(score=True),
        )
        results: list[SearchResult] = []
        for rank, obj in enumerate(response.objects, start=1):
            props = obj.properties
            article = SupportArticle(
                id=int(props.get("article_id", 0)),  # type: ignore[arg-type]
                titulo=str(props.get("titulo", "")),
                conteudo=str(props.get("conteudo", "")),
                categoria=str(props.get("categoria", "")),
                data_atualizacao=__import__("datetime").datetime.fromisoformat(
                    str(props.get("data_atualizacao", "2000-01-01"))
                ),
            )
            score = float(obj.metadata.score or 0.0) if obj.metadata else 0.0
            results.append(SearchResult(article=article, score=score, rank=rank))
        return results
