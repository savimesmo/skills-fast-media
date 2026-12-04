# POP - Relatório semanal de ajustes por setor e solicitante

| Campo | Conteúdo |
|---|---|
| Status | Em execução (semanas de 12 a 23/10 e seguintes) |
| Responsável | Diana Savi |
| Frequência | Sexta-feira, junto da checagem das 19:00 (semana de segunda a sexta) |

## 1. Objetivo
Dar à gestão a visão da semana: onde o retrabalho se concentra, por qual causa e de quem é a falha, para a conversa com accounts, analistas e liderança.

## 2. Entradas
- Dados das checagens da semana (`estado/<dia>/19h/report_data.py`).
- Dash de gestão da criação (Audiovisual): horas, retrabalho e prazo, com a comparação contra a semana anterior.
- Triagem de ajustes feita conforme o POP de triagem.

## 3. Passo a passo
1. Rodar `python semanal.py`. Ele gera `saida/relatorio-semanal.md` e `.html` com pedidos por origem e por gravidade, por conta e por solicitante (account e analista), com links dos jobs, e a lista de reincidência (3 ou mais pedidos que chegaram ao Audiovisual; pedido feito na etapa de arte aparece separado e não conta).
2. Conferir contra o dash: todo job com ajuste que aparece no dash precisa estar na triagem (em 23/10 dois jobs da Constrói ficaram de fora).
3. Para cada ajuste mostrar **data e hora bem claras**, o **motivo do ajuste**, o link do job e o **nome da peça**.
4. Separar por setor. Considerar todos os setores, não só vídeo, quando o relatório for para a avaliação da operação.
5. Dar preferência ao que foi executado pelo time de edição (Vinicius, Guilherme e Diana), e depois ao que foi executado pelos demais times (jobs presos em outras etapas).
6. Preencher o resumo do dash (Audiovisual: horas, retrabalho, prazo, maior concentração de retrabalho) e a avaliação semanal que a Luana encaminha à diretoria. Na avaliação, a seção 3 vem antes da seção 2.
7. Guardar em `estado/AAAA-MM-DD/19h/` e salvar no Drive junto dos arquivos do dia.
8. Texto para WhatsApp: links no formato simples (sem formatação que quebre ao copiar).

## 4. Cuidados
- Não enviar por e-mail sem pedido da Diana.
- Antes de enviar, validar casos sensíveis (por exemplo, clientes em risco de distrato).
- Itens que vierem apenas do WhatsApp levam o flag NÃO DEVIDAMENTE FORMALIZADO.

## 5. Pontos a confirmar
- O modelo exato da avaliação semanal da Luana (títulos das seções) deve ser anexado a este POP.
