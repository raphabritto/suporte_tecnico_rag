from typing import Protocol, runtime_checkable


@runtime_checkable
class EmbeddingModel(Protocol):
    @property
    def model_name(self) -> str: ...

    def embed_text(self, text: str) -> list[float]: ...

    def embed_batch(self, texts: list[str]) -> list[list[float]]: ...
