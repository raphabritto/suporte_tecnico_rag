# Product Requirements Document (PRD)
## Projeto de Busca Híbrida RAG para Suporte Técnico

---

# 1. Visão Geral

## 1.1 Objetivo do Projeto

Construir um MVP (Minimum Viable Product) de uma plataforma RAG (Retrieval-Augmented Generation) híbrida para suporte técnico, focada em validar:

- qualidade da recuperação híbrida;
- eficiência de embeddings em português brasileiro;
- grounding do LLM;
- comportamento de busca semântica e lexical;
- viabilidade operacional local/on-premise.

A solução será utilizada inicialmente como laboratório técnico e ambiente de experimentação para avaliação de estratégias de retrieval em bases estruturadas de troubleshooting técnico.

---

## 1.2 Visão do Produto

O sistema permitirá que um usuário realize consultas em linguagem natural sobre erros técnicos, problemas operacionais e troubleshooting, utilizando uma interface web simples.

A aplicação executará:

1. recuperação híbrida (BM25 + vetorial);
2. ranking de documentos relevantes;
3. construção de prompt contextual;
4. geração de resposta grounded utilizando LLM local.

O sistema deverá responder exclusivamente com base no contexto recuperado.

Quando não houver informação suficiente:

> “Não encontrei informação suficiente para responder.”

---

# 2. Contexto

## 2.1 Problema

Bases técnicas frequentemente possuem:

- códigos de erro específicos;
- terminologias técnicas;
- descrições ambíguas;
- troubleshooting textual curto.

Sistemas exclusivamente vetoriais podem falhar em:

- correspondência lexical;
- códigos específicos;
- erros técnicos exatos.

Sistemas exclusivamente BM25 podem falhar em:

- semântica;
- linguagem natural;
- consultas descritivas.

---

## 2.2 Motivação

Validar uma arquitetura híbrida moderna utilizando:

- Weaviate;
- LlamaIndex;
- Ollama;
- embeddings multilíngues;
- busca híbrida;
- LLM local.

---

## 2.3 Escopo Inicial

O projeto será:

- local-only;
- single-user;
- baixa criticidade;
- sem autenticação;
- focado em laboratório técnico.

---

# 3. Objetivos

## 3.1 Objetivos Funcionais

- Permitir consultas técnicas em linguagem natural;
- Recuperar artigos relevantes utilizando busca híbrida;
- Gerar respostas técnicas grounded;
- Exibir documentos recuperados e scores;
- Permitir análise visual da qualidade do retrieval.

---

## 3.2 Objetivos Técnicos

- Validar embeddings em PT-BR;
- Comparar BGE-M3 vs all-MiniLM-L6-v2;
- Validar comportamento do hybrid search;
- Avaliar grounding do LLM;
- Validar arquitetura modular evolutiva.

---

## 3.3 Objetivos Não Funcionais

- Baixo custo operacional;
- Simplicidade arquitetural;
- Reprodutibilidade local;
- Evolução futura facilitada;
- Boa observabilidade do pipeline RAG.

---

# 4. Escopo

## 4.1 Dentro do Escopo

- Busca híbrida BM25 + vetorial;
- SQLite como fonte relacional;
- Weaviate como banco vetorial;
- Ollama local;
- LlamaIndex;
- Interface web simples;
- Prompt engineering grounded;
- Observabilidade visual;
- Ingestão manual inicial;
- Comparação de embeddings.

---

## 4.2 Fora do Escopo

- Multiusuário;
- Autenticação;
- RBAC;
- APIs públicas;
- Deploy cloud;
- Streaming;
- Memória conversacional;
- Agentes autônomos;
- OCR;
- PDFs;
- Upload de arquivos;
- Observabilidade enterprise;
- Fine-tuning;
- Reranking;
- Kubernetes.

---

# 5. Requisitos Funcionais

## RF-01 — Consulta em Linguagem Natural

O sistema deve permitir consultas textuais em português brasileiro.

---

## RF-02 — Busca Híbrida

O sistema deve executar busca híbrida utilizando:

- BM25;
- busca vetorial;
- similaridade cosseno.

---

## RF-03 — Recuperação Top-K

