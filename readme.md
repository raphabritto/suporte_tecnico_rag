# Suporte Técnico RAG

MVP de plataforma RAG híbrida (BM25 + busca vetorial) para consultas técnicas em português brasileiro, com grounding estrito e observabilidade visual do pipeline.

## Stack

| Camada | Tecnologia |
|---|---|
| UI | Streamlit |
| Banco vetorial | Weaviate |
| Banco relacional | SQLite |
| LLM local | Ollama + Llama 3.2 1B |
| Embeddings | BGE-M3 / all-MiniLM-L6-v2 |
| Linguagem | Python 3.11+ |
| Infra | Docker Compose |

## Pré-requisitos

- Python 3.11+
- Docker e Docker Compose
- Ollama instalado localmente (ou via Docker)

## Como subir o ambiente

```bash
# 1. Instalar dependências
pip install -e ".[dev]"

# 2. Configurar variáveis de ambiente
cp .env.example .env

# 3. Subir Weaviate e Ollama
make infra-up

# 4. Baixar o modelo LLM (primeira vez)
ollama pull qwen3:8b
```

## Como executar a ingestão

```bash
# Popula o SQLite com artigos de suporte técnico
make seed

# Indexa os artigos no Weaviate com embeddings
make ingest
```

## Como rodar a aplicação

```bash
# Modo desenvolvimento (local)
make app-up

# Acesse: http://localhost:8501
```

## Como rodar os testes

```bash
# Testes unitários (sem dependências externas)
make test

# Com cobertura
make test-cov

# Testes de integração (requer Weaviate + Ollama rodando)
make test-integration
```

## Como trocar o modelo de embedding

**Via sidebar na UI:** selecione o modelo no painel lateral e clique em "Reindexar Base".

**Via `.env`:**
```env
EMBEDDING_MODEL=all-minilm-l6-v2  # ou bge-m3
```
Após mudar, execute `make ingest` para reindexar com o novo modelo.

## Estrutura do projeto

```
app/
├── application/      # RAGService — orquestra o pipeline
├── config/           # Pydantic Settings
├── domain/           # Modelos de dados (dataclasses)
├── embeddings/       # BGE-M3, MiniLM, factory
├── infrastructure/   # SQLiteRepository, WeaviateAdapter
├── ingestion/        # Pipeline de ingestão, seed data
├── llm/              # OllamaAdapter
├── prompts/          # PromptBuilder + templates
└── ui/               # Interface Streamlit
tests/
├── unit/             # Testes com mocks (sem dependências externas)
└── integration/      # Testes end-to-end (requer serviços rodando)
```

## Variáveis de ambiente

| Variável | Descrição | Padrão |
|---|---|---|
| `WEAVIATE_HOST` | Host do Weaviate | `localhost` |
| `WEAVIATE_PORT` | Porta do Weaviate | `8080` |
| `OLLAMA_HOST` | Host do Ollama | `http://localhost:11434` |
| `OLLAMA_MODEL` | Modelo LLM | `qwen3:8b` |
| `EMBEDDING_MODEL` | Modelo de embedding | `bge-m3` |
| `TOP_K` | Documentos recuperados | `3` |
| `HYBRID_ALPHA` | Alpha hybrid search (0=BM25, 1=vetorial) | `0.5` |
| `SQLITE_PATH` | Path do banco SQLite | `data/support.db` |
