# Tutorial - Coleta de dados no iClips (somente leitura)

Usado pela pauta do dia, pelo relatório semanal e pelo fechamento mensal. A coleta roda no navegador integrado, já logado. **Se o iClips pedir login, parar e avisar a Diana. Nunca digitar senha.**

## 1. Consultas usadas
| Para quê | Consulta | Observações |
|---|---|---|
| Sessões por pessoa e dia | `AtividadeRealizadaFuncionario/BuscaAvancada` | Uma chamada por colaborador e por dia. O mês inteiro trunca o resultado. |
| Histórico do job | `Auditoria/Listar` | Evento "clicou no botão concluir da peça digital" = entrega do editor. "Marcar como concluída" = aprovação. |
| Pedido real de ajuste | `Auditoria/RetornaAlteracao` | Evento "Solicitou alteração da peça". |
| Comentários | `Auditoria/ListarComentarios` | Devolve HTML. Pedidos de ajuste vêm de quem não é editor. |
| Fluxo e etapa atual | `CarregaWorflowJobPeca` | Etapa atual = primeira etapa não concluída. Aprovação conta como etapa. |
| Deadline e solicitante | `DashTrafego/ModalDetalhe` | Campo da data programada do card. |

## 2. Armadilhas conhecidas
- Reagendar data, trocar responsável e concluir etapa **não** são pedido de ajuste.
- Tarefas internas (ids pequenos) não são jobs.
- O histórico mostra só o login. Em login compartilhado, escrever "autor não confirmado".
- Jobs urgentes têm grupo próprio no WhatsApp e o iClips pode estar atrasado. Ler o grupo antes de classificar como parado (ver POP de job urgente).
- Resultados muito grandes no navegador devem ser exportados para arquivo.
- Job na etapa final ainda não fechado no iClips é considerado completo.

## 3. Entrega do editor x entrega aprovada
- **Entrega do editor:** clique em concluir pelo editor, lido no histórico, com horário. Sessão aberta sem concluir é "em andamento".
- **Entrega aprovada:** aprovação interna ou do cliente dá "Marcar como concluída".
- Ajuste concluído e reentrega do mesmo job contam como entregas novas.

## 4. Candidatas a API
A Diana pediu o levantamento dos requisitos para transformar essas consultas em API do iClips. Não foi localizado documento pronto: registrar neste tutorial a lista final de consultas quando for enviada ao fornecedor.