O sistema deve recuperar exatamente os 3 documentos mais relevantes.

Valor definido:

Top-K:

K = 3

---

## RF-04 — Grounded Generation

O LLM deve responder apenas utilizando o contexto recuperado.

---

## RF-05 — Tratamento de Contexto Insuficiente

Quando o contexto for insuficiente:

> “Não encontrei informação suficiente para responder.”

---

## RF-06 — Exibição de Debug Técnico

A interface deve exibir:

- documentos recuperados;
- scores;
- ranking;
- prompt final enviado ao LLM.

---

## RF-07 — Comparação de Embeddings

O sistema deve permitir alternância interna entre:

- BGE-M3;
- all-MiniLM-L6-v2.

---

## RF-08 — Ingestão Manual

O sistema deve permitir carga inicial manual de dados no SQLite.

---

## RF-09 — Interface Web

O sistema deve disponibilizar interface web simples baseada em campo de busca textual.

---

# 6. Requisitos Não Funcionais

## RNF-01 — Execução Local

Toda a solução deve executar localmente.

---

## RNF-02 — Simplicidade Operacional

A solução deve ser executável via Docker Compose.

---

## RNF-03 — Modularidade

O projeto deve possuir arquitetura modular evolutiva.

---

## RNF-04 — Strong Typing

O projeto deve utilizar tipagem forte com MyPy e Pydantic.

---

## RNF-05 — Observabilidade Visual

O sistema deve permitir inspeção visual do pipeline RAG.

---

## RNF-06 — Baixo Acoplamento

O projeto deve minimizar acoplamento direto ao LlamaIndex e Weaviate.

---

## RNF-07 — Reprodutibilidade

O ambiente deve ser reproduzível via Docker Compose.

---

## RNF-08 — Grounding Estrito

O sistema deve minimizar hallucinations.

---

## RNF-09 — Qualidade de Código

O projeto deve utilizar:

- Ruff;
- Black;
- MyPy;
- Pytest;
- pre-commit.

---

# 7. Arquitetura Proposta

## 7.1 Visão Geral

Arquitetura modular monolítica.

---

## 7.2 Fluxo Arquitetural

```text
Usuário
   ↓
Streamlit UI
   ↓
Application Layer
   ↓
Retrieval Service
   ↓
Weaviate Hybrid Search
   ↓
LlamaIndex
   ↓
Ollama
   ↓
Resposta Grounded
```

---

## 7.3 Stack Tecnológica

| Camada | Tecnologia |
|---|---|
| UI | Streamlit |
| Orquestração RAG | LlamaIndex |
| Banco Vetorial | Weaviate |
| Persistência Relacional | SQLite |
| LLM Runtime | Ollama |
| Embeddings | BGE-M3 |
| Embedding Alternativo | all-MiniLM-L6-v2 |
| Linguagem | Python |
| Containers | Docker Compose |
| Configuração | Pydantic Settings |
| Qualidade | Ruff + MyPy + Pytest |
| KB Desenvolvimento | Context7 MCP |

---

## 7.4 Estrutura Recomendada do Projeto

```text
app/
├── ui/
├── application/
├── domain/
├── infrastructure/
├── retrieval/
├── embeddings/
├── llm/
├── prompts/
├── ingestion/
├── observability/
├── config/
└── shared/
```

---

# 8. Integrações

## 8.1 SQLite

Fonte relacional dos documentos.

---

## 8.2 Weaviate

Responsável por:

- armazenamento vetorial;
- BM25;
- hybrid search.

---

## 8.3 Ollama

Execução local do LLM.

Modelo recomendado:

- Qwen3 8B Q4_K_M.

Alternativa:

- Llama 3.1 8B.

---

## 8.4 LlamaIndex

Responsável por:

- orchestration;
- retrieval;
- integração RAG.

---

## 8.5 Context7 MCP

Base de conhecimento técnica utilizada durante o desenvolvimento.

---

# 9. Modelo de Dados

## 9.1 Tabela SQLite

Tabela: support_articles

