---
name: project-vcast-referencia-mestra
description: "Vídeo-referência mestra do Vcast (The Calum Johnson Show, hgCkiaz5yfA) — onde estão as análises de abertura, letterings, transições e câmera, e como reanalisar"
metadata:
  node_type: memory
  type: project
  modified: 2026-10-21T20:41:55.968Z
---

A usuária definiu o vídeo https://www.youtube.com/watch?v=hgCkiaz5yfA (The Calum Johnson Show, ep. com Alicia Lyttle, 1h42) como **referência mestra** do Vcast. Quer a abertura reproduzida "a risca" e todos os momentos de motion; prioridade: **letterings, transições e movimentos de câmera**.

Análises salvas em `D:\Vibecodas\Claude\vcast-referencia\`: `01_abertura_calum_johnson.md` (abertura de ~80 s: legenda cinética amarelo/branco, ícones, flashes, P&B, apelo do host + lower third de inscrição) e `02_motions_episodio.md` (card de definição preto com faixa amarela, tela compartilhada com PiP de borda amarela, lower third de patrocínio, QR, fades). Material bruto em `D:\Temp\watch-video\hgCkiaz5yfA\` (video.mp4, frames, sheets, scan.json, cam_*.json).

Limitação: só frames + transcrição; **áudio (música/SFX) não analisado**.

Ferramenta: skill `~/.claude/skills/watch-video` (watch.py transcreve + frames, sheet.py gera contact sheets com timestamp, motion_scan.py e camera_motion.py detectam eventos). Para baixar do YouTube usar `python -m yt_dlp` no Python 3.14 (o yt-dlp do Python 3.9 está bloqueado pelo YouTube).

**Why:** o Fernando enviou esse vídeo como base de estilo; a edição do Vcast vai replicá-lo (ver [[project-vcast]]).
**How to apply:** ao criar templates de abertura/cards do Vcast, partir desses dois arquivos; não inventar detalhes que não estão neles.
