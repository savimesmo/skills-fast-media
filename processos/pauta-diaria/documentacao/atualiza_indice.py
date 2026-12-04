import docx

F = r"J:\Drives compartilhados\[VG] ADM Criação\Audiovisual\00 - Índice geral.docx"
d = docx.Document(F)


def setc(cell, text):
    p = cell.paragraphs[0]
    if p.runs:
        p.runs[0].text = text
        for r in p.runs[1:]:
            r.text = ""
    else:
        p.add_run(text)


DROP = ("POP - Job urgente", "POP - Triagem de ajustes", "POP - Troca de editor", "POP - Fast Mídia", "00 - Índice de processos")
REWRITE = {
    "POP - Abertura e fechamento": ("Abertura e fechamento do editor", "Processo diário do editor: abertura 09:00, daily 09:30 e pausa 18:00", "em execução", "1"),
    "POP - Diagnóstico de cliente": ("Diagnóstico de cliente em risco ou distrato", "Método dos diagnósticos de cliente (casos Inforcell e BA)", "em execução", "1"),
    "POP - Fechamento mensal": ("Fechamento mensal do time de edição", "Horas, retrabalho e custo por mês (sem salários)", "em execução (maio a outubro de 2026)", "1"),
    "POP - Relatório semanal": ("Relatório semanal de ajustes", "Relatório semanal por setor e avaliação da operação", "em execução", "1"),
    "POP - Rotina diária": ("Pauta do dia (rotinas 09h-14h-19h)", "Rotina diária: Pauta do dia, Fechamento e e-mail (com prompts e guia técnico)", "em execução", "3"),
    "Runbook - Rotinas": ("Runbook das rotinas agendadas", "O que fazer quando a rotina falha", "em execução", "1"),
    "Tutorial - Coleta": ("Coleta de dados no iClips", "Consultas, armadilhas e critérios de entrega", "em execução", "1"),
    "POP - Contatos e listas": ("Contatos e listas de e-mail no Google", "Marcadores ANALISTAS, Accounts/Atendimento e Fasts", "em execução", "1"),
    "POP - Pauta do dia do Tráfego": ("Pauta do dia - Tráfego", "Pauta do dia do Tráfego (execução manual sob pedido)", "em uso", "1"),
    "POP - WhatsApp, ponte": ("WhatsApp, ponte e confidencialidade", "Regras de leitura, envio e confidencialidade do WhatsApp", "em execução", "1"),
}
dropped = rewritten = 0
for t in d.tables:
    for row in list(t.rows):
        key = row.cells[0].text.strip()
        if key.startswith(DROP):
            t._tbl.remove(row._tr); dropped += 1; continue
        for pre, vals in REWRITE.items():
            if key.startswith(pre):
                cells = row.cells
                if len(cells) == 4:
                    for c, v in zip(cells, vals):
                        setc(c, v)
                    rewritten += 1
                break
d.save(F)
print("removidas", dropped, "reescritas", rewritten)
