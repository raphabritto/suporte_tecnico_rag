# Prompt 4.1 — Testes Unitários

## Contexto
Projeto `suporte_tecnico_rag`. Implementação completa (Fases 1-3).
Criar testes unitários para os componentes principais usando mocks.

## Prompt

Crie testes unitários com pytest para os componentes principais do projeto.

**`tests/conftest.py`** — fixtures compartilhadas:
- `sample_article` — SupportArticle com dados realistas
- `sample_search_result` — SearchResult com score 0.85 e rank 1
- `mock_settings` — Settings com valores de teste (SQLite em memória)
- `three_search_results` — lista com 3 SearchResult com scores variados

**`tests/unit/test_prompt_builder.py`**:
- Testa que prompt com 3 documentos contém todos os títulos
- Testa que prompt com 3 documentos contém todas as categorias
- Testa que prompt com lista vazia ainda gera prompt válido (instrução de contexto insuficiente)
- Testa que a query original aparece no prompt final
- Testa formato do score no contexto (4 casas decimais)
- Testa que `_format_context` numera documentos corretamente (#1, #2, #3)

**`tests/unit/test_rag_service.py`**:
- Mocke `WeaviateAdapter`, `EmbeddingModel`, `OllamaAdapter` com pytest-mock
- Testa fluxo completo: query → embedding → search → prompt → llm → RAGResponse
- Testa que `RAGResponse` tem todos os campos preenchidos (inclusive tempos > 0)
- Testa que `embed_text` é chamado exatamente uma vez por query
- Testa que `hybrid_search` recebe o vetor gerado pelo embedding
- Testa que quando `hybrid_search` retorna lista vazia, a resposta ainda é retornada

**`tests/unit/test_embedding_service.py`**:
- Testa que `get_embedding_model("bge-m3")` retorna `BGEEmbeddingModel`
- Testa que `get_embedding_model("all-minilm-l6-v2")` retorna `MiniLMEmbeddingModel`
- Testa que `get_embedding_model("invalido")` levanta `ValueError`
- Testa que `format_article_for_embedding` inclui título, categoria e conteúdo
- Testa que `format_article_for_embedding` segue o formato exato do PRD (seção 9.2)

**`tests/unit/test_sqlite_repository.py`**:
- Usa SQLite em memória (`:memory:`)
- Fixture `repo` cria `SQLiteRepository` com banco em memória e chama `create_table()`
- Testa `insert` e `get_by_id` retorna o mesmo artigo
- Testa `insert_batch` e `get_all` retorna todos os artigos
- Testa `get_by_id` com id inexistente retorna None
- Testa que `insert_batch` com lista vazia não levanta erro

**`tests/unit/test_ingestion_pipeline.py`**:
- Mocke `SQLiteRepository`, `WeaviateAdapter`, `EmbeddingModel`
- Testa que `run()` chama `get_all()` do repository
- Testa que `run()` chama `create_collection()` quando `collection_exists()` retorna False
- Testa que `run()` não chama `create_collection()` quando collection já existe
- Testa que `IngestionReport.indexed` == número de artigos retornados pelo repository
- Testa que erros em artigos individuais são capturados e não interrompem o pipeline

Use `pytest.fixture` para todas as fixtures.
Adicione `tests/__init__.py` e `tests/unit/__init__.py`.

## Critério de Aceite
- `pytest tests/unit/ -v` — todos os testes passam
- `pytest tests/unit/ --cov=app --cov-report=term-missing` — cobertura > 70%
