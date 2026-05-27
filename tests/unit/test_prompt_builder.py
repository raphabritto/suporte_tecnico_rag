import pytest

from app.domain.models import SearchResult
from app.prompts.prompt_builder import PromptBuilder


@pytest.fixture
def builder() -> PromptBuilder:
    return PromptBuilder()


def test_prompt_contains_all_titles(
    builder: PromptBuilder, three_search_results: list[SearchResult]
) -> None:
    prompt = builder.build_rag_prompt("query teste", three_search_results)
    for result in three_search_results:
        assert result.article.titulo in prompt


def test_prompt_contains_all_categories(
    builder: PromptBuilder, three_search_results: list[SearchResult]
) -> None:
    prompt = builder.build_rag_prompt("query teste", three_search_results)
    for result in three_search_results:
        assert result.article.categoria in prompt


def test_prompt_contains_query(
    builder: PromptBuilder, three_search_results: list[SearchResult]
) -> None:
    query = "Erro de autenticação ORA-01017"
    prompt = builder.build_rag_prompt(query, three_search_results)
    assert query in prompt


def test_prompt_empty_context_generates_valid_prompt(builder: PromptBuilder) -> None:
    prompt = builder.build_rag_prompt("alguma query", [])
    assert "alguma query" in prompt
    assert len(prompt) > 0


def test_prompt_score_format(
    builder: PromptBuilder, sample_search_result: SearchResult
) -> None:
    prompt = builder.build_rag_prompt("query", [sample_search_result])
    assert f"{sample_search_result.score:.4f}" in prompt


def test_format_context_numbering(
    builder: PromptBuilder, three_search_results: list[SearchResult]
) -> None:
    prompt = builder.build_rag_prompt("query", three_search_results)
    assert "[Documento 1]" in prompt
    assert "[Documento 2]" in prompt
    assert "[Documento 3]" in prompt


def test_prompt_without_context_does_not_contain_documento(
    builder: PromptBuilder,
) -> None:
    prompt = builder.build_rag_prompt("query", [])
    assert "[Documento" not in prompt


def test_single_document_prompt(
    builder: PromptBuilder, sample_search_result: SearchResult
) -> None:
    prompt = builder.build_rag_prompt("pergunta", [sample_search_result])
    assert sample_search_result.article.titulo in prompt
    assert "[Documento 1]" in prompt
    assert "[Documento 2]" not in prompt
