from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # Weaviate
    weaviate_host: str = "localhost"
    weaviate_port: int = 8080
    weaviate_collection: str = "SupportArticles"

    # Ollama
    ollama_host: str = "http://localhost:11434"
    ollama_model: str = "qwen3:8b"
    ollama_temperature: float = 0.0
    ollama_timeout: int = 120

    # Embeddings
    embedding_model: Literal["bge-m3", "all-minilm-l6-v2"] = "bge-m3"
    embedding_model_bge: str = "BAAI/bge-m3"
    embedding_model_minilm: str = "all-MiniLM-L6-v2"

    # Retrieval
    top_k: int = 3
    hybrid_alpha: float = 0.5

    # SQLite
    sqlite_path: str = "data/support.db"


@lru_cache
def get_settings() -> Settings:
    return Settings()
