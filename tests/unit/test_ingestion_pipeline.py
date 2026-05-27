from datetime import datetime
from unittest.mock import MagicMock

import pytest

from app.domain.models import IngestionReport, SupportArticle
from app.ingestion.ingestion_pipeline import IngestionPipeline


@pytest.fixture
def articles() -> list[SupportArticle]:
    return [
        SupportArticle(
            id=i,
            titulo=f"Artigo {i}",
            conteudo=f"Conteúdo técnico {i}",
            categoria="Banco de Dados",
            data_atualizacao=datetime(2026, 1, 1),
        )
        for i in range(1, 4)
    ]


@pytest.fixture
def mock_repo(articles: list[SupportArticle]) -> MagicMock:
    mock = MagicMock()
    mock.get_all.return_value = articles
    return mock


@pytest.fixture
def mock_weaviate() -> MagicMock:
    mock = MagicMock()
    mock.collection_exists.return_value = False
    return mock


@pytest.fixture
def mock_embedding() -> MagicMock:
    mock = MagicMock()
    mock.embed_batch.return_value = [[0.1] * 384] * 3
    mock.model_name = "all-MiniLM-L6-v2"
    return mock


@pytest.fixture
def pipeline(
    mock_repo: MagicMock,
    mock_weaviate: MagicMock,
    mock_embedding: MagicMock,
) -> IngestionPipeline:
    return IngestionPipeline(
        repository=mock_repo,
        weaviate=mock_weaviate,
        embedding_model=mock_embedding,
    )


def test_run_reads_all_articles(
    pipeline: IngestionPipeline, mock_repo: MagicMock
) -> None:
    pipeline.run()
    mock_repo.get_all.assert_called_once()


def test_run_creates_collection_when_not_exists(
    pipeline: IngestionPipeline, mock_weaviate: MagicMock
) -> None:
    mock_weaviate.collection_exists.return_value = False
    pipeline.run()
    mock_weaviate.create_collection.assert_called_once()


def test_run_skips_collection_creation_when_exists(
    pipeline: IngestionPipeline, mock_weaviate: MagicMock
) -> None:
    mock_weaviate.collection_exists.return_value = True
    pipeline.run()
    mock_weaviate.create_collection.assert_not_called()


def test_run_report_indexed_matches_articles(
    pipeline: IngestionPipeline,
    articles: list[SupportArticle],
) -> None:
    report = pipeline.run()
    assert isinstance(report, IngestionReport)
    assert report.total_articles == len(articles)
    assert report.indexed == len(articles)
    assert report.failed == 0


def test_run_report_contains_embedding_model(
    pipeline: IngestionPipeline, mock_embedding: MagicMock
) -> None:
    report = pipeline.run()
    assert report.embedding_model == mock_embedding.model_name


def test_run_handles_embed_batch_error(
    mock_repo: MagicMock,
    mock_weaviate: MagicMock,
    mock_embedding: MagicMock,
    articles: list[SupportArticle],
) -> None:
    mock_embedding.embed_batch.side_effect = RuntimeError("Modelo indisponível")
    pipeline = IngestionPipeline(
        repository=mock_repo,
        weaviate=mock_weaviate,
        embedding_model=mock_embedding,
    )
    report = pipeline.run()
    assert report.failed == len(articles)
    assert len(report.errors) > 0
