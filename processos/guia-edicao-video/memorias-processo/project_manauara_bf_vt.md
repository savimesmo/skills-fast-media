---
name: project-manauara-bf-vt
description: "VT Black Friday Manauara Sports 30s (iClips 289616) — onde está o projeto Remotion, o PSD das cartelas no Drive e como regerar (nov/2026)"
metadata:
  node_type: memory
  type: project
  modified: 2026-11-18T20:01:54.019Z
---

VT cartelado 30s 16:9 do job iClips 289616 (nº 30398, Manauara Sports, 18/11/2026), edição do OFF já produzido (`SPOT MANAUARA SPORTS - BLACK FRIDAY 17-011-26.mp3.mpeg`).

**Onde está tudo:** `D:\Vibecodas\Claude\manauara-bf\video` (Remotion 4.0.501, `src/Main.tsx` + `src/ui.tsx`). Entrega: `manauara-bf\entrega\VT_BLACK_FRIDAY_MANAUARA_30s.mp4` (1920x1080, 30fps, H.264, áudio original do off, sem SFX por decisão dela).

**Fonte do visual:** o PSD das cartelas aprovadas está na aba Layouts do job, em `H:\Drives compartilhados\CRIAÇÃO\!2026\MANAUARA SPORTS\#OFF\VTs\11 NOVEMBRO\30398-...\` (pasta do job, 1,1 GB + PNGs das 6 cartelas). Exportei só as camadas sem texto para `video/public/L/` (+ `layers.json` com as posições); os textos são recriados vivos e animados (a usuária exigiu texto animado, não camada achatada). Fontes do PSD são Flama Condensed/Axiforma (não instaladas); usei Barlow Condensed ExtraBold e Montserrat.

**Sincronia:** tempos do off por palavra (whisper) → cortes em 4,2 / 8,6 / 13,4 / 19,1 / 26,0 s; preços entram em 7,8 / 12,0 / 16,8 s; estouro "pela metade do preço" em 23,7 s.

**Armadilhas:** `fonts.ts` precisa de `allSettled` + `finally(continueRender)` senão o render dá timeout de delayRender; render leva ~3 min com `--concurrency=4`; Remotion roda em CPU (GPU RTX 3050 fica ociosa). O Drive for Desktop (H:/J:) está montado, ler de lá em vez de baixar do Drive web.

**Why:** pedido da Diana pelo iClips; ela quer animação dinâmica de promoção para TV.
**How to apply:** se pedirem ajuste (preço, texto, endereço, cartela), editar `CFG`/`Closing` em `Main.tsx` e re-renderizar. Ver [[feedback-avisar-render-e-progresso]].
