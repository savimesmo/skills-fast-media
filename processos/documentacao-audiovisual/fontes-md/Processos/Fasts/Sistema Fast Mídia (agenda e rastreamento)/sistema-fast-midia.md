# Sistema Fast Mídia: agenda, briefing, Notion e rastreamento

**Status geral:** piloto. A agenda web, o Notion, o Drive, o Calendar e o briefing funcionam. O envio de WhatsApp está pendente por falta de número dedicado. O rastreamento por GPS foi aprovado com desenvolvimento agendado para 26 a 30/10; não há evidência de conclusão nas fontes.
**Código:** repositório Fast-Midia-Tools (privado) e pasta local `D:\Vibecodas\Claude\Fast-Midia-Tools`. Contas, IDs de script e tokens não ficam neste documento.
**Documentos de apoio:** pasta [Documentos/Fasts/Sistema Fast Mídia](../../../Documentos/Fasts/Sistema%20Fast%20M%C3%ADdia/).

## O que o sistema faz

1. A supervisora abre a **agenda web** e vê a disponibilidade de cada Fast (dois blocos por dia: 08:00–12:00 e 13:00–17:00), a partir dos Google Calendários compartilhados.
2. Clica em um Fast disponível e preenche o agendamento: cliente, WhatsApp do analista, prazo e bloco de edição.
3. O sistema, sozinho:
   - cria a **página do job no Notion**, status "Aguardando briefing";
   - cria ou localiza as **subpastas do cliente no Drive**;
   - bloqueia o **Google Calendar** do Fast;
   - envia **WhatsApp ao analista** (link do briefing e pasta de ingest) e **ao Fast** (dados do job).
4. O Fast preenche o **briefing no Google Forms** (link com ID do job pré-preenchido): local, roteiro, se precisa de 99.
5. Comprovantes de 99 são anexados ao job; uma validação diária confere (planejada).

## Regras de uso (processos operacionais v1.0, set/2026)

- Todo job novo entra pelo link de agendamento, nunca por DM.
- Mínimo de 2 horas entre o fim de uma gravação e o início da próxima; sem agendamento duplo no dia sem aprovação.
- Material bruto na pasta de ingest em até 24h depois da gravação.
- Nenhuma gravação começa sem briefing preenchido; se o briefing não chegou, chamar a supervisão.
- Comprovante de 99 (ida e volta) no mesmo dia; sem eles o job não conclui.
- O texto completo está em [processos-operacionais_v1.0_set2026.md](../../../Documentos/Fasts/Sistema%20Fast%20M%C3%ADdia/processos-operacionais_v1.0_set2026.md). Falta a assinatura de aprovação da Luana.

## Stack

Google Apps Script (backend e agenda web), Notion API (jobs), Google Drive, Google Calendar, Google Forms (briefing), WhatsApp Cloud API (Meta), deploy com clasp.

## Pendências do WhatsApp

| Item | Status |
|---|---|
| App Meta criado e sandbox testado | Concluído |
| Número dedicado para o bot | Aguardando compra do chip |
| Registro do número de produção e token permanente | Depois do número |

No sandbox, a mensagem só chega a números cadastrados como teste. Enquanto isso, se o envio falhar, o sistema avisa a supervisora por e-mail. Alternativa sem custo: cada Fast manda "bom dia" por WhatsApp todo dia.

## Triggers

| Função | Frequência |
|---|---|
| Manter janela de serviço do WhatsApp (`waKeepAlive`) | Diário, 08:30–09:00 |
| Validar comprovantes de 99 (`validarComprovantes99`) | Diário, 08:00–09:00 |
| `onFormSubmit` do briefing | No projeto do Google Forms |

Depois de qualquer mudança no código, publicar sempre um **novo deploy** (`clasp push --force` e `clasp deploy`); atualizar um deploy existente deixa a versão antiga em cache.

## Diagnóstico rápido

- Agenda vazia: o calendário do Fast não está compartilhado com a conta que faz o deploy; ver as execuções no editor do Apps Script.
- WhatsApp não chega: rodar `testarWhatsApp()`. Erro 401 = token expirado; 131030 = número fora da lista de teste; 400 = número em formato errado (DDI+DDD+número, sem `+`).
- Página não abre: conferir o acesso no manifesto (`ANYONE` para conta Gmail, `DOMAIN` para Workspace) e criar novo deploy.

## Rastreamento em tempo real (GPS)

- **Objetivo:** a supervisão ver onde cada Fast está durante o expediente, para saber quem está perto de um cliente em job urgente.
- **Arquitetura:** OwnTracks (celular) → API na Vercel → Supabase (Realtime) → dashboard com Leaflet.
- **Custo adicional:** zero, usa a infraestrutura já contratada.
- **Fases:** MVP (26–27/10), produção com os 3 Fasts (28–29/10), melhorias (30/10).
- **Privacidade:** rastreamento só em horário de expediente.
- **Decisões pendentes para a liderança:** domínio (subdomínio da Vanguarda ou URL da Vercel), quem pode ver o dashboard, horário (08–18h ou sempre), histórico (7 dias ou só posição atual), projeto Supabase (existente ou dedicado).
- Proposta completa: [proposta-rastreamento-realtime.md](../../../Documentos/Fasts/Sistema%20Fast%20M%C3%ADdia/proposta-rastreamento-realtime.md).

## Em aberto

- Comprar o número dedicado e concluir o WhatsApp.
- Confirmar se o rastreamento foi construído e se está em uso.
- Responder as cinco decisões pendentes do rastreamento, com atenção à privacidade dos Fasts.
- Decidir a relação entre o Trello (rastreabilidade) e o Notion de controle de jobs do sistema.
