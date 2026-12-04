---
name: project-santo-run-vt
description: "VT Santo Run (Resolve) — timelines 60s/30s/15s/reels, pacote gráfico Remotion, trilha Envato e como regerar tudo (nov/2026)"
metadata:
  node_type: memory
  type: project
  modified: 2026-11-12T17:17:46.091Z
---

VT "SANTO RUN" (Santoremédio Run 2026, 29/nov, Arena da Amazônia) editado todo no DaVinci Resolve via MCP. Projeto "SANTO RUN".

**Timelines**: `VT 60s` (3600 frames 59.94 = TC 1:00:00 exato, cartela final de 101 fr), `VT 30s`, `VT 15s`, `REELS 9x16` (1080x1920, base do corte 30s). `Montagem v2` é a base sem cortes (63,8s); v1/completa são lixo. Cortes derivados de `VT 60s` copiando itens + `CopyGrades`.

**Pacote gráfico**: `D:\Vibecodas\Claude\santo-run-graficos` (Remotion 4.0.507, comps H/V × 60/30/15 × Cartelas/Legendas + Final). Fonte StretchPro.otf (instalada) — **Á e Ú quebrados na fonte** (função `fx` desenha o acento) e ligaduras SS/LL desligadas. Paleta KV: navy #071e44, teal #44b9b8. Dados de legenda vêm de `make_data.py items_NN.json src/data_NN.json` (palavras do whisper em `words_all.json`, âncoras por seção em `src/events.ts`). Render ProRes 4444 a 60fps; no Resolve setar clip FPS 59.94 (`SetClipProperty("FPS","59.94")`) para ficar frame-exato.

**Trilha**: Envato Elements "Energetic Upbeat Sport Fashion" (KickTracks, 114 BPM), WAV em `D:\Diana\Downloads\SANTO RUN\MUSICA`, versão "no aggressive synth". `mix_music.py` gera cama com EQ (corta 220/900/2600/4500 Hz) e ducking pela envoltória do diálogo (≈ -10 dB sob fala). Drops da música em 23,78s e 43,08s; 30s e 15s foram alinhados ao drop com o início da trilha em 19,79s e 33,9s.

**Armadilhas do Resolve**: render preso em "Audio Only" → `LoadRenderPreset("YouTube - 720p")` antes de renderizar vídeo; `run_script` estoura em 10s (fazer em lotes); sem API de split/trim — recortes são refeitos com AppendToTimeline.

**Why:** a usuária pediu VT 1 min exato + 30s + 15s + reels, com gráficos nos dois formatos.
**How to apply:** se ela pedir ajuste de corte/trilha/gráfico, partir daqui; regenerar dados e re-renderizar só o necessário. Ver [[reference-whisper-gpu-dlls]] para transcrição.
