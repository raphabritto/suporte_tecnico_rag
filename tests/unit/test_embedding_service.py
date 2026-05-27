import pytest

from app.domain.models import SupportArticle
from app.embeddings.bge_model import BGEEmbeddingModel
from app.embeddings.factory import get_embedding_model
from app.embeddings.minilm_model import MiniLMEmbeddingModel
from app.embeddings.utils import format_article_for_embedding


def test_factory_returns_bge_model() -> None:
    model = get_embedding_model("bge-m3")
    assert isinstance(model, BGEEmbeddingModel)


def test_factory_returns_minilm_model() -> None:
    model = get_embedding_model("all-minilm-l6-v2")
    assert isinstance(model, MiniLMEmbeddingModel)


def test_factory_raises_for_unknown_model() -> None:
    with pytest.raises(ValueError, match="desconhecido"):
        get_embedding_model("modelo-invalido")


def test_format_article_contains_title(sample_article: SupportArticle) -> None:
    text = format_article_for_embedding(sample_article)
    assert sample_article.titulo in text


def test_format_article_contains_category(sample_article: SupportArticle) -> None:
    text = format_article_for_embedding(sample_article)
    assert sample_article.categoria in text


def test_format_article_contains_content(sample_article: SupportArticle) -> None:
    text = format_article_for_embedding(sample_article)
    assert sample_article.conteudo in text


def test_format_article_follows_prd_format(sample_article: SupportArticle) -> None:
    text = format_article_for_embedding(sample_article)
    assert text.startswith("Título:")
    assert "Categoria:" in text
    assert "Conteúdo:" in text


def test_bge_model_name() -> None:
    model = BGEEmbeddingModel(model_id="BAAI/bge-m3")
    assert model.model_name == "BAAI/bge-m3"


def test_minilm_model_name() -> None:
    model = MiniLMEmbeddingModel(model_id="all-MiniLM-L6-v2")
    assert model.model_name == "all-MiniLM-L6-v2"
