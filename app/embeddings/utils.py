from app.domain.models import SupportArticle


def format_article_for_embedding(article: SupportArticle) -> str:
    return (
        f"Título: {article.titulo}\n\n"
        f"Categoria: {article.categoria}\n\n"
        f"Conteúdo:\n{article.conteudo}"
    )
