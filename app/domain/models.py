from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class SupportArticle:
    id: int
    titulo: str
    conteudo: str
    categoria: str
    data_atualizacao: datetime


@dataclass
class SearchResult:
    article: SupportArticle
    score: float
    rank: int


@dataclass
class IngestionReport:
    total_articles: int
    indexed: int
    failed: int
    duration_seconds: float
    embedding_model: str
    errors: list[str] = field(default_factory=list)


@dataclass
class LLMResponse:
    content: str
    model: str
    duration_ms: int


@dataclass
class RAGResponse:
    query: str
    answer: str
    retrieved_docs: list[SearchResult]
    final_prompt: str
    embedding_model: str
    retrieval_time_ms: int
    llm_time_ms: int
    total_time_ms: int
