# POP - Triagem de ajustes e refações

| Campo | Conteúdo |
|---|---|
| Status | Em execução (pauta do dia, relatório semanal, fechamento mensal e diagnósticos) |
| Responsável | Diana Savi |
| Frequência | Diária (jobs da pauta) e sob demanda (semana, mês, cliente) |

## 1. Objetivo
Separar o que a operação controla do que não controla e saber de quem é a falha, em vez de tratar todo ajuste com o mesmo peso.

## 2. O que conta como pedido de ajuste
- Evento **"Solicitou alteração da peça"** no histórico do job, mais comentários de ajuste sem esse evento.
- **Não contam:** reagendar data, trocar responsável, concluir etapa.
- Etapa de "Ajuste" ou "Refação" **depois** da primeira etapa de vídeo do job. Claquete e arquivamento não contam como edição.

## 3. Passo a passo
1. Abrir o histórico do job e listar os pedidos (data, hora, quem pediu).
2. Ler a aba **Comentários** e o **Briefing** do job.
3. Cruzar o pedido com o briefing:
   - O briefing já indicava o que foi pedido: **erro de edição**.
   - O briefing não indicava: **briefing sem as informações solicitadas**.
   - Veio do cliente (decisão ou mudança): **alteração do cliente**.
   - Outros: material errado, conteúdo, informação do VT.
4. Classificar a gravidade.
5. Registrar uma linha por pedido: job, link, nome da peça, data, quem pediu, o que pediu, origem, gravidade, tempo até a entrega e horas gastas.
6. Conferir com o dash de gestão (semana ou mês) para ver se algum job ficou de fora.

## 4. Régua de gravidade
| Gravidade | Quando usar | Exemplos |
|---|---|---|
| Baixa | Corrige em minutos, dado errado ou faltando | Valor, "R$", QR code, nome do produto, selo de mês, texto de cartela, legenda, volume |
| Média | Muda layout, formato ou vários elementos, mas a peça se mantém | Fundo, grid, posição do selo, trocar produto, logo, áudio |
| Alta | Refazer a peça ou mudar a direção | Arte fora da identidade visual, trocar KV, mudar conceito depois de aprovado, refação por briefing errado |

Na dúvida entre duas gravidades, usar a mais alta e escrever a razão.

## 5. Regras de apoio
- Job com **todos** os pedidos de gravidade baixa conta 0,5 job na carga do editor; os demais contam 1.
- Job com **3 ou mais** pedidos entra na lista de reincidência. A partir do 3º retorno, o job não segue para nova execução: vai para a Diana, que faz o alinhamento (feedback com as peças, reunião com o atendimento ou ligação com o cliente).
- Divisão de vídeos entre dois editores decidida pela Diana (por exemplo, vários formatos) não é erro de execução. Registrar a decisão no job.
- Autoria: o histórico mostra o login. Se o login é compartilhado, escrever "autor não confirmado" até a Diana indicar quem fez.
- Validar com a Diana uma amostra de cerca de 10% e registrar mudanças da régua neste POP.

## 6. Cuidados
- Linguagem de trabalho: tarefas, etapas e prazos. Sem comentários pessoais sobre editores.
- Em todo relatório, incluir o link de cada job e o nome da peça, para não confundir.
