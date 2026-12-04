# Skills e processos (Claude + Codex)

Repositório privado com as skills do Claude Code, as skills/regras do Codex e os processos (POPs) da Vanguarda.

## Estrutura
- `claude/CLAUDE.md` – regras globais do Claude Code
- `claude/skills/` – skills do Claude (origem: `_claude-home/skills`)
  - `onetake/` só tem SKILL.md, README e scripts; `cases/`, `assets/` e `.git` ficaram de fora (repo de terceiros, 240 MB)
- `codex/skills/` e `codex/rules/` – skills e regras do Codex (origem: `~/.codex`)
- `processos/` – POPs e documentos de processo (pauta diária, comercial, audiovisual, Fest Mídia, Fast Mídia, guia de edição, pacote Luana)

## Skills ativas no repo
- `.claude/skills` é um link simbólico para `claude/skills/`: qualquer sessão do Claude Code aberta neste repo (inclusive na nuvem) carrega essas skills automaticamente.
- Para adicionar/editar skills, mexa em `claude/skills/` (o link acompanha).

## Restaurar
- Claude: copiar `claude/skills/*` para `_claude-home/skills/`
- Codex: copiar `codex/skills/*` e `codex/rules/*` para `~/.codex/`

Repositório privado: não tornar público (há processos internos de clientes e equipe).
