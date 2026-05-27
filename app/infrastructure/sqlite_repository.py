from __future__ import annotations

from datetime import datetime
from pathlib import Path

from sqlalchemy import (
    Column,
    DateTime,
    Integer,
    MetaData,
    String,
    Table,
    create_engine,
    select,
)
from sqlalchemy.engine import Engine

from app.config import get_settings
from app.domain.models import SupportArticle


class SQLiteRepository:
    def __init__(self, db_path: str | None = None) -> None:
        path = db_path or get_settings().sqlite_path
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self._engine: Engine = create_engine(f"sqlite:///{path}")
        self._metadata = MetaData()
        self._table = Table(
            "support_articles",
            self._metadata,
            Column("id", Integer, primary_key=True),
            Column("titulo", String, nullable=False),
            Column("conteudo", String, nullable=False),
            Column("categoria", String, nullable=False),
            Column("data_atualizacao", DateTime, nullable=False),
        )

    def create_table(self) -> None:
        self._metadata.create_all(self._engine)

    def insert(self, article: SupportArticle) -> None:
        with self._engine.begin() as conn:
            conn.execute(
                self._table.insert().values(
                    id=article.id,
                    titulo=article.titulo,
                    conteudo=article.conteudo,
                    categoria=article.categoria,
                    data_atualizacao=article.data_atualizacao,
                )
            )

    def insert_batch(self, articles: list[SupportArticle]) -> None:
        if not articles:
            return
        with self._engine.begin() as conn:
            conn.execute(
                self._table.insert(),
                [
                    {
                        "id": a.id,
                        "titulo": a.titulo,
                        "conteudo": a.conteudo,
                        "categoria": a.categoria,
                        "data_atualizacao": a.data_atualizacao,
                    }
                    for a in articles
                ],
            )

    def get_all(self) -> list[SupportArticle]:
        with self._engine.connect() as conn:
            rows = conn.execute(select(self._table)).fetchall()
        return [self._row_to_article(r) for r in rows]

    def get_by_id(self, article_id: int) -> SupportArticle | None:
        with self._engine.connect() as conn:
            row = conn.execute(
                select(self._table).where(self._table.c.id == article_id)
            ).fetchone()
        return self._row_to_article(row) if row else None

    def _row_to_article(self, row: object) -> SupportArticle:
        data_atualizacao = row[4]  # type: ignore[index]
        if isinstance(data_atualizacao, str):
            data_atualizacao = datetime.fromisoformat(data_atualizacao)
        return SupportArticle(
            id=row[0],  # type: ignore[index]
            titulo=row[1],  # type: ignore[index]
            conteudo=row[2],  # type: ignore[index]
            categoria=row[3],  # type: ignore[index]
            data_atualizacao=data_atualizacao,
        )
