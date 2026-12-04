# Classificação de ajustes e refações (origem, gravidade, reincidência) e relatório semanal

Vale para: Diana e a rotina automática da Pauta do dia (execução), editores (registro), Luana, atendimento e analistas (destinatários do relatório).

**Status: em execução desde 20/10.** A gravidade foi aplicada no fechamento de 20/10. O script do relatório semanal (`semanal.py`) está pronto, mas **nenhum relatório semanal gerado foi encontrado** nas pastas consultadas: a primeira emissão ainda precisa acontecer.

**Base:** regra da Diana de 20/10/2026, escrita na seção "Ajustes e refações" de `Pauta do dia (rotinas 09h-14h-19h)\ROTINA.md` (referência completa). Este documento é o resumo operacional. O "dashboard operacional de ajustes" citado nas conversas da supervisão é esta leitura: comentários do Iclips cruzados com o briefing para classificar a origem de cada ajuste.

## Objetivo
Separar o que a operação controla do que não controla, e parar de tratar todo ajuste e toda refação com o mesmo peso.

## Passo a passo
1. **Contar o pedido real.** Pedido de ajuste = evento "Solicitou alteração da peça" no histórico do job, mais comentário de ajuste sem o evento. Reagendamento de data, troca de responsável e conclusão de etapa **não** contam (em 20/10 inflavam a contagem de 5 a 10 vezes).
2. **Ler comentários e briefing do job** e classificar cada pedido:

| Origem | Quando usar |
|---|---|
| Erro de edição (`edi`) | O briefing já indicava e a peça não seguiu |
| Briefing sem as informações (`brf`) | Falta de informação do analista ou da account |
| Alteração do cliente (`cli`) | O cliente mudou de decisão |
| Outros (`art`) | Material errado, conteúdo, informação do VT |

3. **Dar a gravidade** a cada pedido:

| Gravidade | Critério |
|---|---|
| Baixa | Corrige em minutos; dado errado ou faltando (valor, "R$", QR code, nome do produto, selo, texto de cartela, legenda, volume) |
| Média | Muda layout, formato ou vários elementos, mas a peça se mantém (fundo, grid, posição do selo, trocar produto, logo, áudio) |
| Alta | Refazer a peça ou mudar a direção (arte fora da identidade, trocar KV, conceito mudado depois de aprovado, refação por briefing errado) |

Na dúvida entre duas, usar a mais alta e escrever a razão. Régua e amostra devem ser validadas pela Diana.
4. **Peso na capacidade do dia:** job em ajuste ou refação em que todos os pedidos são de gravidade baixa conta 0,5 job na carga do editor. Os demais contam 1.
5. **Reincidência:** job com 3 ou mais pedidos de ajuste fica em vermelho e entra na lista de reincidência (e aciona a `Regra do 3º ajuste`).
6. **Relatório semanal (sexta, com a checagem das 19:00):** rodar `python semanal.py`. Lê o fechamento de cada dia útil da semana e gera `relatorio-semanal.md` e `.html` com pedidos por origem e por gravidade, por conta e por solicitante (account e analista), links dos jobs e a lista de reincidência. Salvar no Drive com os outros arquivos do dia. Não enviar por e-mail sem a Diana pedir.
7. **Tratativa:** o relatório é a base da conversa com account, analista e liderança. Registrar no resumo da checagem o que foi enviado e a data, para acompanhar o retorno.

## Regras
- Só vale ajuste depois da primeira etapa de vídeo do job. Claquete e arquivamento não contam como etapa de edição.
- Autoria: o histórico do Iclips mostra só o login. Sem confirmação da Diana, escrever "autor não confirmado".
- A classificação é leitura de texto e deve ser conferida; ela alimenta o fechamento do mês.

## Como saber que funciona
- Todo job com ajuste tem origem e gravidade preenchidas.
- O relatório de sexta sai toda semana (hoje: pendente).
- Diminui a parcela de ajustes de origem "briefing sem as informações" e "alteração do cliente".
