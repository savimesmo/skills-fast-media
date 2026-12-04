---
name: painel-sessoes
description: Atualiza e abre o Painel de Sessões (resumo de todas as conversas do Claude Code, o que está pendente/resolvido). Use quando a usuária pedir "painel", "o que está pendente", "resumo das sessões" ou disser que está perdida.
---
# Painel de Sessões

Página: D:\Vibecodas\Claude\painel-sessoes\index.html (gerada por build.py a partir dos transcripts em ~/.claude/projects/D--Vibecodas-Claude).

## Regra de alimentação
1. **Automática**: hook Stop em ~/.claude/settings.json roda build.py ao fim de cada resposta; a página sempre reflete as sessões.
2. **Ao encerrar qualquer tarefa**, chamar `wrap_up` com recap honesto: o que foi feito, **o que falta** e **o que não foi verificado**. O painel lê esses recaps (campos recap/ask/blocked) — recap com "falta/ainda não/nada foi" ou com pergunta vira *Pendente*; blocked vira *Aguardando você*.
3. **Sob demanda** (para trazer arquivadas/fixadas/links): chamar `mcp__ccd_session_mgmt__list_sessions` (include_archived, limit 200), salvar o JSON em painel-sessoes\meta.json e rodar `python build.py`.
4. **Correções manuais**: editar painel-sessoes\estado.json, ex.: `{"Título da sessão": {"status":"resolvido","nota":"enviado em 18/11"}}` (status: aguardando|pendente|resolvido|sem-resumo).

Dados são locais e sensíveis (1:1 do time): não publicar/enviar a página.
