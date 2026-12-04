---
name: usar-gpu-sempre
description: "Regra global — sempre usar a GPU (RTX 3050 6GB) em render, encode, transcrição e IA local; medir uso DURANTE a execução"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-18T20:02:07.233Z
---

Sempre que a tarefa puder usar a GPU (render de vídeo, encode, transcrição, modelos locais de IA), configurar para usar a GPU NVIDIA (RTX 3050 Laptop 6GB) e confirmar que ela está mesmo trabalhando.

**Why:** em 18/11/2026 ela perguntou "tu ta usando gpu?" e depois mandou "regra global de usar a GPU". Eu tinha disparado o render do VT Manauara sem checar a GPU, e ainda errei ao medir: li o `nvidia-smi` depois do render acabar (0%) e concluí que não usou. A medição só vale durante a execução.

**How to apply:**
- Medir com `nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv -l 1` ENQUANTO roda (Bash em segundo plano ou outra chamada), nunca depois de terminar.
- Remotion: `Config.setChromiumOpenGlRenderer('angle')` já está no `remotion.config.ts`; para o encode, testar `--hardware-acceleration=if-possible` e, se não pegar NVENC, reencodar o resultado com `ffmpeg -c:v h264_nvenc`.
- ffmpeg: preferir `-hwaccel cuda` na leitura e `h264_nvenc`/`hevc_nvenc` na saída.
- Whisper/torch: usar cuda (ver [[reference-whisper-gpu-dlls]]); rembg/onnxruntime com provider CUDA quando disponível.
- Se algo não rodar na GPU, dizer isso e por quê, em vez de ficar calado.
- Relacionado: [[feedback-avisar-render-e-progresso]].
