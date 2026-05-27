from datetime import datetime

import pytest

from app.domain.models import SupportArticle
from app.infrastructure.sqlite_repository import SQLiteRepository


@pytest.fixture
def repo() -> SQLiteRepository:
    r = SQLiteRepository(db_path=":memory:")
    r.create_table()
    return r


@pytest.fixture
def article() -> SupportArticle:
    return SupportArticle(
        id=1,
        titulo="Erro de conexão",
        conteudo="Verificar firewall e credenciais.",
        categoria="Rede",
        data_atualizacao=datetime(2026, 1, 1),
    )


def test_insert_and_get_by_id(repo: SQLiteRepository, article: SupportArticle) -> None:
    repo.insert(article)
    result = repo.get_by_id(1)
    assert result is not None
    assert result.id == article.id
    assert result.titulo == article.titulo


def test_insert_batch_and_get_all(repo: SQLiteRepository) -> None:
    articles = [
        SupportArticle(
            id=i,
            titulo=f"Artigo {i}",
            conteudo=f"Conteúdo {i}",
            categoria="Performance",
            data_atualizacao=datetime(2026, 1, i),
        )
        for i in range(1, 4)
    ]
    repo.insert_batch(articles)
    all_articles = repo.get_all()
    assert len(all_articles) == 3


def test_get_by_id_nonexistent_returns_none(repo: SQLiteRepository) -> None:
    result = repo.get_by_id(999)
    assert result is None


def test_insert_batch_empty_list_does_not_raise(repo: SQLiteRepository) -> None:
    repo.insert_batch([])
    assert repo.get_all() == []


def test_get_all_empty_returns_empty_list(repo: SQLiteRepository) -> None:
    assert repo.get_all() == []


def test_insert_batch_preserves_order(repo: SQLiteRepository) -> None:
    articles = [
        SupportArticle(
            id=i,
            titulo=f"Artigo {i}",
            conteudo=f"Conteúdo {i}",
            categoria="Banco de Dados",
            data_atualizacao=datetime(2026, 1, 1),
        )
        for i in range(1, 6)
    ]
    repo.insert_batch(articles)
    all_articles = repo.get_all()
    ids = [a.id for a in all_articles]
    assert ids == sorted(ids)
