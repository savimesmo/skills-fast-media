# MDB 2026 — Transcrições em Massa · Retomada

## Estado atual (interrompido em 28/08/2026)

- **6 arquivos já transcritos:** ADAIL FILHO_1515 / SOM TASCAM (TASCAM_0752 a 0757)
- Local: `E:\PROPORCIONAIS MDB 2026\_TRANSCRICOES\FEDERAIS\ADAIL FILHO_1515\SOM TASCAM\`
- O script pula automaticamente arquivos que já têm `.txt` — retomada é segura

---

## Candidatos mapeados

### FEDERAIS (4 dígitos)
| Candidato | Nº | WAVs | MPs |
|---|---|---|---|
| ADAIL FILHO | 1515 | 19 | 18 |
| ARTUR NETO | 1545 | 27 | 22 |
| JESUS ALVES | 1500 | 16 | 13 |
| NATAN MACENA | 1522 | 24 | 29 |
| SAULLO VIANA | 1555 | 28 | 23 |

### ESTADUAIS (5 dígitos)
| Candidato | Nº | WAVs | MPs |
|---|---|---|---|
| KENEDY MARQUES | 15000 | 13 | 20 |
| LUANA FERRAZ | 15622 | 18 | 15 |
| PROFESSORA GINA GONZALES | 15002 | 9 | 7 |
| SIMAO PEIXOTO | 15111 | ~66 | ~52 |
| THIAGO ABRAHIM | 15789 | 18 | 19 |

**Total estimado: ~456 arquivos**

---

## Estrutura de saída gerada

```
E:\PROPORCIONAIS MDB 2026\_TRANSCRICOES\
  FEDERAIS\
    ADAIL FILHO_1515\
      SOM TASCAM\   ← TXT de cada TASCAM_XXXX.wav
      IMAGEM\       ← TXT de cada MVI_XXXX.mp4
    ARTUR NETO_1545\ ...
    JESUS ALVES_1500\ ...
    NATAN MACENA_1522\ ...
    SAULLO VIANA_1555\ ...
  ESTADUAIS\
    KENEDY MARQUES_15000\ ...
    LUANA FERRAZ_15622\ ...
    PROFESSORA GINA GONZALES_15002\ ...
    SIMAO PEIXOTO ESTADUAL 15111\ ...
    THIAGO ABRAHIM_15789\ ...
  _metadata.json   ← gerado ao final (durações + caminhos de todos os clips)
```

### Formato do TXT gerado
```
[00:00:00.800 --> 00:00:04.160] Adail, texto segundo. Vamos lá.
[00:00:04.640 --> 00:00:05.880] Fechou um. Vai.
[00:00:06.540 --> 00:00:11.060] Eu sou o Adail Filho e o meu compromisso é trabalhar por quem mais precisa
```

---

## Como rodar no outro dispositivo

### 1. Pré-requisitos
```bash
pip install faster-whisper
# ffmpeg precisa estar no PATH (baixar em ffmpeg.org se não tiver)
```

### 2. Script principal
`transcrever_mdb2026_fast.py` — já está em `D:\Vibecodas\Claude\`

Copiar para o outro dispositivo e ajustar o caminho se necessário (linha 8):
```python
BASE_DIR = Path(r"E:\PROPORCIONAIS MDB 2026")
```

### 3. Rodar
```bash
python transcrever_mdb2026_fast.py
```

- Carrega o modelo **uma vez** na GPU (faster-whisper turbo)
- Pula arquivos que já têm `.txt` — retomada segura
- Tempo estimado com GPU: **~30 minutos** para os ~450 arquivos restantes

---

## Próximo passo (após transcrições prontas)

Quando `_metadata.json` for gerado, avisar a Diana para montar o **painel de combinações de VTs** com:

- Combo 1: `vinheta + candidato + vinheta = 30s`
- Combo 2: `vinheta + candidato + candidato + vinheta = 30s`
- Combo 3: `vinheta especial 6s + candidato + candidato + candidato + vinheta = 30s`

**Pendente:** confirmar duração das vinhetas de entrada/saída para calcular o espaço disponível por candidato em cada combo.
