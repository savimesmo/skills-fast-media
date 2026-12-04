# Conversão MXF e presets de TV (FFmpeg)

Scripts de linha de comando para entregar VTs em formato de emissora. O `README.md` desta pasta traz as especificações técnicas do MXF. Processo completo: `Processos\Edição\Produção - Entrega broadcast (claquete e MXF)\`.

## Pré-requisitos
- Python 3.9 ou mais novo.
- FFmpeg (e ffprobe) no PATH.

## Qual script usar
| Script | Entrada | Saída |
|---|---|---|
| `converter_mxf.py` | MOV com 2 tracks estéreo (principal + audiodescrição) | `MXF EMISSORAS\` (6 canais mono, progressivo) e `REDEAM\` (8 canais mono, entrelaçado TFF) |
| `converter_mp4_mxf.py` | MP4 com 2 tracks estéreo (principal + audiodescrição) | As mesmas duas pastas |
| `converter_mxf_pgm.py` | MP4 de PGM com 1 track estéreo (sem audiodescrição) | `MXF EMISSORAS\` (6 canais; os canais 5 e 6 mudos a -99 dB) |
| `exportar_ame.py` | MP4 (uma subpasta por arquivo) | 4 formatos: TV RECORD -12 LUFS (MXF), TV AMAZONAS -6 LUFS (MXF), BAND (MOV ProRes 422 HQ), MP4 padrão |

## Como rodar
Passar a pasta (ou o arquivo) como argumento. Sem argumento, o script pergunta a pasta.

```
python converter_mxf.py "D:\caminho\para\pasta"
python converter_mxf_pgm.py "D:\caminho\para\pasta"
python exportar_ame.py "D:\caminho\para\pasta"
```

As subpastas de saída são criadas dentro da pasta de entrada. Especificação dos MXF: vídeo MPEG-2 4:2:2 a 50 Mbps, 29,97 fps, 1920x1080, áudio PCM 24 bits a 48 kHz.

## Problemas conhecidos
- O nome dos scripts `converter_mxf.py` e `converter_mp4_mxf.py` confunde: o primeiro é para MOV, o segundo para MP4 (ambos com audiodescrição).
- Se o arquivo de entrada não tiver a quantidade esperada de tracks, o FFmpeg falha no mapeamento de áudio. Conferir com `ffprobe` antes.
- Os 4 presets do `exportar_ame.py` foram interpretados dos presets de Media Encoder (`.epr`); conferir a primeira entrega com a emissora.
