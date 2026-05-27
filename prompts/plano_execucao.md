# Plano de Execução — RAG Híbrido Suporte Técnico

## Ordem de Execução

```
1.1 → 1.2 → 1.3 → 2.1 → 2.2 → 2.3 → 2.4 → 2.5 → 2.6 → 3.1 → 4.1 → 4.2 → 4.3
```

Cada prompt pressupõe que o anterior foi concluído.

---

## Fase 1 — Foundation

| Step | Arquivo de Prompt | Descrição |
|---|---|---|
| 1.1 | `fase1_foundation/01_estrutura_projeto.md` | Estrutura de pastas, pyproject.toml, pre-commit, ruff, mypy |
| 1.2 | `fase1_foundation/02_configuracao.md` | Camada de configuração com Pydantic Settings |
| 1.3 | `fase1_foundation/03_docker_compose.md` | Docker Compose infra + app + Dockerfile |

---

## Fase 2 — Retrieval MVP

| Step | Arquivo de Prompt | Descrição |
|---|---|---|
| 2.1 | `fase2_retrieval/01_dominio_sqlite.md` | Modelo de domínio, SQLite repository, seed data |
| 2.2 | `fase2_retrieval/02_weaviate_adapter.md` | Adapter Weaviate com hybrid search |
| 2.3 | `fase2_retrieval/03_embedding_service.md` | Serviço de embeddings BGE-M3 e MiniLM |
| 2.4 | `fase2_retrieval/04_ingestion_pipeline.md` | Pipeline de ingestão SQLite → Weaviate |
| 2.5 | `fase2_retrieval/05_prompt_builder.md` | Prompt builder com grounding estrito |
| 2.6 | `fase2_retrieval/06_ollama_rag_service.md` | Adapter Ollama + RAG Service principal |

---

## Fase 3 — Interface e Observabilidade

| Step | Arquivo de Prompt | Descrição |
|---|---|---|
| 3.1 | `fase3_ui/01_streamlit_ui.md` | Interface Streamlit com painel de debug |

---

## Fase 4 — Qualidade e Testes

| Step | Arquivo de Prompt | Descrição |
|---|---|---|
| 4.1 | `fase4_qualidade/01_testes_unitarios.md` | Testes unitários com pytest e mocks |
| 4.2 | `fase4_qualidade/02_testes_integracao.md` | Testes de integração com serviços reais |
| 4.3 | `fase4_qualidade/03_validacao_final.md` | Lint, typing, smoke test e README |

---

## Critérios de Aceite por Fase

### Fase 1
- [ ] `docker compose -f compose.infra.yml up -d` sobe sem erros
- [ ] `python -c "from app.config import get_settings; print(get_settings())"` executa sem erros
- [ ] `ruff check app/` retorna zero erros
- [ ] `mypy app/` retorna zero erros críticos

### Fase 2
- [ ] `python -m app.ingestion.seed_data` popula o SQLite
- [ ] `python -m app.ingestion.run_ingestion` indexa no Weaviate e loga relatório JSON
- [ ] Query via RAGService retorna RAGResponse com todos os campos

### Fase 3
- [ ] `streamlit run app/ui/main.py` abre no browser
- [ ] Busca retorna resposta grounded com scores visíveis
- [ ] Prompt final visível no painel de debug
- [ ] Query sem contexto retorna "Não encontrei informação suficiente para responder."

### Fase 4
- [ ] `pytest tests/unit/ -v` — todos os testes passam
- [ ] `ruff check app/ tests/` — zero erros
- [ ] `mypy app/` — zero erros com strict mode
- [ ] Smoke test manual validado nas 3 queries de teste
