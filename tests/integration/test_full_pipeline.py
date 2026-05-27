
from app.application.rag_service import RAGService
from app.domain.models import RAGResponse, SupportArticle
from app.embeddings.minilm_model import MiniLMEmbeddingModel
from app.infrastructure.weaviate_adapter import WeaviateAdapter
from app.llm.ollama_adapter import OllamaAdapter
from app.prompts.prompt_builder import PromptBuilder
from tests.integration.conftest import skip_if_no_integration


def _build_service(
    weaviate: WeaviateAdapter,
    embedding: MiniLMEmbeddingModel,
    ollama: OllamaAdapter,
) -> RAGService:
    return RAGService(
        weaviate=weaviate,
        embedding_model=embedding,
        ollama=ollama,
        prompt_builder=PromptBuilder(),
    )


def _index_articles(
    weaviate: WeaviateAdapter,
    embedding: MiniLMEmbeddingModel,
    articles: list[SupportArticle],
) -> None:
    weaviate.create_collection()
    texts = [f"{a.titulo} {a.conteudo}" for a in articles]
    vectors = embedding.embed_batch(texts)
    weaviate.index_batch(articles, vectors)


@skip_if_no_integration
def test_full_pipeline_returns_rag_response(
    weaviate_adapter: WeaviateAdapter,
    embedding_model: MiniLMEmbeddingModel,
    ollama_adapter: OllamaAdapter,
    sample_articles: list[SupportArticle],
) -> None:
    _index_articles(weaviate_adapter, embedding_model, sample_articles)
    service = _build_service(weaviate_adapter, embedding_model, ollama_adapter)
    response = service.query("erro técnico de configuração")
    assert isinstance(response, RAGResponse)
    assert response.answer


@skip_if_no_integration
def test_full_pipeline_retrieved_docs_limit(
    weaviate_adapter: WeaviateAdapter,
    embedding_model: MiniLMEmbeddingModel,
    ollama_adapter: OllamaAdapter,
    sample_articles: list[SupportArticle],
) -> None:
    _index_articles(weaviate_adapter, embedding_model, sample_articles)
    service = _build_service(weaviate_adapter, embedding_model, ollama_adapter)
    response = service.query("erro técnico", top_k=3)
    assert len(response.retrieved_docs) <= 3


@skip_if_no_integration
def test_full_pipeline_prompt_contains_doc_titles(
    weaviate_adapter: WeaviateAdapter,
    embedding_model: MiniLMEmbeddingModel,
    ollama_adapter: OllamaAdapter,
    sample_articles: list[SupportArticle],
) -> None:
    _index_articles(weaviate_adapter, embedding_model, sample_articles)
    service = _build_service(weaviate_adapter, embedding_model, ollama_adapter)
    response = service.query("erro técnico de configuração")
    for doc in response.retrieved_docs:
        assert doc.article.titulo in response.final_prompt
