import os
import uuid
from datetime import datetime

import pytest

from app.domain.models import SupportArticle
from app.embeddings.minilm_model import MiniLMEmbeddingModel
from app.infrastructure.weaviate_adapter import WeaviateAdapter
from app.llm.ollama_adapter import OllamaAdapter

INTEGRATION = bool(os.getenv("INTEGRATION_TESTS"))
skip_if_no_integration = pytest.mark.skipif(
    not INTEGRATION,
    reason="INTEGRATION_TESTS env var não definida",
)


@pytest.fixture
def collection_name() -> str:
    return f"TestArticles_{uuid.uuid4().hex[:8]}"


@pytest.fixture
def weaviate_adapter(collection_name: str) -> WeaviateAdapter:  # type: ignore[misc]

    adapter = WeaviateAdapter()
    adapter.connect()
    # Override collection name for isolation
    adapter._settings.__class__.__dict__  # noqa: B018
    original_collection = adapter._settings.weaviate_collection

    # Monkey-patch the collection name for test isolation
    object.__setattr__(adapter._settings, "weaviate_collection", collection_name)

    yield adapter  # type: ignore[misc]

    try:
        if adapter.collection_exists():
            adapter.delete_collection()
    finally:
        object.__setattr__(adapter._settings, "weaviate_collection", original_collection)
        adapter.disconnect()


@pytest.fixture
def ollama_adapter() -> OllamaAdapter:
    return OllamaAdapter()


@pytest.fixture
def embedding_model() -> MiniLMEmbeddingModel:
    return MiniLMEmbeddingModel()


@pytest.fixture
def sample_articles() -> list[SupportArticle]:
    return [
        SupportArticle(
            id=i,
            titulo=f"Erro Técnico {i}: Código de falha sistemática",
            conteudo=f"Descrição técnica detalhada do erro número {i}. Causa: configuração incorreta. "
                     f"Solução: verificar parâmetros e reiniciar o serviço afetado.",
            categoria="Banco de Dados" if i % 2 == 0 else "Rede",
            data_atualizacao=datetime(2026, 1, i),
        )
        for i in range(1, 6)
    ]
