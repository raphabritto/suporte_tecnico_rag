from unittest.mock import MagicMock

import pytest

from app.application.rag_service import RAGService
from app.domain.models import LLMResponse, RAGResponse, SearchResult
from app.prompts.prompt_builder import PromptBuilder


@pytest.fixture
def mock_weaviate(three_search_results: list[SearchResult]) -> MagicMock:
    mock = MagicMock()
    mock.hybrid_search.return_value = three_search_results
    return mock


@pytest.fixture
def mock_embedding() -> MagicMock:
    mock = MagicMock()
    mock.embed_text.return_value = [0.1] * 384
    mock.model_name = "all-MiniLM-L6-v2"
    return mock


@pytest.fixture
def mock_ollama() -> MagicMock:
    mock = MagicMock()
    mock.generate.return_value = LLMResponse(
        content="Resposta técnica gerada pelo LLM.",
        model="qwen3:8b",
        duration_ms=1200,
    )
    return mock


@pytest.fixture
def rag_service(
    mock_weaviate: MagicMock,
    mock_embedding: MagicMock,
    mock_ollama: MagicMock,
) -> RAGService:
    return RAGService(
        weaviate=mock_weaviate,
        embedding_model=mock_embedding,
        ollama=mock_ollama,
        prompt_builder=PromptBuilder(),
    )


def test_query_returns_rag_response(
    rag_service: RAGService, three_search_results: list[SearchResult]
) -> None:
    response = rag_service.query("erro de autenticação")
    assert isinstance(response, RAGResponse)


def test_query_response_has_all_fields(rag_service: RAGService) -> None:
    response = rag_service.query("erro de autenticação")
    assert response.query == "erro de autenticação"
    assert response.answer
    assert response.retrieved_docs
    assert response.final_prompt
    assert response.embedding_model
    assert response.retrieval_time_ms >= 0
    assert response.llm_time_ms >= 0
    assert response.total_time_ms >= 0


def test_embed_text_called_once(
    rag_service: RAGService, mock_embedding: MagicMock
) -> None:
    rag_service.query("alguma query")
    mock_embedding.embed_text.assert_called_once_with("alguma query")


def test_hybrid_search_called_with_embedding_vector(
    rag_service: RAGService,
    mock_weaviate: MagicMock,
    mock_embedding: MagicMock,
) -> None:
    expected_vector = [0.1] * 384
    rag_service.query("alguma query")
    call_args = mock_weaviate.hybrid_search.call_args
    assert call_args.kwargs["query_vector"] == expected_vector


def test_query_empty_retrieval_still_returns_response(
    mock_weaviate: MagicMock,
    mock_embedding: MagicMock,
    mock_ollama: MagicMock,
) -> None:
    mock_weaviate.hybrid_search.return_value = []
    service = RAGService(
        weaviate=mock_weaviate,
        embedding_model=mock_embedding,
        ollama=mock_ollama,
        prompt_builder=PromptBuilder(),
    )
    response = service.query("pergunta sem contexto")
    assert isinstance(response, RAGResponse)
    assert response.retrieved_docs == []


def test_query_passes_alpha_to_hybrid_search(
    rag_service: RAGService, mock_weaviate: MagicMock
) -> None:
    rag_service.query("query", alpha=0.8)
    call_args = mock_weaviate.hybrid_search.call_args
    assert call_args.kwargs["alpha"] == 0.8
