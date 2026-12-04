---
name: project-vcast-reels-carrosseis
description: "Pipeline dos 10 cortes verticais, carrosséis e prints para o DA do Vcast (Camila Barroso); logo oficial .ai, legendas vermelhas (nov/2026)"
metadata:
  node_type: memory
  type: project
  modified: 2026-11-02T16:11:51.063Z
---

Projeto Remotion em `D:\Vibecodas\Claude\vcast-abertura` (saídas em `D:\Diana\Desktop\Vcast\PROGRAMA`).

- Logo oficial vem de `D:\Diana\Downloads\VCAST LOGO VARIAÇÕES MOD 02.ai` (tools/logo_novo.py gera o kit SVG/PNG em `Inserts e Assets\logo`). Vermelho oficial `#E20E1A`; "cast" cinza `#606060`. Na vinheta, só a última logo (colorida) tem "cast".
- Logo (02/11): duas fontes, .ai e .pdf de `D:\Diana\Downloads\VCAST LOGO VARIAÇÕES MOD 02`. `tools/logo_kit.py` gera `Inserts e Assets\logo\fonte_ai\` e `fonte_pdf\`, cada uma com 01_reversa_sem-fones, 02_colorida_sem-fones, 03_reversa_com-fones, 04_colorida_com-fones (svg/ + png/); `_canto/` overlays (do PDF), `_versao_anterior/`. O .ai renderiza o 'cast' em fonte fina (fonte não embutida); o PDF traz o 'cast' pesado = o oficial usado em vinheta/reels/carrosséis.
- Legendas de abertura agora com palavra-chave vermelha (theme.colors.destaque), 15 .mov ProRes 4444 verificados.
- 10 cortes verticais: `reels/build.py` (ancoras de frase sobre palavras.json → `reels_src/rNN.mp4` + `reels/data/rNN.json`), `src/Reel.tsx` (estilos foco/barras/palavra/card), `tools/render-reels.mjs` → `Renders\Reels`. Estrutura do manual: gancho 2,8–4 s com filtro (P&B/VHS) + título grande + riser, transição, contexto, legenda só depois do título, símbolo no canto.
- Carrosséis (r01, r04, r07) e prints do DA (`Inserts e Assets\prints_DA`, 8 por corte, limpo 1920x1080 + legenda 1080x1920) via `reels/prints_carrosseis.py`.
- OpusClip não usado: exige conta/upload de material do cliente; Consolidado diz que IA só sugere. Instagram de referência exige login (não logar).
- Mapa de câmeras: cam_lab.npy (2 fps); rostos: cam4/7 = Camila; cams 0,2,3,6 = dois homens (esquerda Fabrício, direita Breno); cam1/5 = abertas (viram letterbox).

**Why:** pedido da Diana de cortes de reels/stories variados para aprovação do cliente e material para o DA.
**How to apply:** reutilizar build.py (novas frases = nova entrada em CORTES) e render-reels.mjs; render pode falhar com ERR_NETWORK_CHANGED, o script já tenta 4x. Ver [[project-vcast]] e [[project-vcast-referencia-mestra]].
- Modelos "historia" (11 e 12, 02/11): ref Instagram DfIH5YCFGVR = cabeça falando com legenda palavra a palavra em serifa + cenas animadas em tela cheia (src/historia/Cenas.tsx, reels/historias.py gera r11/r12 a partir de r01/r02).
