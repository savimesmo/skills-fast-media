# POP - Fechamento mensal do time de edição

| Campo | Conteúdo |
|---|---|
| Status | Em execução (aplicado a maio a outubro de 2026; time atualizado em 19/11/2026) |
| Responsável | Diana Savi (supervisora de edição) |
| Frequência | Todo início de mês, sobre o mês anterior |
| Área | Audiovisual, Edição |

## 1. Objetivo
Mostrar, por editor e para o time, quanto do tempo e do dinheiro vai para ajustes e refações, qual é a origem de cada retorno, quanto demora a entrega e quanto falta para a meta de horas. É a base do plano de ação de liderança.

## 2. Regras de cálculo
- **Time medido:** Vinicius e Guilherme (horas, ajustes e dinheiro). A Diana entra nas horas e nos ajustes, mas fica **fora da meta de horas e do R$**. O Hudson saiu do time em 03/11/2026: os fechamentos de maio a outubro já publicados incluem ele; a partir de novembro ele não entra.
- **Jornada:** 09:00 a 12:00 e 14:00 a 19:00. Horas fora disso aparecem à parte, como "fora do horário".
- **Meta:** 6 h produtivas por dia trabalhado (definida pela head Luana).
- **Dia off:** dia útil sem nenhuma sessão no iClips para aquele editor é dia off individual e não entra na meta. Fins de semana e feriados (arquivo `feriados.json`) não são dias úteis. Dia off individual é diferente de feriado: a confirmação é sempre da Diana.
- **Custo-hora:** salário bruto mensal ÷ (dias úteis × 8 h), sem encargos. Os salários ficam **somente em planilha local da Diana**, nunca em documento compartilhado.
- **Dinheiro perdido:** horas em etapa de ajuste ou refação × custo-hora. O total do time aparece em destaque, com a quebra por origem (interna e cliente). A capacidade ociosa (horas abaixo da meta × custo-hora) vai em coluna separada.
- **Job x tarefa:** ids de 6 dígitos são jobs; ids pequenos são tarefas internas e ficam fora de todas as contas.

## 3. Passo a passo
1. **Coletar** as sessões de cada editor no iClips, uma chamada por pessoa e por dia (ver o tutorial de coleta).
2. **Calcular horas:** dividir o tempo entre sessões simultâneas, cortar pela jornada e somar por editor e dia. Etapa com "aju" ou "refa" no nome conta como ajuste ou refação.
3. **Triar os ajustes** de cada job conforme o POP de triagem (origem e gravidade).
4. **Tempo até a entrega:** do pedido de ajuste até o próximo clique em "concluir" do editor.
5. **Trocas de editor:** listar jobs que começaram com um editor e terminaram com outro e registrar o motivo (POP de trocas de editor).
6. **Gerar os arquivos** com `build_mes.py` (mês atual) ou `gera_mes.py MM` (meses anteriores). Saídas: página com menu expansível por editor e links dos jobs, resumo curto para a Luana e texto de WhatsApp.
7. **Comparar** com o mês anterior (`comparativo.py`) e com a série dos seis meses (`tendencia.py`).
8. **Revisar** uma amostra de cerca de 10% dos pedidos triados antes de divulgar.

## 4. Cuidados
- Valores por editor e a planilha de salários não vão para pasta compartilhada nem para e-mail em massa.
- Os números dependem do apontamento. Sessão esquecida aberta ou etapa errada distorce o resultado.
- Trocas de editor de meses anteriores a setembro são levantadas automaticamente, sem leitura manual do motivo.
- Não enviar o resultado ao WhatsApp sem pedido da Diana.

## 5. Resultado esperado
Um fechamento por mês, uma comparação com o mês anterior e a série dos seis meses, usados para decidir ações de treinamento, redistribuição e processo.
