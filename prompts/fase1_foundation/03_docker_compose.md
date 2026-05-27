# Prompt 1.3 — Docker Compose

## Contexto
Projeto `suporte_tecnico_rag`. Configuração e estrutura criadas nos passos anteriores.
Ambiente local-only com Weaviate, Ollama e Streamlit.

## Prompt

Crie dois arquivos Docker Compose para o projeto `suporte_tecnico_rag`:

**`compose.infra.yml`** — infraestrutura:
- Serviço `weaviate`:
  - image: semitechnologies/weaviate:1.25.0
  - porta: 8080:8080
  - variáveis: QUERY_DEFAULTS_LIMIT=25, AUTHENTICATION_ANONYMOUS_ACCESS_ENABLED=true,
    PERSISTENCE_DATA_PATH=/var/lib/weaviate, DEFAULT_VECTORIZER_MODULE=none,
    ENABLE_MODULES=none, CLUSTER_HOSTNAME=node1
  - volume: weaviate_data:/var/lib/weaviate
  - healthcheck via GET /v1/.well-known/ready

- Serviço `ollama`:
  - image: ollama/ollama:latest
  - porta: 11434:11434
  - volume: ollama_data:/root/.ollama
  - healthcheck via GET /api/tags

**`compose.app.yml`** — aplicação:
- Serviço `app`:
  - build: . (Dockerfile na raiz)
  - porta: 8501:8501
  - depends_on: weaviate (condition: service_healthy), ollama (condition: service_healthy)
  - env_file: .env
  - command: streamlit run app/ui/main.py --server.port=8501 --server.address=0.0.0.0

**`Dockerfile`** para a aplicação Python:
- base: python:3.11-slim
- instalação de dependências via pyproject.toml
- WORKDIR /app
- COPY . .
- RUN pip install -e .
- EXPOSE 8501
- CMD via compose

Crie também um `Makefile` com atalhos:
- `make infra-up` — sobe weaviate + ollama
- `make infra-down` — derruba infra
- `make app-up` — sobe aplicação
- `make ingest` — executa `python -m app.ingestion.run_ingestion`
- `make test` — executa `pytest tests/unit/ -v`
- `make lint` — executa ruff + black + mypy

## Critério de Aceite
- `docker compose -f compose.infra.yml up -d` sobe sem erros
- Weaviate responde em http://localhost:8080/v1/.well-known/ready
- Ollama responde em http://localhost:11434/api/tags
