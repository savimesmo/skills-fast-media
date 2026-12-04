---
name: project-manaus-3d
description: Protótipo three.js do centro de Manaus 3D (mapa real do OSM) com transição de câmera estilo menu do Midnight Club 3; em manaus-3d/
metadata:
  node_type: memory
  type: project
  modified: 2026-11-17T19:28:12.313Z
---

Protótipo em `D:\Vibecodas\Claude\manaus-3d\` (index.html + manaus-data.js gerado por build_data.py a partir do OSM via Overpass; dados brutos em data/). Servidor: launch.json "Manaus 3D" (porta 8765). Paradas: Teatro Amazonas/Largo de São Sebastião, Catedral, Relógio Municipal, Porto + Alfândega, Mercado Adolpho Lisboa, Palácio Rio Negro (nov/2026).

**Why:** Diana quer usar nos próximos highlights uma cidade 3D caricata de Manaus, com locomoção fiel ao mapa real e blur rápido entre pontos (referência: menu do MC3, vídeo rRvoEd0OUCQ ~1:52). Nada de eng. reversa existe na web.

**How to apply:** câmera percorre as ruas reais (Dijkstra no grafo OSM) com blur radial proporcional à velocidade; `?lite` reduz qualidade; `?stop=N` abre numa parada. Pendente: revisar Porto/Mercado, performance em GPU real, integrar ao site vanguarda-highlights, textos históricos a conferir. Ver [[project-comercial-vanguarda]] não relacionado; site de highlights: vanguarda-highlights.netlify.app.

**Feedback da Diana (nov/2026):** sem tilt/roll de câmera; transição rápida e chegada bem suave; sair do enquadramento sem pulo (direção da câmera suavizada com limite de giro); ruas/calçadas mais ricas; cores e texturas baseadas em fotos reais (Wikimedia Commons: Teatro rosa com base de pedra ferrugem, Relógio branco com painéis vermelhos, Alfândega creme+laranja, Mercado vermelho+ocre, Palácio ocre, Matriz branca com detalhes ocre, Largo preto e branco).
