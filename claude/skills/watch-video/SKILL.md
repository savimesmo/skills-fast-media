---
name: watch-video
description: Assistir um vídeo (link do YouTube/Instagram/TikTok ou arquivo local) extraindo transcrição com timestamps e frames, para depois analisar o conteúdo. Use quando a usuária pedir para "assistir", "ver", "analisar" ou "estudar" um vídeo, referência de edição, abertura, corte ou episódio.
---

# watch-video

Claude não vê vídeo direto: este skill extrai **transcrição com timestamps** + **frames** e eu analiso os dois juntos.

## Uso

```bash
python ~/.claude/skills/watch-video/scripts/watch.py "<url ou arquivo>" [--start 0] [--end 90] [--frames 24] [--model small] [--lang pt]
```

- `--start/--end` (segundos): recorta um trecho. Para estudar abertura de podcast use `--start 0 --end 90 --frames 30`.
- `--frames N`: quantidade de frames espaçados no trecho (padrão 24). Com `--scene` usa troca de cena em vez de intervalo fixo.
- Saída em `D:\Temp\watch-video\<id>\`: `transcript.txt`, `frames\*.jpg` (nome = segundo), `info.json`.

## Fluxo

1. Rodar o script (a URL baixa em ≤720p; o download só acontece quando a usuária pediu o link).
2. Ler `transcript.txt` e depois os frames com Read (cada um já tem o segundo no nome). Ler em lotes de ~8–10.
3. Descrever: estrutura, ritmo de corte, texto na tela, lowers, transições, música/efeitos (só inferidos por frames e fala), e o que serve ao Vcast/edição em curso.
4. Dizer sempre que **não ouço música nem vejo movimento contínuo**: a análise vem de frames + transcrição.

## Requisitos (já instalados em D:)
yt-dlp, ffmpeg (C:\ffmpeg), faster-whisper. Python do usuário é 3.9: o script usa `Optional`, nada de `X | None`.
