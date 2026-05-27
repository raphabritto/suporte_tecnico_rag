
from app.domain.models import SupportArticle
from app.embeddings.minilm_model import MiniLMEmbeddingModel
from app.infrastructure.weaviate_adapter import WeaviateAdapter
from tests.integration.conftest import skip_if_no_integration


@skip_if_no_integration
def test_create_collection_exists(weaviate_adapter: WeaviateAdapter) -> None:
    weaviate_adapter.create_collection()
    assert weaviate_adapter.collection_exists() is True


@skip_if_no_integration
def test_index_batch_and_search(
    weaviate_adapter: WeaviateAdapter,
    sample_articles: list[SupportArticle],
    embedding_model: MiniLMEmbeddingModel,
) -> None:
    weaviate_adapter.create_collection()

    texts = [f"{a.titulo} {a.conteudo}" for a in sample_articles]
    vectors = embedding_model.embed_batch(texts)
    weaviate_adapter.index_batch(sample_articles, vectors)

    query_vector = embedding_model.embed_text("erro técnico de configuração")
    results = weaviate_adapter.hybrid_search(
        query_vector=query_vector,
        query_text="erro técnico de configuração",
        top_k=3,
        alpha=0.5,
    )
    assert len(results) > 0
    assert len(results) <= 3


@skip_if_no_integration
def test_hybrid_search_scores_positive(
    weaviate_adapter: WeaviateAdapter,
    sample_articles: list[SupportArticle],
    embedding_model: MiniLMEmbeddingModel,
) -> None:
    weaviate_adapter.create_collection()
    texts = [f"{a.titulo} {a.conteudo}" for a in sample_articles]
    vectors = embedding_model.embed_batch(texts)
    weaviate_adapter.index_batch(sample_articles, vectors)

    query_vector = embedding_model.embed_text("erro técnico")
    results = weaviate_adapter.hybrid_search(
        query_vector=query_vector,
        query_text="erro técnico",
        top_k=3,
        alpha=0.5,
    )
    for result in results:
        assert result.score >= 0.0


@skip_if_no_integration
def test_hybrid_search_top_k_respected(
    weaviate_adapter: WeaviateAdapter,
    sample_articles: list[SupportArticle],
    embedding_model: MiniLMEmbeddingModel,
) -> None:
    weaviate_adapter.create_collection()
    texts = [f"{a.titulo} {a.conteudo}" for a in sample_articles]
    vectors = embedding_model.embed_batch(texts)
    weaviate_adapter.index_batch(sample_articles, vectors)

    query_vector = embedding_model.embed_text("erro")
    results = weaviate_adapter.hybrid_search(
        query_vector=query_vector,
        query_text="erro",
        top_k=2,
        alpha=0.5,
    )
    assert len(results) <= 2


@skip_if_no_integration
def test_ranks_are_sequential(
    weaviate_adapter: WeaviateAdapter,
    sample_articles: list[SupportArticle],
    embedding_model: MiniLMEmbeddingModel,
) -> None:
    weaviate_adapter.create_collection()
    texts = [f"{a.titulo} {a.conteudo}" for a in sample_articles]
    vectors = embedding_model.embed_batch(texts)
    weaviate_adapter.index_batch(sample_articles, vectors)

    query_vector = embedding_model.embed_text("erro técnico")
    results = weaviate_adapter.hybrid_search(
        query_vector=query_vector,
        query_text="erro técnico",
        top_k=3,
        alpha=0.5,
    )
    ranks = [r.rank for r in results]
    assert ranks == list(range(1, len(results) + 1))


@skip_if_no_integration
def test_delete_collection(weaviate_adapter: WeaviateAdapter) -> None:
    weaviate_adapter.create_collection()
    assert weaviate_adapter.collection_exists() is True
    weaviate_adapter.delete_collection()
    assert weaviate_adapter.collection_exists() is False
