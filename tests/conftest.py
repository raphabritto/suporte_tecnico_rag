from datetime import datetime

import pytest

from app.domain.models import SearchResult, SupportArticle


@pytest.fixture
def sample_article() -> SupportArticle:
    return SupportArticle(
        id=1,
        titulo="ORA-01017: invalid username/password",
        conteudo="Erro de autenticação Oracle. Verificar usuário e senha. ALTER USER user ACCOUNT UNLOCK;",
        categoria="Banco de Dados",
        data_atualizacao=datetime(2026, 1, 10),
    )


@pytest.fixture
def sample_search_result(sample_article: SupportArticle) -> SearchResult:
    return SearchResult(article=sample_article, score=0.85, rank=1)


@pytest.fixture
def three_search_results(sample_article: SupportArticle) -> list[SearchResult]:
    articles = [
        SupportArticle(
            id=i,
            titulo=f"Artigo Técnico {i}",
            conteudo=f"Conteúdo técnico detalhado do artigo número {i}",
            categoria="Banco de Dados" if i % 2 == 0 else "Rede",
            data_atualizacao=datetime(2026, 1, i),
        )
        for i in range(1, 4)
    ]
    scores = [0.95, 0.80, 0.65]
    return [
        SearchResult(article=a, score=s, rank=r)
        for r, (a, s) in enumerate(zip(articles, scores, strict=True), start=1)
    ]
