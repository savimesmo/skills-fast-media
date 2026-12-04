# Transcrição em massa (Whisper) e IA local

Transcreve pastas inteiras de áudio e vídeo e grava um `.txt` com timecode ao lado de cada arquivo. Usado na transcrição do material de campanha do MDB 2026 e em transcrições de reuniões e episódios.

## Opção 1: Whisper de linha de comando (`transcrever_em_massa.py`)
```
python transcrever_em_massa.py "D:\pasta" [modelo] [idioma]
python transcrever_em_massa.py "H:\Clientes\Projeto X" turbo pt
```
Modelos: turbo (padrão), medium, large-v3, small, base. Idioma: pt, en, es... (opcional; detecção automática se omitido).
- Pré-requisito: `whisper` (openai-whisper) no PATH e FFmpeg. Modelo padrão `turbo`; idioma opcional.
- Percorre a pasta e subpastas; pula arquivos que já têm `.txt` (retomada segura).
- Formatos: mp3, mp4, m4a, wav, flac, ogg, aac, wma, opus, webm, mkv, mov, avi, m4v.

## Opção 2: faster-whisper com GPU (`transcrever_mdb2026_fast.py`)
- Pré-requisitos: `pip install faster-whisper`, FFmpeg no PATH, GPU NVIDIA (CUDA). Sem GPU: trocar `device="cuda", compute_type="float16"` por `device="cpu", compute_type="int8"` (3 a 5 vezes mais lento).
- Ajustar `BASE_DIR` no topo (pasta raiz com as subpastas dos candidatos). Saída em `BASE_DIR\_TRANSCRICOES\`, com o mesmo formato de pastas.
- Carrega o modelo uma vez e processa tudo; pula o que já tem `.txt`. Modelo `turbo`: cerca de 20 vezes mais rápido que o tempo real.
- Formato da linha: `[00:00:00.800 --> 00:00:04.160] texto`.
- `MDB2026_RETOMADA.md`: estado da transcrição do material e próximo passo (painel de combinações de VTs de 30 s: combo com vinheta + 1, 2 ou 3 candidatos; falta confirmar a duração das vinhetas). `transcrever_mdb2026.py` é a versão que chama o Whisper de linha de comando arquivo por arquivo (recarrega o modelo a cada um, por isso é mais lenta).
- `PROMPT_TRANSCRICAO_MASSA.md`: o prompt para pedir ao Claude que gere o script em outro computador.
- `CHECKLIST_INSTALACAO_TRANSCRICAO.txt`: passo a passo de instalação para quem não é da área técnica (Python, faster-whisper, checar GPU, rodar, erros comuns).

## IA local (Ollama)
`start_ollama.ps1` inicia o Ollama com os modelos em `D:\Ollama\models` (rodar a cada reinício do PC antes de usar o pipeline local).

## Problemas conhecidos
- `No module named faster_whisper`: instalar o pacote. `CUDA error`: usar CPU.
- O Whisper erra nomes próprios e termos técnicos; corrigir antes de usar a transcrição em ata ou legenda.
- Reuniões longas: a atribuição de falante da ferramenta de gravação pode estar errada; interpretar pelo contexto.
- Para separar quem fala em podcast com crosstalk, existe a skill `separar-falantes` (ver `Skills de vídeo do Claude`).
