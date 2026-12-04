# Pauta do dia: código e modelos (cópia)

Cópia dos arquivos reutilizáveis da rotina **Pauta do dia - Edição** (09h, 14h, 19h). A referência de regras está em `Processos\Edição\Pauta do dia (rotinas 09h-14h-19h)\ROTINA.md`.

**Fonte da verdade:** a pasta `pauta-diaria` do computador da Diana, versionada no repositório privado de operações do Audiovisual (GitHub). Estes arquivos são uma cópia de 03/11/2026 e podem ficar atrás do repositório. Ao mudar regra ou script, atualizar o repositório e depois esta cópia.

| Arquivo | Para que serve |
|---|---|
| `template.html` | Modelo da Pauta do dia - Edição |
| `fechamento.html` | Modelo do Fechamento do dia |
| `build_all.py` | Gera páginas, PDFs, corpo do e-mail e assunto a partir dos dados do dia |
| `semanal.py` | Relatório semanal de ajustes e refações (origem, gravidade, solicitante, reincidência). Uso: `python semanal.py [AAAA-MM-DD]` |
| `snippets_iclips.js` | Trechos de leitura do Iclips para o navegador integrado (somente leitura) |
| `feriados.json` | Feriados de Manaus (dias off), mantido pela Diana |
| `exemplos (dados fictícios)\` | Modelos de `dia`, `data`, `report_data` e `drive` com dados inventados |

## Não incluídos de propósito
- `dia.py`, `data.py`, `report_data.py`, `estado\` e `saida\`: dados reais de jobs, clientes e pessoas.
- Textos das 3 tarefas agendadas (`tarefas-agendadas\`): ficam só no repositório; contêm a regra de nunca digitar senha e a configuração do e-mail diário.
- Qualquer senha, token, `drive.json` real, banco ou sessão do WhatsApp.
- Fontes licenciadas (Monument Extended).

## Para rodar em outro computador
Ver a seção "Primeiro uso em um computador novo" do `README.md` em `Processos\Edição\Pauta do dia (rotinas 09h-14h-19h)`.
