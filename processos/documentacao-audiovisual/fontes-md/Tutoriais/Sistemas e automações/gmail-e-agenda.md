# Gmail e Google Agenda pelo Claude

Conectores ligados na conta da supervisão (diana.savi@ no domínio Vanguarda). Todos funcionam pelo navegador e pelas ferramentas do Claude; **nada é enviado sem confirmação explícita**.

## Rascunhos de e-mail (`create_draft`)
| Campo | Uso |
|---|---|
| `to`, `cc`, `bcc` | Listas de endereços simples |
| `subject` | Assunto |
| `htmlBody` | Corpo em HTML (título `h3`, listas `ol`/`ul`, `b` para destaque). Se enviar também `body`, ele serve de texto simples |
| `includeSignature` | `true` para anexar a assinatura configurada no Gmail |
| `replyToMessageId` | Para responder dentro de uma conversa |

- O retorno traz `id`, `threadId` e `viewUrl` (link para abrir o rascunho no Gmail).
- Anexos vão em base64 dentro da chamada: **inviável para PDFs grandes** (~1 MB). Usar link do Drive.
- Processo de redação, formato e checklist: `Processos\Administrativos\Formalização por e-mail`.
- Enviar: a supervisora abre o rascunho e envia. A ferramenta de envio existe, mas só é usada com pedido explícito.

## Ler e-mails
- `search_threads` com a sintaxe do Gmail (`newer_than:1d`, `from:`, `subject:`), depois `get_thread` (traz `htmlBody` e `plaintextBody`).
- E-mails "Meeting records" do Meet trazem os links das transcrições e gravações (ver `ler-transcricoes-gdoc.md`).

## Google Agenda (`list_events`)
- Datas em horário local, **sem fuso e sem "Z"** (ex.: `2026-11-02T00:00:00`); o servidor resolve o fuso (Manaus).
- Achar as 1:1s da semana: `startTime` e `endTime` da semana e `fullText = "1:1"`, `orderBy = startTime`.
- Eventos recorrentes vêm com `recurringEventId` e `originalStartTime`; o link do Meet está em `conferenceData`.
- Os eventos de 1:1 têm título "1:1 Nome / Diana" e Meet com gravação e transcrição.

## Observações
- O endereço de e-mail de uma pessoa pode aparecer em formatos diferentes (por exemplo, com e sem ponto no sobrenome) em convite de agenda e em rascunho. Conferir no diretório antes de enviar.
- Fuso de referência: Manaus (UTC-4). O Meet registra o horário de início no título da transcrição.
