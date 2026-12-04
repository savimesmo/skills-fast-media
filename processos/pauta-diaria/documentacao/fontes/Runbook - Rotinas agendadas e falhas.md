# Runbook - Rotinas agendadas (09h, 14h e 19h) e o que fazer quando falham

| Campo | Conteúdo |
|---|---|
| Status | Em execução desde outubro/2026 |
| Detalhes completos | Ver o POP "Rotina diária: Pauta do dia, Fechamento e e-mail" |

## 1. O que roda
Três tarefas, de segunda a sexta, às 09:00, 14:00 e 19:00 (horário de Manaus). Cada uma lê iClips, WhatsApp e Google Chat, publica a Pauta do dia e o Fechamento, guarda o estado do dia, envia a mensagem de WhatsApp ao Inbox Claude e, às 19h, o e-mail à Luana com os 3 PDFs.

## 2. Falhas e respostas
| Situação | O que fazer |
|---|---|
| iClips pedindo login | Tentar entrar uma vez pelo Google, na conta da Diana (regra de 06/11). Se não entrar, parar na hora, gravar o aviso do dia, avisar a Diana e não publicar nem enviar e-mail. A Diana entra no painel do navegador e a tarefa é rodada de novo. |
| Computador desligado ou app fechado | A tarefa roda na próxima abertura. Registrar o horário real de leitura. Se o dia inteiro passou sem nada, é dia off: nada é executado nem enviado. |
| Atraso maior que 60 minutos | Marcar "checagem atrasada" na página, no PDF e no e-mail. |
| Fim de semana ou feriado | Dia off. Conferir `feriados.json`. |
| Ponte do WhatsApp desligada | Rodar `iniciar_ponte.ps1`. Se travar na descoberta de grupos, reiniciar. |
| Pasta do Drive não encontrada | Conferir a unidade pela conta corporativa (a letra pode mudar; listar G:, H:, I: e J:). Se não salvar, avisar no e-mail e guardar os PDFs em `estado/AAAA-MM-DD/19h/pdfs`. |
| Duas checagens em sequência | Executar uma por vez, nunca em paralelo. |

## 3. Regras para quem opera
- Sempre reler o iClips no momento da checagem; nunca usar estado salvo para dizer o que foi entregue.
- Nunca sobrescrever os arquivos de trabalho do dia ao revisar o dia anterior; usar a cópia em `estado/<dia anterior>/revisao`.
- E-mail automático: somente para a Luana.
- Mensagem de WhatsApp: somente ao grupo autorizado, uma por checagem.

## 4. Mudanças recentes (19/11/2026)
- Hudson fora do time desde 03/11: removido das tarefas, da Pauta e do Fechamento.
- Regras de 05/11 a 16/11 (triagem completa, 3º ajuste, escopo de "parado", arte × Audiovisual) estão no POP da rotina.
- Materiais pelo Drive para computador, página só se não estiver no nosso Drive.

## 5. Antes de mudar uma regra
Registrar a regra no POP da rotina, com data e quem pediu, antes de alterar a tarefa agendada.
