# video-to-MXF-Broadcast

Converte arquivos de vídeo (MOV ProRes / MP4) para MXF de broadcast com múltiplos canais de áudio mono PCM 24-bit, conforme padrão das emissoras brasileiras.

## Requisitos

- Python 3.9+
- [FFmpeg](https://ffmpeg.org/download.html) no PATH

## Scripts

### `converter_mxf.py` — MOV com audiodescricão → MXF Emissoras + REDEAM

Para arquivos MOV com **2 tracks estéreo** (principal + audiodescricão).

Gera dois outputs por arquivo:

| Formato | Canais | Vídeo |
|---|---|---|
| MXF EMISSORAS | 6 mono (ch1-4 principal · ch5-6 audiodesc) | MPEG-2 4:2:2 50Mbps progressive |
| REDEAM | 8 mono (ch1-6 principal · ch7-8 audiodesc) | MPEG-2 4:2:2 50Mbps interlaced TFF |

**Pasta inteira:**
```
python converter_mxf.py "C:\caminho\para\pasta"
```

**Arquivo único:**
```
python converter_mxf.py "C:\caminho\para\arquivo.mov"
```

As subpastas `MXF EMISSORAS\` e `REDEAM\` são criadas automaticamente dentro da pasta de entrada.

---

### `converter_mxf_pgm.py` — MP4 PGM (sem audiodescricão) → MXF Emissoras

Para arquivos MP4 de PGM com **1 track estéreo** (somente principal).

Gera um output por arquivo:

| Formato | Canais | Vídeo |
|---|---|---|
| MXF EMISSORAS | 6 mono (ch1-4 principal · ch5-6 mudo a -99 dB) | MPEG-2 4:2:2 50Mbps progressive |

```
python converter_mxf_pgm.py "C:\caminho\para\pasta"
```

A subpasta `MXF EMISSORAS\` é criada automaticamente dentro da pasta de entrada.

---

## Especificações técnicas

- **Codec de vídeo:** MPEG-2 Video, Profile 4:2:2 (profile 0)
- **Bitrate de vídeo:** 50 Mbps CBR
- **Frame rate:** 29.97 fps (30000/1001)
- **Resolução:** 1920×1080
- **Codec de áudio:** PCM signed 24-bit little-endian (`pcm_s24le`)
- **Sample rate:** 48000 Hz
- **Canais:** mono por stream (MXF Op1a)
- **Container:** MXF Op1a
