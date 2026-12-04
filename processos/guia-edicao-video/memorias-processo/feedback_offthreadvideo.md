---
name: feedback-offthreadvideo
description: Usar OffthreadVideo em vez de Video no Remotion para evitar delayRender timeout em render headless
metadata: 
  node_type: memory
  type: feedback
  modified: 2026-08-10T19:31:14.800Z
---

Usar sempre `<OffthreadVideo>` em vez de `<Video>` nos componentes Remotion deste projeto.

**Why:** `<Video>` usa HTML Video element + `delayRender` para sincronização, o que falha com timeout em render headless (npx remotion render) quando React 19 entra no path `recursivelyTraverseReconnectPassiveEffects` (ex: ao usar `<Sequence>` com video que monta mid-render). `<OffthreadVideo>` extrai frames via FFmpeg, sem depender do browser Video API — funciona perfeitamente em modo headless.

**How to apply:** Toda vez que um componente Remotion precisar exibir video, importar `OffthreadVideo` de `remotion` e usar `<OffthreadVideo src={...} style={...} />`. Nunca usar `<Video>` para renders que serão feitos via CLI.
