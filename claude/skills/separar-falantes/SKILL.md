---
name: separar-falantes
description: Separa as pessoas que falam em um video/audio de podcast (diarizacao + separacao de crosstalk) localmente, gerando uma faixa de audio por pessoa e transcricao com nome do falante. Use quando a usuaria pedir para "separar falantes", "quem fala quando", "separar vozes", "dividir as pessoas do podcast" ou lidar com crosstalk/fala sobreposta.
---

# Separar falantes (local)

Ferramenta local: pyannote (diarizacao com sobreposicao) + faster-whisper (transcricao por pessoa). Roda na GPU.

## Uso

```powershell
$env:HF_TOKEN  # precisa estar definido
& "D:\Vibecodas\separar-falantes\.venv\Scripts\python.exe" `
  "$env:USERPROFILE\.claude\skills\separar-falantes\separar.py" "CAMINHO\video.mp4" --falantes 3 --separar
```

Opcoes: `--falantes N` (informar o numero de pessoas melhora muito), `--separar` (usa IA para separar a fala sobreposta em faixas distintas; mais lento), `--sem-transcricao`, `--modelo small|medium|large-v3`, `--idioma pt`, `--out PASTA`.

## Saidas (pasta `<video>_falantes`)
- `1_separado/SPEAKER_xx.mp3`: so a separacao, volume original
- `2_nivelado/SPEAKER_xx.mp3`: mesma faixa com intervalos mudos, dinamica nivelada (dynaudnorm) e pico em -9 dBFS
- `transcricao.md` / `.srt`: texto por pessoa; trechos de crosstalk marcados com `[sobreposto]`
- `falantes.rttm` / `.json`: linha do tempo de quem fala (sobreposicao preservada)

## Pre-requisitos (uma vez)
Aceitar os termos (logada no Hugging Face) em: pyannote/speaker-diarization-community-1, pyannote/speaker-diarization-3.1, pyannote/segmentation-3.0 e pyannote/speech-separation-ami-1.0.

## Limites
- Sem `--separar`, no crosstalk a mesma fala aparece nas duas faixas (so marcada como sobreposta).
- Com `--separar`, a qualidade depende do audio; se cada pessoa tiver microfone proprio no arquivo original, use as trilhas originais em vez disso.
- Nomes saem como SPEAKER_00, SPEAKER_01...; renomeie manualmente.
