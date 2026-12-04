# Claquete Vanguarda

Duas peças: a **skill** que gera a claquete como animação Motion e o **script** que junta a claquete ao conteúdo.

## Skill (`SKILL-claquete-vanguarda.md`)
- Cópia do arquivo da skill do Claude `claquete-vanguarda`. Para usar, peça "claquete" no Claude com o briefing; a skill reúne os 13 campos e cria uma animação por claquete (1920x1080, 30 fps, 7 s: 5 s de ficha e 2 s de preto).
- Campos: título versão, duração, razão social do cliente, razão social da agência, produto, marca, produtora, CRT fornecido pela Ancine, data da produção, praça, closed caption, tecla SAP, audiodescrição.
- Regras: data = sempre a de hoje (fuso de Manaus); sem informação, CC/SAP/audiodescrição = `NÃO` e praça = `MANAUS`; copiar títulos e números exatamente como informados.
- O MP4 sai pelo Export da página e deve passar no Media Encoder com o preset da TV de destino (XDCAM MXF 1080i para Amazonas e Record, ProRes 422 HQ para Band).
- Ajuste depois da criação: troca de valor no campo `text` do módulo `scene-ficha.js`.
- A cópia serve de documentação. A skill original fica no Claude e não depende deste arquivo.

## Script (`juntar_claquete.py`)
Junta cada claquete (vídeo sem áudio) ao conteúdo correspondente e salva em `FINAL\` (MP4 H.264 CRF 18, AAC 192 kbps, 48 kHz).

```
python juntar_claquete.py "D:\caminho\para\pasta"
```
- Pré-requisitos: Python 3, FFmpeg e ffprobe no PATH.
- Entrada: pasta com MP4s; os arquivos de claquete têm `claquete` no nome.
- Pareamento: pelos tokens do nome (ignora palavras genéricas como `santo`, `fitness` e números 1 a 3; `30s` vira `30`).
- Saída: `FINAL\<nome do conteúdo>.mp4`. "Sem par" na tela = renomear e rodar de novo.
- Atenção: o comentário do topo do script fala em normalizar o áudio para -6 LUFS, mas o comando não aplica loudnorm.
