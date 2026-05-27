import time

import httpx
from loguru import logger

from app.config import get_settings
from app.domain.models import LLMResponse


class OllamaAdapter:
    def __init__(self) -> None:
        self._settings = get_settings()

    def generate(self, prompt: str) -> LLMResponse:
        url = f"{self._settings.ollama_host}/api/generate"
        payload = {
            "model": self._settings.ollama_model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": self._settings.ollama_temperature},
        }

        logger.debug(
            f"Ollama request | model={self._settings.ollama_model} | "
            f"prompt_preview={prompt[:200]!r}"
        )

        start = time.monotonic()
        with httpx.Client(timeout=self._settings.ollama_timeout) as client:
            response = client.post(url, json=payload)
            response.raise_for_status()

        duration_ms = int((time.monotonic() - start) * 1000)
        data = response.json()
        content: str = data.get("response", "")

        logger.info(
            f"Ollama response | model={self._settings.ollama_model} | duration_ms={duration_ms}"
        )

        return LLMResponse(
            content=content,
            model=self._settings.ollama_model,
            duration_ms=duration_ms,
        )
