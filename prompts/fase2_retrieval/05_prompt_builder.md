# Prompt 2.5 — Prompt Builder e Grounding

## Contexto
Projeto `suporte_tecnico_rag`. Pipeline de retrieval funcional.
Criar o componente que monta o prompt grounded para o LLM.

## Prompt

Crie o prompt builder em `app/prompts/prompt_builder.py`.

**Templates** (arquivos de texto, não f-strings inline):

`app/prompts/templates/rag_system.txt`:
```
Você é um assistente técnico especializado em suporte de TI.
Responda SOMENTE com base nas informações fornecidas no contexto abaixo.
Não utilize conhecimento externo. Não invente informações.
Se o contexto não contiver informação suficiente para responder, responda exatamente:
"Não encontrei informação suficiente para responder."
Seja objetivo, técnico e direto.
```

`app/prompts/templates/rag_user.txt`:
```
Contexto:
{context}

Pergunta: {query}

Resposta:
```

**Classe `PromptBuilder`**:

- `build_rag_prompt(query: str, context_docs: list[SearchResult]) -> str`
  - Se `context_docs` for vazio: retorna prompt que instrui o LLM a responder com a mensagem padrão
  - Monta contexto numerando cada documento com título, categoria, score e conteúdo completo
  - Lê templates dos arquivos `.txt`

- `_format_context(docs: list[SearchResult]) -> str` (método privado)
  - Formato por documento:
    ```
    [Documento 1] Título: {titulo} | Categoria: {categoria} | Score: {score:.4f}
    {conteudo}
    ---
    ```

- `load_template(name: str) -> str` (método privado)
  - Lê o arquivo de template pelo nome

Tipagem completa com mypy strict.

## Critério de Aceite
- Prompt com 3 documentos contém todos os títulos e categorias
- Prompt com lista vazia gera instrução para resposta padrão
- Query original aparece no prompt final
- `mypy app/prompts/` retorna zero erros