| Campo | Tipo | Descrição |
|---|---|---|
| id | INTEGER PK | Identificador |
| titulo | TEXT | Título do problema |
| conteudo | TEXT | Solução/troubleshooting |
| categoria | TEXT | Categoria do problema |
| data_atualizacao | DATETIME | Controle de atualização |

---

## 9.2 Documento Vetorial

Estrutura sugerida:

```text
Título: {titulo}

Categoria: {categoria}

Conteúdo:
{conteudo}
```

---

## 9.3 Metadata Vetorial

```json
{
  "id": 1,
  "categoria": "Banco",
  "data_atualizacao": "2026-05-26"
}
```

---

# 10. Infraestrutura

## 10.1 Ambiente Alvo

- MacBook Air M2;
- 16GB RAM;
- 500GB SSD.

---

## 10.2 Modelo Operacional

- local-only;
- single-user;
- ambiente de laboratório.

---

## 10.3 Containers

| Serviço | Tecnologia |
|---|---|
| app | Python + Streamlit |
| vector-db | Weaviate |
| llm | Ollama |

---

## 10.4 Docker Compose

Estrutura recomendada:

```text
compose.app.yml
compose.infra.yml
```

---

## 10.5 Portas

| Serviço | Porta |
|---|---|
| Streamlit | 8501 |
| Weaviate | 8080 |
| Ollama | 11434 |

---

# 11. Segurança

## 11.1 Estratégia

A segurança enterprise está fora do escopo do MVP.

---

## 11.2 Decisões

| Tema | Decisão |
|---|---|
| Autenticação | Não |
| RBAC | Não |
| Multiusuário | Não |
| HTTPS | Não |
| Exposição externa | Proibida |
| Ambiente | Local |

---

## 11.3 Recomendações

- Utilizar localhost apenas;
- Não expor portas publicamente;
- Separar configurações por ambiente.

---

# 12. Observabilidade

## 12.1 Estratégia

Observabilidade visual/manual focada em debugging do pipeline RAG.

---

## 12.2 Itens Visíveis na UI

- prompt final;
- scores;
- documentos recuperados;
- ranking;
- categorias.

---

## 12.3 Logging

Logging estruturado em JSON.

Exemplo:

```json
{
  "query": "erro 503",
  "embedding": "bge-m3",
  "top_k": 3,
  "retrieval_time_ms": 120,
  "llm_time_ms": 3400
}
```

---

## 12.4 Fora do Escopo

- OpenTelemetry;
- Prometheus;
- Grafana;
- APM;
- distributed tracing.

---

# 13. Pipeline CI/CD

## 13.1 Estratégia

Pipeline simplificado para garantir:

- qualidade;
- padronização;
- lint;
- testes básicos.

---

## 13.2 Ferramentas

| Ferramenta | Objetivo |
|---|---|
| Ruff | Lint |
| Black | Formatação |
| MyPy | Tipagem |
| Pytest | Testes |
| pre-commit | Qualidade local |

---

## 13.3 Pipeline Recomendado

```text
Commit
   ↓
Pre-commit
   ↓
Lint
   ↓
Typing
   ↓
Tests
   ↓
Build Docker
```

---

## 13.4 Deploy

Inicialmente manual/local.

---

# 14. Riscos

| Risco | Impacto | Mitigação |
|---|---|---|
| Retrieval ruim | Alto | Hybrid search + tuning |
| Hallucination | Alto | Grounding estrito |
| Dataset pequeno | Médio | Criar casos ambíguos |
| Acoplamento ao LlamaIndex | Médio | Adapter layer |
| Overengineering | Médio | Modularidade pragmática |
| Thermal throttling | Médio | Modelos 7B quantizados |
| Embeddings inadequados | Alto | Comparação BGE vs MiniLM |
| Prompt mal estruturado | Alto | Prompt versionado |

---

# 15. Roadmap

## Fase 1 — Foundation

- Estrutura do projeto;
- Docker Compose;
- SQLite;
- Weaviate;
- Ollama;
- Streamlit.

---

## Fase 2 — Retrieval MVP

- Ingestão manual;
- Embeddings;
- Hybrid search;
- Prompt grounding.

---

## Fase 3 — Observabilidade

- Exibição de scores;
- Prompt final;
- Debug retrieval.

