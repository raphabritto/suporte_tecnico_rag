from loguru import logger
from sentence_transformers import SentenceTransformer


class MiniLMEmbeddingModel:
    def __init__(self, model_id: str = "all-MiniLM-L6-v2") -> None:
        self._model_id = model_id
        self._model: SentenceTransformer | None = None

    @property
    def model_name(self) -> str:
        return self._model_id

    def _load(self) -> SentenceTransformer:
        if self._model is None:
            logger.info(f"Carregando modelo {self._model_id}...")
            self._model = SentenceTransformer(self._model_id)
            logger.info(f"Modelo {self._model_id} carregado")
        return self._model

    def embed_text(self, text: str) -> list[float]:
        model = self._load()
        vector = model.encode(text, normalize_embeddings=True)
        return vector.tolist()  # type: ignore[return-value]

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        model = self._load()
        logger.info(f"Gerando embeddings para {len(texts)} textos com {self._model_id}")
        vectors = model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
        return vectors.tolist()  # type: ignore[return-value]
