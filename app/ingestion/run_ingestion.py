import sys

from loguru import logger

from app.config import get_settings
from app.embeddings.factory import get_embedding_model
from app.infrastructure.sqlite_repository import SQLiteRepository
from app.infrastructure.weaviate_adapter import WeaviateAdapter
from app.ingestion.ingestion_pipeline import IngestionPipeline


def main() -> None:
    settings = get_settings()
    logger.info(
        f"Iniciando ingestão | embedding={settings.embedding_model} | db={settings.sqlite_path}"
    )

    repo = SQLiteRepository()
    embedding_model = get_embedding_model(settings.embedding_model)

    with WeaviateAdapter() as weaviate:
        pipeline = IngestionPipeline(
            repository=repo,
            weaviate=weaviate,
            embedding_model=embedding_model,
        )
        report = pipeline.run()

    logger.info(
        "Ingestão concluída",
        extra={
            "total_articles": report.total_articles,
            "indexed": report.indexed,
            "failed": report.failed,
            "duration_seconds": report.duration_seconds,
            "embedding_model": report.embedding_model,
            "errors": report.errors,
        },
    )

    if report.failed > 0:
        logger.error(f"{report.failed} artigos não foram indexados.")
        sys.exit(1)


if __name__ == "__main__":
    main()
