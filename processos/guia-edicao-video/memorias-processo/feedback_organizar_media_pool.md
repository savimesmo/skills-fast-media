---
name: feedback-organizar-media-pool
description: "No Resolve, importar/criar sempre na pasta certa do media pool — a usuária organiza e não quer bagunça (nov/2026)"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-12T17:57:59.107Z
---

No projeto SANTO RUN do Resolve a usuária organizou o media pool em `Timelines`, `Visuais` (overlays/gráficos Remotion), `Brutas` (Drone, GoPro, Videos/TAKE..., NARRACAO) e `Musica` (+ subpasta `SFX`).

**Why:** ela avisou "n seja bagunceiro" depois que eu importei overlays/SFX e criei timelines na pasta que estava aberta (inclusive dentro de TAKE 02).

**How to apply:** antes de `ImportMedia` ou `CreateEmptyTimeline`, usar `mp.SetCurrentFolder(pasta_certa)`; gráficos → Visuais, música → Musica, SFX → Musica/SFX, timelines → Timelines. Buscar clipes por nome recursivamente (não só na raiz). Ver [[project-santo-run-vt]].
