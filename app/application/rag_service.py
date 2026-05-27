from __future__ import annotations

import time

from loguru import logger

from app.config import get_settings
from app.domain.models import RAGResponse, SearchResult
from app.embeddings.protocols import EmbeddingModel
from app.infrastructure.weaviate_adapter import WeaviateAdapter
from app.llm.ollama_adapter import OllamaAdapter
from app.prompts.prompt_builder import PromptBuilder


class RAGService:
    def __init__(
        self,
        weaviate: WeaviateAdapter,
        embedding_model: EmbeddingModel,
        ollama: OllamaAdapter,
        prompt_builder: PromptBuilder,
    ) -> None:
        self._weaviate = weaviate
        self._embedding = embedding_model
        self._ollama = ollama
        self._prompt_builder = prompt_builder
        self._settings = get_settings()

    def query(
        self,
        user_query: str,
        top_k: int | None = None,
        alpha: float | None = None,
    ) -> RAGResponse:
        k = top_k if top_k is not None else self._settings.top_k
        a = alpha if alpha is not None else self._settings.hybrid_alpha

        total_start = time.monotonic()

        query_vector = self._embedding.embed_text(user_query)

        retrieval_start = time.monotonic()
        retrieved_docs: list[SearchResult] = self._weaviate.hybrid_search(
            query_vector=query_vector,
            query_text=user_query,
            top_k=k,
            alpha=a,
        )
        retrieval_time_ms = int((time.monotonic() - retrieval_start) * 1000)

        final_prompt = self._prompt_builder.build_rag_prompt(
            query=user_query,
            context_docs=retrieved_docs,
        )

        llm_start = time.monotonic()
        llm_response = self._ollama.generate(final_prompt)
        llm_time_ms = int((time.monotonic() - llm_start) * 1000)

        total_time_ms = int((time.monotonic() - total_start) * 1000)

        logger.info(
            "RAG query concluída",
            extra={
                "query": user_query,
                "embedding": self._embedding.model_name,
                "top_k": k,
                "retrieval_time_ms": retrieval_time_ms,
                "llm_time_ms": llm_time_ms,
            },
        )

        return RAGResponse(
            query=user_query,
            answer=llm_response.content,
            retrieved_docs=retrieved_docs,
            final_prompt=final_prompt,
            embedding_model=self._embedding.model_name,
            retrieval_time_ms=retrieval_time_ms,
            llm_time_ms=llm_time_ms,
            total_time_ms=total_time_ms,
        )
