from pathlib import Path

from app.domain.models import SearchResult

_TEMPLATES_DIR = Path(__file__).parent / "templates"
_NO_CONTEXT_MARKER = "SEM_CONTEXTO"


class PromptBuilder:
    def __init__(self) -> None:
        self._system = self._load_template("rag_system.txt")
        self._user_tpl = self._load_template("rag_user.txt")

    def _load_template(self, name: str) -> str:
        return (_TEMPLATES_DIR / name).read_text(encoding="utf-8")

    def _format_context(self, docs: list[SearchResult]) -> str:
        parts: list[str] = []
        for doc in docs:
            a = doc.article
            parts.append(
                f"[Documento {doc.rank}] Título: {a.titulo} | Categoria: {a.categoria} | Score: {doc.score:.4f}\n"
                f"{a.conteudo}\n"
                "---"
            )
        return "\n\n".join(parts)

    def build_rag_prompt(self, query: str, context_docs: list[SearchResult]) -> str:
        if not context_docs:
            context = _NO_CONTEXT_MARKER
        else:
            context = self._format_context(context_docs)

        user_message = self._user_tpl.format(context=context, query=query)
        return f"{self._system}\n\n{user_message}"
