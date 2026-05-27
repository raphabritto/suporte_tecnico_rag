# CLAUDE.md — Suporte Técnico RAG

## Visão geral

Sistema RAG (Retrieval-Augmented Generation) híbrido para suporte técnico de TI. Combina busca vetorial e BM25 (Weaviate) com geração de resposta via LLM local (Ollama). Interface em Streamlit.

## Arquitetura

```
app/
├── application/       # RAGService — orquestra embedding → retrieval → LLM
├── config/            # Settings via pydantic-settings + .env
├── domain/            # Modelos de domínio (SupportArticle, RAGResponse, etc.)
├── embeddings/        # Adaptadores BGE-M3 e MiniLM (protocol + factory)
├── infrastructure/    # WeaviateAdapter (busca híbrida) + SQLiteRepository
├── ingestion/         # Pipeline de ingestão + seed_data (17 artigos)
├── llm/               # OllamaAdapter (POST /api/generate)
├── prompts/           # PromptBuilder + templates (rag_system.txt, rag_user.txt)
└── ui/                # Streamlit (main.py)
```

**Fluxo de busca:**
1. Query do usuário → embedding (BGE-M3 ou MiniLM)
2. Hybrid search no Weaviate (BM25 + vetorial, alpha configurável)
3. Documentos recuperados → PromptBuilder monta o prompt com contexto
4. Prompt → OllamaAdapter → LLM local gera a resposta

## Infraestrutura

| Serviço   | Porta | Notas                                   |
|-----------|-------|-----------------------------------------|
| Weaviate  | 8080  | Vector DB, busca híbrida                |
| Ollama    | 11434 | LLM local, modelos baixados em volume   |
| Streamlit | 8501+ | Porta pode variar se já ocupada         |

## Comandos principais

```bash
make infra-up          # Sobe Weaviate + Ollama (Docker)
make infra-down        # Derruba infra
make app-up            # Instala pacote + sobe Streamlit localmente
make app-down          # Derruba todos os containers (infra + app)
make seed              # Popula SQLite com 17 artigos de exemplo
make ingest            # Indexa artigos do SQLite no Weaviate
make test              # Executa testes unitários
make all-checks        # lint + typecheck + test
```

**Primeira execução (do zero):**
```bash
make infra-up
make seed
make ingest
make app-up
```

## Configuração (.env)

Copiar `.env.example` para `.env` e ajustar conforme necessidade.

Variáveis críticas:
- `OLLAMA_MODEL` — modelo LLM. **Usar `llama3.2:1b`** (sem thinking mode, ~35s em CPU)
- `OLLAMA_TIMEOUT` — padrão 60s (suficiente para `llama3.2:1b`)
- `EMBEDDING_MODEL` — `bge-m3` (padrão, melhor qualidade) ou `all-minilm-l6-v2` (mais rápido)

## Problemas conhecidos e soluções

### Erro 404 no Ollama
O modelo não está instalado. Executar dentro do container:
```bash
docker exec suporte_tecnico_rag-ollama-1 ollama pull llama3.2:1b
```

### Erro 500 no Ollama
Memória RAM insuficiente para o modelo configurado. Usar `llama3.2:1b` (~1.5 GB de RAM).
Verificar memória disponível: `curl http://localhost:11434/api/generate` retorna a mensagem de erro com detalhes.

### Timeout na busca
O modelo `qwen3:1.7b` e `qwen3:8b` têm modo "thinking" ativo por padrão, o que causa respostas de 80-200s em CPU.
**Solução:** usar `llama3.2:1b` — sem thinking, ~35s em CPU.

### ModuleNotFoundError: No module named 'app'
O pacote não está instalado no ambiente Python. Executar:
```bash
python3.11 -m pip install -e .
```
O `make app-up` já executa isso automaticamente.

### Health check do Ollama sempre unhealthy
A imagem `ollama/ollama` não tem `curl`. O health check usa `ollama list`:
```yaml
test: ["CMD", "ollama", "list"]
```

### Porta do Streamlit incrementa (8502, 8503…)
Ocorre quando instâncias anteriores não foram encerradas. Verificar e matar processos:
```bash
pkill -f "streamlit run"
```

## Modelos disponíveis

| Modelo       | RAM necessária | Tempo/query (CPU) | Thinking |
|--------------|---------------|-------------------|----------|
| llama3.2:1b  | ~1.5 GB       | ~35s              | Não      |
| qwen3:1.7b   | ~1.8 GB       | ~80-120s          | Sim      |
| qwen3:8b     | 5.5 GB        | N/A (OOM)         | Sim      |

## Desenvolvimento

**Python:** 3.11 obrigatório (especificado em `pyproject.toml`)
**Linter:** ruff (`ruff.toml`)
**Formatter:** black
**Tipagem:** mypy strict (`mypy.ini`)
**Testes:** pytest, separados em `tests/unit/` e `tests/integration/`

Testes de integração requerem serviços no ar:
```bash
INTEGRATION_TESTS=true pytest tests/integration/ -v
```
