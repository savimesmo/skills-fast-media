# Rotinas do Audiovisual: visão geral e como fazemos

Atualizado em 19/11/2026. Resumo operacional de todas as rotinas do time de edição: quando acontecem, quem faz, como fazemos, o que sai e onde está o detalhe. Time de edição atual: **Vinicius, Guilherme e Diana (como executora e supervisão)**. O Hudson saiu do time em 03/11/2026 e não entra mais em nenhuma lista, contagem, mensagem ou processo.

**Regra de ouro:** o iClips é a fonte da verdade. O que não está nele não aparece na carga, no custo nem no relatório. Fuso: Manaus. Dias off: sábado, domingo e feriados (`feriados.json`).

## 1. Mapa das rotinas

| Rotina | Quando | Quem | Saída | Detalhe |
|---|---|---|---|---|
| Pauta do dia, abertura | 09:00 (seg a sex) | Claude (tarefa agendada) | Pauta publicada no link fixo, mensagem no Inbox Claude | POP Rotina diária |
| Pauta do dia, meio do dia | 14:00 | Claude | Pauta atualizada, resumo da manhã × agora | POP Rotina diária |
| Fechamento e e-mail | 19:00 | Claude | Fechamento, 3 PDFs no Drive, e-mail para a Luana, mensagem | POP Rotina diária |
| Abertura individual do editor | 09:00 a 09:30 | Cada editor | Plano de ação por job | POP Abertura e fechamento do editor |
| Daily roteirizada | 09:30 (15 min) | Diana conduz | Ata de 5 linhas | POP Abertura e fechamento do editor |
| Devolução precoce | 09:00 a 09:30 | Editor e Diana | Job não executável volta cedo, com a pergunta objetiva | POP Devolução precoce |
| Pausa de fechamento do editor | 18:00 (15 a 20 min) | Cada editor | Texto informal até 18:20 | POP Abertura e fechamento do editor |
| Apontamento de horas | Durante todo o dia | Cada editor | Play e pause na etapa certa | POP Apontamento de horas |
| Registro no iClips | A cada alteração, troca de editor ou urgência | Editor, Diana, atendimento | Pedido e motivo registrados no job | POP Registro no iClips |
| Triagem de ajustes e refações | Em toda checagem | Claude, com validação da Diana | `FLAGS` e `DET` com origem e gravidade | POP Triagem e Classificação |
| Ponto de controle do 3º ajuste | Quando um job chega ao 3º pedido | Editor sinaliza, Diana e atendimento analisam | Encaminhamento com responsável e prazo | POP Regra do 3º ajuste |
| Relatório semanal | Sexta, com a checagem das 19:00 | Claude, Diana revisa | `relatorio-semanal` (md e html) | POP Relatório semanal |
| Fechamento mensal | Início do mês | Claude, Diana valida | Página por editor, resumo para a Luana | POP Fechamento mensal |

## 2. Rotina diária da Pauta (09h, 14h e 19h)

**Como funciona.** Três tarefas agendadas, de segunda a sexta, disparam às 09:00, 14:00 e 19:00 de Manaus. Cada uma lê iClips, WhatsApp e Google Chat (somente leitura), monta os dados do dia, gera as páginas e publica sempre no mesmo link. A única escrita permitida é a mensagem de WhatsApp ao grupo Inbox Claude.

**Antes de qualquer leitura:** conferir a data (fim de semana ou feriado = dia off, nada é executado), ligar a ponte do WhatsApp e abrir iClips e Google Chat. Se o iClips cair no login, tenta-se entrar uma vez pelo Google na conta da Diana (regra de 06/11); se não entrar, para na hora, grava o alerta e avisa a Diana.

**09h, abertura.**
1. Revisar o dia anterior: o que ficou parcial ou reprogramado pode ter sido concluído depois das 19h; corrigir e sobrescrever o fechamento do dia anterior.
2. Ler os pedidos de prioridade de todos os grupos autorizados desde o último fechamento.
3. Ler os jobs de vídeo abertos, o fluxo e a Deadline de cada um (e o solicitante); montar a pauta e as reservas de editor.
4. Triar **todos** os jobs com ajuste ou refação (comentários e briefing), preenchendo origem e gravidade.
5. Publicar a Pauta, guardar o estado em `estado\AAAA-MM-DD\09h`, enviar a mensagem de abertura.

