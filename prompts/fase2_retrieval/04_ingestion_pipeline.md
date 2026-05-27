# Prompt 2.4 — Pipeline de Ingestão

## Contexto
Projeto `suporte_tecnico_rag`. SQLite, Weaviate adapter e embedding service criados.
Criar o pipeline que orquestra a carga de dados do SQLite para o Weaviate.

## Prompt

Crie o pipeline de ingestão completo em `app/ingestion/ingestion_pipeline.py`.

**Dataclass `IngestionReport`** em `app/domain/models.py`:
- total_articles: int
- indexed: int
- failed: int
- duration_seconds: float
- embedding_model: str
- errors: list[str]

**Classe `IngestionPipeline`**:
- Dependências injetadas no `__init__`: `SQLiteRepository`, `WeaviateAdapter`, `EmbeddingModel`
- Método `run() -> IngestionReport`:
  1. Lê todos os artigos do SQLite
  2. Verifica se a collection do Weaviate existe; cria se não existir
  3. Formata cada artigo via `format_article_for_embedding()`
  4. Gera embeddings em batch para todos os artigos
  5. Indexa no Weaviate com `index_batch()`
  6. Captura erros por artigo sem interromper o processo
  7. Retorna `IngestionReport` preenchido

**`app/ingestion/run_ingestion.py`** — script executável:
- Instancia todas as dependências usando `get_settings()`
- Executa o pipeline
- Loga o relatório final em JSON estruturado via loguru
- Exit code 1 se `failed > 0`

Execute com: `python -m app.ingestion.run_ingestion`

Logue progresso a cada 5 artigos indexados.
Tipagem completa com mypy strict.

## Critério de Aceite
- `python -m app.ingestion.run_ingestion` executa sem erros
- Log JSON final contém: total_articles, indexed, failed, duration_seconds, embedding_model
- Articles indexados são pesquisáveis no Weaviate
- `mypy app/ingestion/` retorna zero erros
