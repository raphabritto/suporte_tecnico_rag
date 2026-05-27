# Prompt 2.3 — Serviço de Embeddings

## Contexto
Projeto `suporte_tecnico_rag`. Weaviate adapter criado no passo anterior.
Criar a camada de embeddings com suporte a dois modelos intercambiáveis.

## Prompt

Crie o serviço de embeddings em `app/embeddings/`.

Use `sentence-transformers` para gerar os vetores localmente.

**`app/embeddings/protocols.py`** — Protocol `EmbeddingModel`:
- `embed_text(text: str) -> list[float]`
- `embed_batch(texts: list[str]) -> list[list[float]]`
- `model_name: str` (property)

**`app/embeddings/bge_model.py`** — Classe `BGEEmbeddingModel`:
- Carrega BAAI/bge-m3 via sentence-transformers
- Implementa EmbeddingModel protocol
- Lazy loading (carrega o modelo na primeira chamada)

**`app/embeddings/minilm_model.py`** — Classe `MiniLMEmbeddingModel`:
- Carrega all-MiniLM-L6-v2 via sentence-transformers
- Implementa EmbeddingModel protocol
- Lazy loading

**`app/embeddings/factory.py`** — `get_embedding_model(model_name: str) -> EmbeddingModel`:
- Aceita "bge-m3" ou "all-minilm-l6-v2"
- Levanta ValueError para modelos desconhecidos
- Loga o modelo carregado

**Formato do texto para embedding** (conforme PRD seção 9.2):
```
Título: {titulo}

Categoria: {categoria}

Conteúdo:
{conteudo}
```

Crie helper `format_article_for_embedding(article: SupportArticle) -> str`
em `app/embeddings/utils.py`.

Logue tempo de geração de embedding com loguru.
Tipagem completa com mypy strict.

## Critério de Aceite
- `get_embedding_model("bge-m3")` retorna instância válida
- `get_embedding_model("all-minilm-l6-v2")` retorna instância válida
- `get_embedding_model("desconhecido")` levanta ValueError
- `embed_text("teste")` retorna lista de floats não vazia
- `mypy app/embeddings/` retorna zero erros