**14h, meio do dia.** Reler todos os fluxos, incluir os jobs novos, retirar os concluídos, refazer a triagem dos ajustes de todos os jobs, atualizar e publicar. Mensagem simplificada: pauta da manhã entregue × pendente, entregas por editor, o que entrou depois (job a job, com a causa) e uma linha de atenção.

**19h, fechamento.**
1. Reler tudo e reescrever o relatório do dia (executados, reprogramados, movidos pela Diana, ajustes, bloqueados).
2. Gerar os 3 PDFs, o corpo do e-mail e o assunto; publicar Fechamento e Pauta.
3. Salvar os PDFs no Drive (`RELATÓRIOS\AAAA\MM - Mês\DD`) e guardar o estado em `estado\AAAA-MM-DD\19h`.
4. Enviar o e-mail para a Luana e a mensagem de fechamento.
5. Na sexta, rodar `semanal.py` (relatório semanal).

**Regras de conteúdo que valem em todas as checagens**
- Só jobs de vídeo; arte pura fica fora. Tarefas internas (ids pequenos) nunca contam como job.
- **O que conta como parado** (09/11): cancelado e sem edição do time interno ficam fora; job com só aprovação final, encerramento ou arquivamento pendente é **executado**; parado é job com edição, animação ou ajuste pela frente esperando outra pessoa (aprovação intermediária, arte, texto, criação, sem responsável), sempre com "há quantos dias" e "quem precisa agir".
- Cinco grupos de pauta e capacidade de 6 a 8 jobs por editor por dia; só conta prazo até o dia.
- Toda demanda sem Deadline ou com Deadline vencida volta ao solicitante (account e analista).
- Job urgente tem grupo próprio de WhatsApp: ler o grupo antes de marcar como parado.
- Autoria: o histórico mostra só o login; sem confirmação da Diana, escrever "autor não confirmado".

**Mensagens de WhatsApp.** Uma por checagem, só ao Inbox Claude, nunca reenviada. Formato de lista curta, uma ideia por linha, sem parágrafo corrido, só vídeo e só o time de edição. O bloco *Atenção* lista, um job por linha, o 3º ajuste (3 ou mais pedidos que **chegaram ao Audiovisual**) e o rastreio de entrada tardia (quem pautou em cima da hora).

## 3. Ajustes e refações: como contamos e classificamos

- **Pedido real:** evento "Solicitou alteração da peça" no histórico, mais comentário de ajuste sem o evento. Reagendar data, trocar responsável e concluir etapa não contam.
- **Origem:** erro de edição, briefing sem as informações, alteração do cliente, outros.
- **Gravidade:** baixa (dado errado ou faltando), média (layout, formato, vários itens), alta (refazer a peça ou mudar a direção). Job só com pedidos de gravidade baixa pesa 0,5 na capacidade.
- **Arte × Audiovisual (16/11):** pedido feito na etapa de arte é mostrado, mas **separado e sem alarme**: não conta como ajuste do Audiovisual, não deixa a caixa vermelha e não gera o aviso de 3º ajuste. Só conta o que chegou ao Audiovisual.
- **Triagem completa (05/11):** a cada checagem triar todos os jobs com ajuste ou refação; é proibido herdar a triagem anterior como completa.

## 4. Rotina do editor

- **09:00 a 09:30, abertura.** Para cada job: etapa e Deadline, briefing completo, ajuste pendente lido por inteiro, bloqueio e horas estimadas (soma até 6 h). Saída: plano de ação por job (faço hoje, não faço hoje e por quê, preciso de quem).
- **Devolução precoce.** Job não executável volta ao solicitante na hora, com a pergunta objetiva. Se a pauta está vazia, o editor conferir a pauta do Tráfego antes de concluir que não há serviço.
- **Daily das 09:30.** 15 minutos, 3 por pessoa: carga, ordem, risco ou bloqueio, o que não cabe. Ata de 5 linhas no grupo da Gestão. Troca de editor é decidida na hora, com o motivo em voz alta e registrado.
- **Pausa das 18:00.** O que saiu, o que voltou (com origem), o que não resolveu, horas. Texto informal até 18:20, em até 3 linhas por job.
- **Apontamento.** Play ao começar, pause ao parar, na etapa certa (ajuste e refação nunca em "edição"). Sem sessão aberta à noite. Meta: 6 h produtivas por dia. Tarefas internas não entram na contagem de jobs, mas entram no play.
- **Registro no iClips.** Toda alteração é pautada no job, inclusive a urgente. Toda troca de editor leva comentário com o motivo. Job sem Deadline ou vencido volta ao solicitante.

