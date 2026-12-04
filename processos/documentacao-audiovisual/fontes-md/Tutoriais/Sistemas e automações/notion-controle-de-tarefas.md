# Notion: Controle de tarefas e página Consolidado

## Onde está
| Item | Identificador |
|---|---|
| Banco "Controle de tarefas" (use como `parent` ao criar páginas) | `3ab1bfee-4b2a-8032-b142-fff4a2e88fd7` |
| Fonte de dados do mesmo banco (`collection://`) | `3ab1bfee-4b2a-80b3-9cfe-000b5862b517` (usar para consultar e ver o schema; **não** como parent: dá erro 404) |
| Página "Consolidado 28/10 — Sessão de trabalho" | `4071bfee-4b2a-81fb-b429-d5c007399f50` · https://app.notion.com/p/4071bfee4b2a81fbb429d5c007399f50 |

A página Consolidado reúne, como subpáginas, a análise da 1:1 com a Luana (26/10), o formato de entregas que a Luana espera, o mapeamento dos 8 gargalos Fast Mídia, a análise das dailies dos Fasts (27 e 28/10), as 10 micro-entregas pendentes e o Plano de Ação. Contém análises internas: **manter acesso restrito**.

## Valores aceitos no campo multi-select de categoria
Usar exatamente o texto com emoji:
`💬 Solicitação de recurso` · `💅 Aperfeiçoar` · `⚙️ Operacional` · `👥 Gestão de pessoas` · `📈 Desenvolvimento` · `🐞 Bug`
Valor fora desta lista dá erro de validação. Conferir o nome da propriedade no schema (`notion-fetch` na fonte de dados).

## Como criar uma tarefa
1. `notion-create-pages` com `parent` = banco (ID da primeira linha da tabela), propriedades conforme o schema.
2. Título curto com verbo; descrição com origem (reunião, data) e prazo.
3. Tarefa nascida de combinado em 1:1 ou daily entra com dono e prazo (ver `Processo de 1-1` e `Dailies`).

## Como editar páginas
- `notion-update-page` exige o campo `command`: `update_properties`, `update_content`, `replace_content`, `insert_content`, `apply_template` ou `update_verification`.
- `replace_content` usa o campo **`new_str`** (não `content`).
- `replace_content` **apaga subpáginas** que não estiverem no novo texto. Para preservá-las, repetir cada uma com a tag `<page url="..."></page>` no lugar certo.
- Tags de página só aceitam título de um parágrafo; fechar sempre com `</page>`.
- Criação de várias páginas pode ser assíncrona: acompanhar com `notion-get-async-task`.

## Boas práticas
- Buscar antes com `notion-search` e `notion-fetch` (o ID que aparece na URL do banco nem sempre é o ID real do banco).
- Sem dados confidenciais de pessoas nas tarefas: descrever o trabalho, não a pessoa.
- Combinados vindos só do WhatsApp recebem o flag "NÃO DEVIDAMENTE FORMALIZADO" até haver e-mail ou ata.
