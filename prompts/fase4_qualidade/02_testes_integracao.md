# Prompt 4.2 — Testes de Integração

## Contexto
Projeto `suporte_tecnico_rag`. Testes unitários criados no passo anterior.
Criar testes de integração que validam o sistema com os serviços reais rodando.

## Prompt

Crie testes de integração em `tests/integration/`.

**Requisito**: variável de ambiente `INTEGRATION_TESTS=true` obrigatória para rodar.
Use `pytest.mark.skipif(not os.getenv("INTEGRATION_TESTS"), reason="...")` em cada teste.

**`tests/integration/conftest.py`**:
- Fixture `weaviate_adapter` com escopo `function`:
  - Conecta ao Weaviate real (localhost:8080)
  - Cria collection com nome único por teste (ex: `TestArticles_{uuid4().hex[:8]}`)
  - Teardown: deleta a collection após o teste
- Fixture `ollama_adapter`:
  - Conecta ao Ollama real (localhost:11434)
- Fixture `embedding_model`:
  - Instancia MiniLM (mais leve para testes)
- Fixture `sample_articles` — lista com 5 artigos de teste cobrindo categorias distintas

**`tests/integration/test_weaviate_integration.py`**:
- Testa criação de collection e `collection_exists()` retorna True
- Testa `index_batch()` com 5 artigos sem erro
- Testa `hybrid_search()` com query relevante retorna lista não vazia
- Testa que scores em `hybrid_search()` são > 0
- Testa que `hybrid_search()` com top_k=3 retorna no máximo 3 resultados
- Testa que ranks são sequenciais (1, 2, 3)
- Testa `delete_collection()` e `collection_exists()` retorna False

**`tests/integration/test_ollama_integration.py`**:
- Testa `generate()` com prompt simples retorna `LLMResponse` não vazio
- Testa que `LLMResponse.model` corresponde ao modelo configurado
- Testa que `LLMResponse.duration_ms` > 0
- Testa timeout (opcional — use timeout muito curto para forçar erro)

**`tests/integration/test_full_pipeline.py`**:
- Testa pipeline completo end-to-end:
  1. Indexa 5 artigos no Weaviate com embeddings reais
  2. Executa `RAGService.query()` com pergunta relacionada ao conteúdo indexado
  3. Valida que `RAGResponse.answer` não está vazio
  4. Valida que `RAGResponse.retrieved_docs` tem até 3 itens
  5. Valida que `RAGResponse.final_prompt` contém os títulos dos documentos recuperados
- Testa que query completamente fora do contexto retorna resposta com "Não encontrei"

**`pyproject.toml`** — adicione:
```toml
[tool.pytest.ini_options]
markers = ["integration: requires external services"]
addopts = "-m 'not integration'"
```

Adicione `tests/integration/__init__.py`.

## Critério de Aceite
- `INTEGRATION_TESTS=true pytest tests/integration/ -v` passa com Weaviate + Ollama rodando
- `pytest tests/integration/ -v` (sem env var) pula todos os testes com skip message
- Pipeline end-to-end retorna resposta grounded