## 5. Ponto de controle do 3º ajuste

Quando um job chega ao 3º pedido de ajuste, o editor sinaliza a supervisão na hora; a demanda **não fica parada** (se o pedido está completo, é executado enquanto a análise acontece). No mesmo dia útil, a supervisão e o atendimento olham a origem de cada pedido e se a mudança caracteriza nova etapa de arte. A análise termina em encaminhamento com responsável e prazo, registrado no job. Se houver replanejamento, o Tráfego e o Atendimento entram na decisão. A versão 3 do POP (16/11) e o comunicado ao Atendimento aguardam a validação da Luana; o fluxo só começa depois dela. Revisões em 17/11 e 25/11.

## 6. Relatório semanal e fechamento mensal

- **Semanal (sexta).** `python semanal.py` lê os dados das checagens da semana e gera o relatório por origem, gravidade, conta e solicitante, com os links dos jobs e a lista de reincidência (3 ou mais pedidos que chegaram ao Audiovisual). Conferir contra o dash de gestão da criação. Não enviar por e-mail sem a Diana pedir.
- **Mensal (início do mês).** Coleta as sessões de cada editor, corta pela jornada (09:00 a 12:00 e 14:00 a 19:00), calcula horas, tempo até a entrega, ajustes triados e dinheiro perdido, compara com o mês anterior e revisa uma amostra de 10%. Time medido a partir de novembro: Vinicius e Guilherme (a Diana entra nas horas e nos ajustes, fora do R$). Salários só em planilha local. Os fechamentos de maio a outubro incluem o Hudson.

## 7. Quando algo falha

| Situação | O que fazer |
|---|---|
| iClips no login | Entrar uma vez pelo Google; se não entrar, parar, gravar o alerta e avisar a Diana |
| Computador desligado ou app fechado | A tarefa roda na abertura; registrar o horário real; dia inteiro sem nada = dia off |
| Atraso de mais de 60 minutos | Marcar "checagem atrasada" na página, no PDF e no e-mail |
| Ponte do WhatsApp desligada | `iniciar_ponte.ps1` |
| Drive não encontrado | Conferir a unidade da conta corporativa (a letra pode mudar); se não salvar, avisar e guardar em `estado\AAAA-MM-DD\19h\pdfs` |
| Duas checagens em sequência | Uma por vez, nunca em paralelo |

## 8. Como acessamos os materiais

Regra global (18/11/2026): materiais são lidos pelos discos do Google Drive para computador (`G:`, `H:`, `I:` e `J:`), pelo caminho local. A página (navegador ou conector) só é aberta quando o material não está no nosso Drive: link de terceiros, WeTransfer, Drive de cliente ou arquivo ainda não sincronizado. A ferramenta `linktopath` converte um link do Drive no caminho local.

## 9. O que mudou desde 03/11/2026

| Data | Mudança |
|---|---|
| 03/11 | Hudson saiu do time. Retirado de listas, contagens, mensagens e do código da Pauta e do Fechamento |
| 05/11 | Triagem completa de ajustes a cada checagem. Mensagens do WhatsApp em lista curta |
| 06/11 | 3º ajuste no bloco *Atenção*. Rastreio de entrada tardia nas mensagens das 14h e 19h. Login automático pelo Google no iClips |
| 09/11 | Escopo da pauta e definição de "parado" (executado, fora de escopo, em execução) |
| 16/11 | Pedido de ajuste na etapa de arte aparece separado e sem alarme |
| 16/11 | Regra do 3º ajuste v3 e comunicado v2 ao Atendimento, aguardando validação da Luana |
| 18/11 | Regra global do Drive para computador: caminho local primeiro, página só se não estiver no nosso Drive |

## 10. Propostas ainda sem decisão

- Checklist de entrada de jurídico, QR code, contato e selo, a partir do levantamento de inclusões pedidas depois da entrega (jan a nov/2026: cerca de 4% das demandas de OFF de vídeo, em torno de 3% somando arte e vídeo, estimado).
- Porta de entrada do briefing, checklist de saída de 2 minutos e ajuste com prazo próprio.
