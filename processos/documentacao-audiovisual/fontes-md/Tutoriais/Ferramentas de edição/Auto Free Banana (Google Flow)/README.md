# Auto Free Banana: gerar imagens no Google Flow pelo Claude Code

Skill do Claude Code que gera imagens no Google Flow (labs.google/fx) usando o navegador do próprio usuário, sem pagar API. Serve para criar imagens de apoio e referências quando o cliente não tem material.

O passo a passo completo de instalação está em `setup-auto-free-banana.md` (nesta pasta). Resumo:

## Pré-requisitos
- Windows 10 ou 11, Node.js 18 ou mais novo (`npx`), Opera GX ou Google Chrome, Claude Code CLI e uma conta Google com acesso ao Google Flow.

## Instalação (resumo)
1. Instalar o Claude Code (`npm install -g @anthropic-ai/claude-code`).
2. Copiar a pasta da skill `auto-free-banana` para `~/.claude/skills/` (do computador de origem).
3. Criar o arquivo de consentimento da skill e abrir o navegador com a porta de debug ativa (seções 5 e 6 do guia; há atalho permanente recomendado).
4. Fazer login no Google Flow uma vez (`--login`).

## Uso (resumo)
- Geração simples: informar o `--prompt`, a proporção (`--aspect 9:16`) e a quantidade (`--count`).
- Batch: vários `--prompt` no mesmo projeto.
- Adicionar a um projeto existente: `--project-id <uuid>`.
- O script mostra os navegadores abertos para escolher; para automação, definir a porta pela variável `FLOW_WEB_DEBUG_PORT`.

## Problemas conhecidos
Cookies expirados: refazer o login (`--login`). A tabela de troubleshooting e a referência de modelos estão no final do guia. O login é pessoal: não compartilhar a pasta de cookies.
