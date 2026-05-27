# Prompt 3.1 — Interface Streamlit

## Contexto
Projeto `suporte_tecnico_rag`. Pipeline RAG completo e funcional (Fase 2 concluída).
Criar a interface web com painel de debug para observabilidade do retrieval.

## Prompt

Crie a interface Streamlit completa em `app/ui/main.py`.

**Layout geral**:
- `st.set_page_config(page_title="Suporte Técnico RAG", layout="wide")`
- Duas colunas: principal (proporção 7) + debug (proporção 3)

**Sidebar**:
- Título: "Configurações"
- `st.selectbox` "Modelo de Embedding": ["bge-m3", "all-minilm-l6-v2"]
- `st.slider` "Alpha Hybrid Search": min=0.0, max=1.0, step=0.1, value=0.5
  - Legenda: "0 = BM25 | 1 = Vetorial"
- `st.button` "Reindexar Base" — executa `IngestionPipeline.run()` com spinner
- `st.divider()`
- Exibe modelo de embedding ativo e alpha atual

**Coluna principal**:
- `st.title("Suporte Técnico — Busca Inteligente")`
- `st.text_area` "Digite sua pergunta técnica..." (height=100)
- `st.button("Buscar")` — dispara o RAGService
- Durante busca: `st.spinner("Buscando e gerando resposta...")`
- Após resposta:
  - `st.success` ou `st.warning` dependendo se encontrou contexto
  - Resposta em `st.markdown` com destaque
  - Linha com métricas: `st.metric` para retrieval_time_ms e llm_time_ms

**Coluna de debug**:
- `st.subheader("Debug — Retrieval")`
- Para cada documento em `retrieved_docs`:
  - `st.caption(f"#{rank} — {categoria}")`
  - `st.markdown(f"**{titulo}**")`
  - `st.progress(score)` — barra de score (normalizar para 0-1)
  - `st.caption(f"Score: {score:.4f}")`
  - `st.text(conteudo[:200] + "...")`
  - `st.divider()`
- `st.expander("Prompt Final enviado ao LLM")`:
  - `st.code(final_prompt, language="text")`

**Estado via `st.session_state`**:
- Preserve a última resposta entre reruns
- Preserve configurações de embedding e alpha

**Tratamento de erros**:
- Weaviate indisponível: `st.error("Weaviate não está disponível. Verifique se a infraestrutura está rodando.")`
- Ollama indisponível: `st.error("Ollama não está disponível. Verifique se o serviço está rodando.")`
- Exceção genérica: `st.error(f"Erro: {str(e)}")`

**Instanciação do RAGService**:
- Instanciar com as configurações da sidebar via `get_settings()`
- Recriar o serviço quando o modelo de embedding ou alpha mudar

Tipagem completa com mypy strict.

## Critério de Aceite
- `streamlit run app/ui/main.py` abre no browser sem erros
- Busca retorna resposta com documentos e scores visíveis
- Prompt final visível no expander
- Query "ORA-01017" retorna artigo específico sobre esse erro
- Query fora do domínio retorna "Não encontrei informação suficiente para responder."
- Seletor de embedding e slider de alpha funcionam corretamente
