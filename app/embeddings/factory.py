from __future__ import annotations

from loguru import logger

from app.config import get_settings
from app.embeddings.bge_model import BGEEmbeddingModel
from app.embeddings.minilm_model import MiniLMEmbeddingModel
from app.embeddings.protocols import EmbeddingModel


def get_embedding_model(model_name: str | None = None) -> EmbeddingModel:
    name = model_name or get_settings().embedding_model
    settings = get_settings()

    if name == "bge-m3":
        logger.info(f"Instanciando modelo BGE-M3: {settings.embedding_model_bge}")
        return BGEEmbeddingModel(model_id=settings.embedding_model_bge)
    elif name == "all-minilm-l6-v2":
        logger.info(f"Instanciando modelo MiniLM: {settings.embedding_model_minilm}")
        return MiniLMEmbeddingModel(model_id=settings.embedding_model_minilm)
    else:
        raise ValueError(
            f"Modelo de embedding desconhecido: '{name}'. "
            "Opções válidas: 'bge-m3', 'all-minilm-l6-v2'"
        )
