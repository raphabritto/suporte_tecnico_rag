import streamlit as st

from app.application.rag_service import RAGService
from app.config import get_settings
from app.domain.models import RAGResponse
from app.embeddings.factory import get_embedding_model
from app.infrastructure.sqlite_repository import SQLiteRepository
from app.infrastructure.weaviate_adapter import WeaviateAdapter
from app.ingestion.ingestion_pipeline import IngestionPipeline
from app.llm.ollama_adapter import OllamaAdapter
from app.prompts.prompt_builder import PromptBuilder

st.set_page_config(
    page_title="Suporte Técnico RAG",
    page_icon="🔍",
    layout="wide",
)


def _build_rag_service(embedding_model_name: str) -> RAGService:
    embedding = get_embedding_model(embedding_model_name)
    weaviate = WeaviateAdapter()
    weaviate.connect()
    ollama = OllamaAdapter()
    prompt_builder = PromptBuilder()
    return RAGService(
        weaviate=weaviate,
        embedding_model=embedding,
        ollama=ollama,
        prompt_builder=prompt_builder,
    )


def _render_sidebar() -> tuple[str, float]:
    with st.sidebar:
        st.title("Configurações")

        embedding_choice = st.selectbox(
            "Modelo de Embedding",
            options=["bge-m3", "all-minilm-l6-v2"],
            index=0,
        )

        alpha = st.slider(
            "Alpha — Hybrid Search",
            min_value=0.0,
            max_value=1.0,
            value=0.5,
            step=0.1,
            help="0 = BM25 puro | 1 = Vetorial puro",
        )
        st.caption("0 = BM25 | 0.5 = Híbrido | 1 = Vetorial")

        st.divider()

        if st.button("Reindexar Base", use_container_width=True):
            with st.spinner("Reindexando..."):
                try:
                    repo = SQLiteRepository()
                    emb = get_embedding_model(str(embedding_choice))
                    with WeaviateAdapter() as weaviate:
                        if weaviate.collection_exists():
                            weaviate.delete_collection()
                        pipeline = IngestionPipeline(
                            repository=repo,
                            weaviate=weaviate,
                            embedding_model=emb,
                        )
                        report = pipeline.run()
                    st.success(
                        f"Reindexação concluída: {report.indexed}/{report.total_articles} artigos"
                    )
                except Exception as e:
                    st.error(f"Erro na reindexação: {e}")

        st.divider()
        settings = get_settings()
        st.caption(f"**Modelo LLM:** {settings.ollama_model}")
        st.caption(f"**Embedding ativo:** {embedding_choice}")
        st.caption(f"**Alpha:** {alpha}")
        st.caption(f"**Top-K:** {settings.top_k}")

    return str(embedding_choice), float(alpha)


def _render_debug_panel(response: RAGResponse) -> None:
    st.subheader("Debug — Retrieval")

    if not response.retrieved_docs:
        st.info("Nenhum documento recuperado.")
        return

    for doc in response.retrieved_docs:
        a = doc.article
        st.caption(f"#{doc.rank} — {a.categoria}")
        st.markdown(f"**{a.titulo}**")
        normalized_score = min(doc.score, 1.0)
        st.progress(normalized_score, text=f"Score: {doc.score:.4f}")
        st.text(a.conteudo[:250] + ("..." if len(a.conteudo) > 250 else ""))
        st.divider()

    st.subheader("Métricas")
    col1, col2 = st.columns(2)
    col1.metric("Retrieval", f"{response.retrieval_time_ms} ms")
    col2.metric("LLM", f"{response.llm_time_ms} ms")
    st.caption(f"Embedding: `{response.embedding_model}`")

    with st.expander("Prompt Final enviado ao LLM"):
        st.code(response.final_prompt, language="text")


def main() -> None:
    embedding_choice, alpha = _render_sidebar()

    col_main, col_debug = st.columns([7, 3])

    with col_main:
        st.title("Suporte Técnico — Busca Inteligente")
        st.caption("Sistema RAG híbrido | BM25 + Busca Vetorial | Grounding estrito")

        query = st.text_area(
            "Digite sua pergunta técnica...",
            height=100,
            placeholder="Ex: Como resolver o erro ORA-01017? Por que meu container saiu com exit code 137?",
        )

        search_clicked = st.button("Buscar", type="primary", use_container_width=True)

        if search_clicked and query.strip():
            with st.spinner("Buscando documentos e gerando resposta..."):
                try:
                    service = _build_rag_service(embedding_choice)
                    response = service.query(
                        user_query=query.strip(),
                        alpha=alpha,
                    )
                    st.session_state["last_response"] = response
                except ConnectionRefusedError:
                    st.error(
                        "Weaviate não está disponível. Verifique se a infraestrutura está rodando: `make infra-up`"
                    )
                    return
                except Exception as e:
                    if "connect" in str(e).lower() or "refused" in str(e).lower():
                        st.error(
                            "Não foi possível conectar ao Weaviate ou Ollama. Verifique se os serviços estão rodando."
                        )
                    else:
                        st.error(f"Erro: {e}")
                    return

        if "last_response" in st.session_state:
            response: RAGResponse = st.session_state["last_response"]
            answer = response.answer.strip()

            st.divider()
            if "Não encontrei informação suficiente" in answer:
                st.warning(answer)
            else:
                st.success("Resposta gerada com base nos documentos recuperados.")
                st.markdown(answer)

            with col_debug:
                _render_debug_panel(response)

        elif not search_clicked:
            st.info("Digite uma pergunta técnica e clique em **Buscar**.")


if __name__ == "__main__":
    main()
