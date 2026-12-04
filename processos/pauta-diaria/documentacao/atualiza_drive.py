import re
B = r"J:\Drives compartilhados\[VG] ADM Criação\Audiovisual"
p = B + r"\Processos\Fasts\Regras de gravação e agenda\processo-regras-gravacao-agenda.md"
s = open(p, encoding="utf-8").read()
add = ("- Perguntas da Fabi (31/10) sem resposta formal: limitar o horário de finalização das agendas diárias e o horário limite para iniciar a última agenda; atender pedidos fora do horário com alguém de plantão e tabela de preços para extra horário.\n"
       "- Falha de entrega do comunicado de 30/10: o e-mail não chegou ao endereço pessoal do Rhony por caixa cheia (erro 452 em 02/11). Reenviar por outro canal.\n")
if "Perguntas da Fabi" not in s:
    open(p, "w", encoding="utf-8").write(s.rstrip("\n") + "\n" + add)

rp = B + r"\README.md"
r = open(rp, encoding="utf-8").read()
r = "\n".join(l for l in r.splitlines() if not re.match(r"\| `(POP - |Runbook - |Tutorial - |00 - )", l)) + "\n"
new_ed = """| `Abertura e fechamento do editor` | Processo diário do editor: abertura 09:00, daily 09:30 e pausa 18:00 | em execução | 2 |
| `Pauta do dia (rotinas 09h-14h-19h)` | Rotina diária: Pauta do dia, Fechamento e e-mail | em execução | 4 |
| `Fechamento mensal do time de edição` | Horas, retrabalho e custo por mês (sem salários) | em execução (maio a outubro) | 1 |
| `Relatório semanal de ajustes` | Relatório semanal por setor e avaliação da operação | em execução | 1 |
| `Diagnóstico de cliente em risco ou distrato` | Método dos casos Inforcell e BA | em execução | 1 |
| `Runbook das rotinas agendadas` | O que fazer quando a rotina falha | em execução | 1 |
| `Coleta de dados no iClips` | Consultas e armadilhas da coleta | em execução | 1 |"""
new_ge = """| `Pauta do dia - Tráfego` | Pauta do dia do Tráfego | em uso, execução manual | 2 |
| `WhatsApp, ponte e confidencialidade` | Regras de leitura, envio e confidencialidade | em execução | 1 |
| `Contatos e listas de e-mail no Google` | Marcadores ANALISTAS, Accounts/Atendimento e Fasts | em execução | 1 |"""


def ins(title, rows):
    global r
    i = r.index(title)
    j = r.index("\n\n", r.index("| --- |", i))
    r = r[:j] + "\n" + rows + r[j:]


ins("### Processos / Edição", new_ed)
ins("### Processos / Gerais", new_ge)
open(rp, "w", encoding="utf-8").write(r)
print("ok")
