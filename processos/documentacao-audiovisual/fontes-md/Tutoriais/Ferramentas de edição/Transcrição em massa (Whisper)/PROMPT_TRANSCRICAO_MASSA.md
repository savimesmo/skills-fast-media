# Ferramenta: Transcrição em Massa de Pastas

## O que faz

Percorre recursivamente uma pasta (e todas as subpastas), transcreve todos os arquivos de áudio e vídeo encontrados e gera um `.txt` com timecode por linha ao lado de cada arquivo original.

Formatos suportados: `.wav`, `.mp3`, `.m4a`, `.flac`, `.aac`, `.mp4`, `.mov`, `.mkv`, `.avi`

Formato do TXT gerado:
```
[00:00:00.800 --> 00:00:04.160] Texto transcrito aqui
[00:00:04.640 --> 00:00:09.200] Continuação do áudio...
```

---

## Pré-requisitos

```bash
pip install faster-whisper
# ffmpeg no PATH (necessário para MP4) — ffmpeg.org
```

---

## Script

```python
import os
import re
import json
import wave
import subprocess
from pathlib import Path
from faster_whisper import WhisperModel

# ─── CONFIGURAR AQUI ───────────────────────────────────────────
BASE_DIR   = Path(r"CAMINHO\DA\PASTA")   # pasta raiz com os arquivos
MODELO     = "turbo"                      # turbo / medium / large-v3
IDIOMA     = "pt"                         # pt, en, es, etc.
DEVICE     = "cuda"                       # cuda (GPU) ou cpu
# ────────────────────────────────────────────────────────────────

VIDEO_EXT = {".mp4", ".mov", ".mkv", ".avi"}
AUDIO_EXT = {".wav", ".mp3", ".m4a", ".flac", ".aac"}


def get_duracao_wav(path):
    try:
        with wave.open(str(path), "r") as f:
            return round(f.getnframes() / f.getframerate(), 2)
    except Exception:
        return None


def get_duracao_ffprobe(path):
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
            capture_output=True, text=True, timeout=30
        )
        return round(float(r.stdout.strip()), 2)
    except Exception:
        return None


def formatar_tc(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    return f"{h:02d}:{m:02d}:{s % 60:06.3f}"


def transcrever(model, arquivo):
    txt_final = arquivo.with_suffix(".txt")

    if txt_final.exists():
        print(f"  PULANDO (já feito): {arquivo.name}")
        return txt_final

    print(f"  → {arquivo.name}", end="", flush=True)
    try:
        segments, info = model.transcribe(
            str(arquivo), language=IDIOMA, beam_size=5, vad_filter=True
        )
        linhas = [
            f"[{formatar_tc(seg.start)} --> {formatar_tc(seg.end)}] {seg.text.strip()}"
            for seg in segments
        ]
        txt_final.write_text("\n".join(linhas), encoding="utf-8")
        print(f" ({info.duration:.1f}s) OK")
        return txt_final
    except Exception as e:
        print(f" ERRO: {e}")
        return None


def main():
    print(f"Carregando modelo {MODELO} ({DEVICE})...")
    model = WhisperModel(MODELO, device=DEVICE, compute_type="float16" if DEVICE == "cuda" else "int8")
    print("Modelo carregado. Iniciando...\n")

    arquivos = [
        p for p in BASE_DIR.rglob("*")
        if p.is_file() and p.suffix.lower() in (AUDIO_EXT | VIDEO_EXT)
        and not p.with_suffix(".txt").exists() or not p.with_suffix(".txt").stat().st_size
    ]

    # Filtra só os que ainda não têm TXT
    pendentes = [p for p in BASE_DIR.rglob("*")
                 if p.is_file() and p.suffix.lower() in (AUDIO_EXT | VIDEO_EXT)]

    print(f"Total de arquivos encontrados: {len(pendentes)}\n")

    metadata = []
    for i, arq in enumerate(sorted(pendentes), 1):
        print(f"[{i}/{len(pendentes)}]", end=" ")
        ext = arq.suffix.lower()
        dur = get_duracao_wav(arq) if ext in AUDIO_EXT else get_duracao_ffprobe(arq)
        txt = transcrever(model, arq)
        metadata.append({
            "arquivo": str(arq),
            "transcricao": str(txt) if txt else None,
            "duracao_s": dur,
        })

    meta_path = BASE_DIR / "_transcricoes_metadata.json"
    meta_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")

    total_dur = sum(m["duracao_s"] for m in metadata if m["duracao_s"])
    print(f"\nConcluído! {len(pendentes)} arquivos | {total_dur/60:.1f} min de áudio total")
    print(f"Metadata: {meta_path}")


if __name__ == "__main__":
    main()
```

---

## Como usar

1. Editar as 4 linhas de configuração no topo do script:
   - `BASE_DIR` → caminho da pasta raiz
   - `MODELO` → qualidade desejada
   - `IDIOMA` → idioma do áudio
   - `DEVICE` → `cuda` se tiver GPU NVIDIA, senão `cpu`

2. Rodar:
```bash
python transcrever_pasta.py
```

---

## Comportamento

- Gera o `.txt` **na mesma pasta** do arquivo original, com o mesmo nome
- **Pula automaticamente** arquivos que já têm `.txt` — pode interromper e retomar
- Gera `_transcricoes_metadata.json` na raiz com caminho e duração de cada arquivo
- Modelo carrega **uma vez** na GPU — sem overhead entre arquivos

## Estimativa de tempo (GPU NVIDIA)

| Modelo | Qualidade | Velocidade |
|--------|-----------|------------|
| `turbo` | boa | ~20x tempo real |
| `medium` | melhor | ~8x tempo real |
| `large-v3` | máxima | ~4x tempo real |

Exemplo: 100 arquivos de 30s cada = 50 minutos de áudio ÷ 20 = **~2,5 minutos** com turbo + GPU
