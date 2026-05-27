# Prompt 4.3 — Validação Final

## Contexto
Projeto `suporte_tecnico_rag`. Implementação e testes completos (Fases 1-4.2).
Executar validação final, corrigir problemas encontrados e documentar o projeto.

## Prompt

Execute a validação final completa do projeto e corrija os problemas encontrados.

**1. Lint e formatação**:
- Execute `ruff check app/ tests/ --fix` e corrija todos os erros restantes manualmente
- Execute `black app/ tests/` para formatação uniforme
- Resultado esperado: zero warnings e zero erros

**2. Tipagem**:
- Execute `mypy app/ --strict`
- Corrija todos os erros de tipagem
- Regra: sem `# type: ignore` a não ser que seja absolutamente impossível tipar corretamente
- Documente qualquer `# type: ignore` com comentário explicando o motivo

**3. Testes unitários**:
- Execute `pytest tests/unit/ -v --tb=short`
- Todos devem passar
- Execute `pytest tests/unit/ --cov=app --cov-report=term-missing`
- Cobertura mínima esperada: 70%

**4. Smoke test manual** (requer infra rodando):
Execute em sequência:
```bash
# Sobe infra
docker compose -f compose.infra.yml up -d

# Aguarda Weaviate e Ollama ficarem healthy
# (aguardar ~30s)

# Popula SQLite
python -m app.ingestion.seed_data

# Executa ingestão
python -m app.ingestion.run_ingestion
```

Valide o log de ingestão:
- `indexed` == `total_articles`
- `failed` == 0
- `duration_seconds` > 0

Suba a aplicação e teste via browser (http://localhost:8501):
```bash
streamlit run app/ui/main.py
```

Execute as 3 queries de validação:
- Query 1: "Erro de autenticação no banco de dados" → deve retornar artigos relevantes
- Query 2: "ORA-01017" → deve retornar o artigo específico desse erro
- Query 3: "Qual a capital da França?" → deve retornar "Não encontrei informação suficiente para responder."

**5. Checklist de entrega**:

Infraestrutura:
- [ ] `docker compose -f compose.infra.yml up -d` sobe sem erros
- [ ] Weaviate responde em http://localhost:8080/v1/.well-known/ready
- [ ] Ollama responde em http://localhost:11434/api/tags

Pipeline:
- [ ] Ingestão executa sem erros
- [ ] Log JSON de ingestão gerado corretamente
- [ ] Hybrid search retorna resultados com scores

Interface:
- [ ] Streamlit abre sem erros
- [ ] Query 1 retorna resposta grounded
- [ ] Query 2 retorna artigo específico do código de erro
- [ ] Query 3 retorna mensagem de contexto insuficiente
- [ ] Scores visíveis na UI
- [ ] Prompt final visível no expander

Qualidade:
- [ ] `ruff check app/ tests/` — zero erros
- [ ] `black --check app/ tests/` — zero erros
- [ ] `mypy app/ --strict` — zero erros
- [ ] `pytest tests/unit/ -v` — todos os testes passam

**6. README.md** — crie/atualize com seções:
- Visão geral do projeto (2-3 linhas)
- Stack tecnológica (tabela)
- Pré-requisitos
- Como subir o ambiente (`make infra-up` ou docker compose)
- Como executar a ingestão (`make ingest`)
- Como rodar a aplicação (`make app-up` ou streamlit)
- Como rodar os testes (`make test`)
- Como trocar o modelo de embedding (via sidebar ou .env)
- Estrutura do projeto
- Variáveis de ambiente (tabela com descrição e default)

## Critério de Aceite Final
Todos os itens do checklist marcados como concluídos.
