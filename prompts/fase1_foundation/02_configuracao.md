# Prompt 1.2 — Camada de Configuração

## Contexto
Projeto `suporte_tecnico_rag`. Estrutura de pastas criada no passo anterior.
Usar Pydantic Settings para centralizar toda configuração via variáveis de ambiente.

## Prompt

Crie a camada de configuração do projeto em `app/config/settings.py`.

Use Pydantic Settings (BaseSettings) com as seguintes configurações:

**Weaviate:**
- WEAVIATE_HOST: str = "localhost"
- WEAVIATE_PORT: int = 8080
- WEAVIATE_COLLECTION: str = "SupportArticles"

**Ollama:**
- OLLAMA_HOST: str = "http://localhost:11434"
- OLLAMA_MODEL: str = "qwen3:8b"
- OLLAMA_TEMPERATURE: float = 0.0
- OLLAMA_TIMEOUT: int = 120

**Embeddings:**
- EMBEDDING_MODEL: Literal["bge-m3", "all-minilm-l6-v2"] = "bge-m3"
- EMBEDDING_MODEL_BGE: str = "BAAI/bge-m3"
- EMBEDDING_MODEL_MINILM: str = "all-MiniLM-L6-v2"

**Retrieval:**
- TOP_K: int = 3
- HYBRID_ALPHA: float = 0.5  # 0=BM25 puro, 1=vetorial puro

**SQLite:**
- SQLITE_PATH: str = "data/support.db"

Leitura via `.env` file. Crie também:
- `app/config/__init__.py` exportando `get_settings()` com cache via `lru_cache`
- `.env.example` com todas as variáveis e seus valores padrão comentados

Tipagem completa com mypy strict.

## Critério de Aceite
- `python -c "from app.config import get_settings; print(get_settings())"` executa sem erros
- `mypy app/config/` retorna zero erros
