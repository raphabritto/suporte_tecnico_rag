# Prompt 1.1 — Estrutura do Projeto

## Contexto
Início do projeto `suporte_tecnico_rag`: MVP de RAG híbrido para suporte técnico.
Stack: Python 3.11+, Weaviate, Ollama, LlamaIndex, Streamlit, SQLite.

## Prompt

Crie a estrutura de pastas e arquivos base para um projeto Python chamado `suporte_tecnico_rag`.

Estrutura esperada:
```
app/
├── ui/
├── application/
├── domain/
├── infrastructure/
├── retrieval/
├── embeddings/
├── llm/
├── prompts/
├── ingestion/
├── observability/
├── config/
└── shared/
```

Crie também:
- `app/__init__.py` em cada subpasta
- `.gitignore` para Python (inclua .env, __pycache__, .mypy_cache, .ruff_cache, *.db)
- `pyproject.toml` com:
  - Python 3.11+
  - dependências: llama-index, weaviate-client, streamlit, sentence-transformers,
    pydantic, pydantic-settings, sqlalchemy, loguru, httpx
  - dev: pytest, pytest-mock, pytest-cov, ruff, mypy, black, pre-commit
- `.pre-commit-config.yaml` com hooks: ruff, black, mypy
- `ruff.toml` com line-length=88, target-version=py311
- `mypy.ini` com strict=true

Não crie lógica de negócio ainda, apenas a estrutura.

## Critério de Aceite
- `ruff check app/` retorna zero erros
- `mypy app/` retorna zero erros críticos
- Todos os `__init__.py` criados
