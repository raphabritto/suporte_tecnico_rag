# Prompt 2.1 — Modelo de Domínio e SQLite

## Contexto
Projeto `suporte_tecnico_rag`. Foundation completa (Fase 1).
Criar o modelo de domínio central e a camada de persistência relacional.

## Prompt

Crie o modelo de domínio e a camada de persistência SQLite do projeto.

**`app/domain/models.py`**:
- Dataclass `SupportArticle` com campos:
  - id: int
  - titulo: str
  - conteudo: str
  - categoria: str
  - data_atualizacao: datetime

**`app/infrastructure/sqlite_repository.py`**:
- Use SQLAlchemy Core (não ORM)
- Tabela `support_articles` com os campos do modelo
- Classe `SQLiteRepository` com métodos:
  - `create_table() -> None`
  - `insert(article: SupportArticle) -> None`
  - `insert_batch(articles: list[SupportArticle]) -> None`
  - `get_all() -> list[SupportArticle]`
  - `get_by_id(id: int) -> SupportArticle | None`
- Path do banco lido de `get_settings().SQLITE_PATH`
- Cria o diretório `data/` automaticamente se não existir

**`app/ingestion/seed_data.py`**:
- Script standalone que popula o SQLite com 15-20 artigos de suporte técnico realistas em PT-BR
- Categorias: Banco de Dados, Rede, Autenticação, Performance, Integração
- Inclua artigos com códigos de erro específicos (ex: ORA-01017, HTTP 503, SQLSTATE 42000,
  errno 111, SSL_ERROR_RX_RECORD_TOO_LONG)
- Inclua casos ambíguos para testar retrieval híbrido
- Execute com `python -m app.ingestion.seed_data`
- Loga quantidade de artigos inseridos

Tipagem completa com mypy strict.

## Critério de Aceite
- `python -m app.ingestion.seed_data` insere artigos sem erros
- `SQLiteRepository.get_all()` retorna os artigos inseridos
- `mypy app/domain/ app/infrastructure/` retorna zero erros
