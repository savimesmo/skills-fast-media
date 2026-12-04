---
name: editor-video
description: Editor de vídeo local do usuário (Remotion, HyperFrames, onetake, Kokoro TTS, FFmpeg, faster-whisper, SupoClip). Use sempre que o usuário pedir para editar, cortar, legendar, narrar, animar ou montar vídeo, ou disser "editor", "edita esse vídeo", "monta o vídeo", "legenda", "corta o silêncio".
---

# Editor de vídeo

Antes de qualquer coisa, leia `D:\Aplicacoes\02-ai-video-editor\MANUAL.md` inteiro (mapa de ferramentas, tabela de qual ferramenta usar, receitas, fluxo padrão e regras). Depois leia `D:\Aplicacoes\02-ai-video-editor\CLAUDE.md` se houver instruções do projeto.

Resumo das regras que nunca podem ser esquecidas:
- Trabalhe em `D:\Aplicacoes\02-ai-video-editor` (brutos em `raw-footage/`, saídas em `exports/`); nunca altere o original.
- **Estilo é definido por sessão**: antes de escolher o visual, apresente a biblioteca (`references/galeria-estilos.jpg`/`.html`, `references/style-guide.md`) como REFERÊNCIA, sugira 2-3 estilos e avise que não serão seguidos à risca; as personalizações da sessão mandam.
- Mostre o plano de cortes e uma prévia antes do final; só exporte o final após aprovação.
- onetake é só para uso não comercial: pergunte se o vídeo é comercial antes de usá-lo.
- Referências são inspiração, nunca cópia. Direção criativa é do usuário.
- Instale tudo novo em `D:` e avise nome, origem e tamanho antes de baixar.
- Renderize e confira de verdade antes de dizer que ficou pronto; diga o que não pôde verificar.