---

## Fase 4 — Qualidade

- Comparação de embeddings;
- Ajuste de alpha;
- Testes semânticos.

---

## Fase 5 — Evolução Futura

Possíveis evoluções:

- APIs REST;
- autenticação;
- cloud deployment;
- multiusuário;
- reranking;
- avaliação automatizada;
- ingestão contínua.

---

# 16. Critérios de Aceite

## Funcionais

- Usuário consegue realizar consulta;
- Sistema retorna Top-K=3;
- LLM responde grounded;
- Sistema exibe scores;
- Sistema exibe documentos recuperados;
- Sistema exibe prompt final.

---

## Técnicos

- Ambiente sobe via Docker Compose;
- Ollama responde localmente;
- Weaviate indexa corretamente;
- Embeddings funcionam;
- Logs estruturados disponíveis.

---

## Qualidade

- Código tipado;
- Ruff sem erros;
- MyPy sem erros críticos;
- Testes básicos funcionando.

---

# 17. Backlog Inicial

## Infraestrutura

- [ ] Criar estrutura do repositório
- [ ] Configurar Docker Compose
- [ ] Configurar Ollama
- [ ] Configurar Weaviate
- [ ] Configurar SQLite

---

## Desenvolvimento

- [ ] Criar camada de configuração
- [ ] Criar adapter do Weaviate
- [ ] Criar adapter do Ollama
- [ ] Criar service layer
- [ ] Criar pipeline de ingestão
- [ ] Criar retrieval híbrido
- [ ] Criar prompt builder
- [ ] Criar grounded response handler

---

## UI

- [ ] Criar interface Streamlit
- [ ] Criar input de pergunta
- [ ] Criar painel de resposta
- [ ] Criar painel de debug
- [ ] Exibir scores
- [ ] Exibir prompt final

---

## Qualidade

- [ ] Configurar Ruff
- [ ] Configurar Black
- [ ] Configurar MyPy
- [ ] Configurar Pytest
- [ ] Configurar pre-commit

---

# 18. Decisões Arquiteturais

| Tema | Decisão |
|---|---|
| Arquitetura | Modular monolith |
| Banco relacional | SQLite |
| Banco vetorial | Weaviate |
| Retrieval | Hybrid search |
| LLM runtime | Ollama |
| Modelo LLM | Qwen3 8B |
| Framework RAG | LlamaIndex |
| UI | Streamlit |
| Segurança | local-only |
| Observabilidade | visual/manual |
| Prompting | grounded |
| Temperatura | 0 |
| Top-K | 3 |
| Chunking | desnecessário |
| Conversação | fora do escopo |
| Reranking | fora do escopo |

---

# 19. Estimativas de Complexidade

| Área | Complexidade |
|---|---|
| Docker Compose | Baixa |
| SQLite | Baixa |
| Streamlit | Baixa |
| Ollama | Média |
| Weaviate | Média |
| Hybrid Search | Média |
| Prompt Engineering | Média |
| Embeddings | Média |
| Observabilidade | Baixa |
| Modularização | Média |
| Grounding | Média |

---

# 20. Dependências

## Dependências Técnicas

- Python 3.11+
- Docker
- Docker Compose
- Ollama
- Weaviate
- SQLite
- LlamaIndex
- Streamlit

---

## Dependências Python

- llama-index
- weaviate-client
- streamlit
- sentence-transformers
- pydantic
- pydantic-settings
- sqlalchemy
- pytest
- ruff
- mypy

---

## Dependências Operacionais

- MacBook Air M2
- 16GB RAM
- Espaço local para modelos Ollama

---

# 21. Conclusão

O projeto foi desenhado como uma plataforma RAG híbrida focada em:

- simplicidade operacional;
- grounding forte;
- observabilidade do retrieval;
- experimentação técnica controlada;
- arquitetura evolutiva.

A solução evita overengineering enquanto mantém:

- boas práticas modernas;
- modularidade;
- extensibilidade futura;
- qualidade de engenharia.

O MVP será utilizado como laboratório técnico para validação de retrieval híbrido, embeddings e comportamento de LLMs locais em português brasileiro.

