
from app.config import get_settings
from app.llm.ollama_adapter import OllamaAdapter
from tests.integration.conftest import skip_if_no_integration


@skip_if_no_integration
def test_generate_returns_non_empty_response(ollama_adapter: OllamaAdapter) -> None:
    response = ollama_adapter.generate("Responda apenas: ok")
    assert response.content
    assert len(response.content) > 0


@skip_if_no_integration
def test_generate_response_model_matches_config(ollama_adapter: OllamaAdapter) -> None:
    response = ollama_adapter.generate("Responda apenas: ok")
    assert response.model == get_settings().ollama_model


@skip_if_no_integration
def test_generate_duration_positive(ollama_adapter: OllamaAdapter) -> None:
    response = ollama_adapter.generate("Responda apenas: ok")
    assert response.duration_ms > 0
