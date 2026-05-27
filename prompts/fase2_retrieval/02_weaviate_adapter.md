# Prompt 2.2 — Adapter Weaviate

## Contexto
Projeto `suporte_tecnico_rag`. Domínio e SQLite criados no passo anterior.
Criar a camada de acesso ao Weaviate para indexação e hybrid search.

## Prompt

Crie o adapter do Weaviate em `app/infrastructure/weaviate_adapter.py`.

Use o cliente oficial `weaviate-client` v4.

**Dataclass `SearchResult`** em `app/domain/models.py`:
- article: SupportArticle
- score: float
- rank: int

**Classe `WeaviateAdapter`** com métodos:

1. `connect() -> None` — conecta ao Weaviate usando host e porta das settings
2. `disconnect() -> None`
3. `create_collection() -> None` — cria a collection `SupportArticles` com:
   - propriedades: article_id (INT), titulo (TEXT), conteudo (TEXT),
     categoria (TEXT), data_atualizacao (TEXT)
   - sem vectorizer nativo (vetores enviados externamente via `vector` param)
4. `index_document(article: SupportArticle, vector: list[float]) -> None`
5. `index_batch(articles: list[SupportArticle], vectors: list[list[float]]) -> None`
   - Use batch insert do Weaviate para eficiência
6. `hybrid_search(query_vector: list[float], query_text: str, top_k: int, alpha: float) -> list[SearchResult]`
   - alpha=0: BM25 puro; alpha=1: vetorial puro; alpha=0.5: híbrido equilibrado
   - Retorna resultados ordenados por score descendente com rank preenchido
7. `collection_exists() -> bool`
8. `delete_collection() -> None`

Use context manager (`__enter__`/`__exit__`) para o ciclo de vida da conexão.
Logue cada operação relevante com loguru.
Tipagem completa com mypy strict.

## Critério de Aceite
- Adapter conecta ao Weaviate em localhost:8080
- `create_collection()` cria a collection sem erros
- `index_batch()` indexa artigos corretamente
- `hybrid_search()` retorna SearchResult com scores > 0
- `mypy app/infrastructure/weaviate_adapter.py` retorna zero erros
