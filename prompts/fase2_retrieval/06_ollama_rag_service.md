# Prompt 2.6 — Adapter Ollama e RAG Service

## Contexto
Projeto `suporte_tecnico_rag`. Todos os componentes anteriores criados.
Criar a peça final do pipeline: adapter do LLM e o serviço RAG que orquestra tudo.

## Prompt

Crie o adapter do Ollama e o serviço RAG principal.

**`app/llm/ollama_adapter.py`**:

Dataclass `LLMResponse`:
- content: str
- model: str
- duration_ms: int

Classe `OllamaAdapter`:
- Use `httpx` para chamadas HTTP síncronas à API REST do Ollama
- Endpoint: POST `{OLLAMA_HOST}/api/generate`
- Payload: `{"model": model, "prompt": prompt, "stream": false, "options": {"temperature": 0.0}}`
- Método `generate(prompt: str) -> LLMResponse`
- Timeout configurável via `get_settings().OLLAMA_TIMEOUT`
- Logue prompt (truncado em 200 chars), model e duration_ms

**`app/domain/models.py`** — adicione `RAGResponse`:
- query: str
- answer: str
- retrieved_docs: list[SearchResult]
- final_prompt: str
- embedding_model: str
- retrieval_time_ms: int
- llm_time_ms: int
- total_time_ms: int

**`app/application/rag_service.py`**:

Classe `RAGService`:
- Dependências injetadas: `WeaviateAdapter`, `EmbeddingModel`, `OllamaAdapter`, `PromptBuilder`
- Método `query(user_query: str, top_k: int | None = None, alpha: float | None = None) -> RAGResponse`
- Fluxo completo:
  1. Gera embedding da query (mede tempo)
  2. Executa hybrid search no Weaviate (mede tempo de retrieval)
  3. Constrói prompt com PromptBuilder
  4. Chama OllamaAdapter (mede tempo LLM)
  5. Monta e retorna RAGResponse

- Após cada query, loga JSON estruturado (formato PRD seção 12.3):
  ```json
  {
    "query": "...",
    "embedding": "bge-m3",
    "top_k": 3,
    "retrieval_time_ms": 120,
    "llm_time_ms": 3400
  }
  ```

Tipagem completa com mypy strict.

## Critério de Aceite
- `RAGService.query("erro de autenticação")` retorna RAGResponse válido
- `retrieved_docs` contém até 3 documentos com scores
- `final_prompt` contém os documentos recuperados
- Log JSON estruturado gerado após cada query
- `mypy app/llm/ app/application/` retorna zero erros
