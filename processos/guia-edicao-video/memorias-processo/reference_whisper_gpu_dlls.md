---
name: reference_whisper_gpu_dlls
description: faster-whisper na GPU (RTX 3050) falha com cublas64_12.dll; fix com os.add_dll_directory das pastas nvidia/*/bin
metadata:
  type: reference
---

faster-whisper 1.2.1 + ctranslate2 4.8.2 no Python314 de D: dá "Library cublas64_12.dll is not found" na GPU, mesmo com nvidia-cublas-cu12 e nvidia-cudnn-cu12 instalados.

**How to apply:** no topo do script, antes de importar faster_whisper, rodar os.add_dll_directory e colocar no PATH cada pasta `D:\Python\Python314\Lib\site-packages\nvidia\*\bin`. Testado em nov/2026: modelo medium em float16 funciona. Sem isso cai em CPU (small, int8), que é lento.
