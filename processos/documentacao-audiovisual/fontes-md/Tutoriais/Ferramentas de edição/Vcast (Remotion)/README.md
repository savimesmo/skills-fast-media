# Vcast (Remotion): legendas, cortes verticais, carrosséis e logo

Projeto Remotion que produz as peças animadas do Vcast: legendas de abertura, cortes verticais (reels), carrosséis, prints para a arte e kit de logo. Processo que usa esta ferramenta: `Processos\Edição\Produção - Vcast\`.
Código em `codigo\` (cópia limpa: sem `node_modules`, sem dados do episódio e sem renders).

## Pré-requisitos
- Node.js e Remotion (`remotion`, `@remotion/cli`, `@remotion/bundler`, `@remotion/renderer`, `react`, `react-dom`). O `package.json` não lista as dependências: o projeto original usa `node_modules` por junção.
- Python 3 com `numpy`, `Pillow`, `pymupdf`; `faster-whisper` e `torch` só para `validar_tempos.py`.
- FFmpeg no PATH.
- Pastas de trabalho (caminhos fixos nos scripts; ajustar ao mudar de computador):
  - episódio bruto e transcrição por palavra (`palavras.json`);
  - `...\Vcast\PROGRAMA\Inserts e Assets` (logos, fontes Axiforma, dados de câmera `cam_lab.npy`/`cam_lateral.npy`, `reels_src`);
  - saídas em `...\PROGRAMA\Renders` (Legendas, Reels, Carrosseis).
- Fontes e logo oficial vêm do arquivo `VCAST LOGO VARIAÇÕES MOD 02` (.ai e .pdf), fornecido pela direção.

## Comandos
Rodar na pasta `codigo\`.

| Tarefa | Comando |
|---|---|
| Visualizar no Remotion Studio | `npm run dev` |
| Renderizar a abertura | `npm run render` |
| Legendas da abertura (ProRes 4444 com alfa, 1920x1080, 29,97 fps) | `node tools/render-legendas.mjs [c01 c02 ...]` (sem argumentos = todas) |
| Verificar as legendas (duração, alfa, cauda parada, flicker) | `python tools/verificar_legendas.py` |
| Pontos de corte com folga e dados de legenda palavra a palavra | `python tools/preparar_cortes.py` |
| Lista de cortes (md e csv) com timecode drop-frame 29,97 para o Premiere | `python tools/gerar_lista.py` |
| Frases candidatas a highlight | `python tools/candidatas.py <pasta_dados>` |
| Validar tempos com nova transcrição na GPU | `python tools/validar_tempos.py <pasta_tmp> [ids]` |
| Montar os cortes verticais a partir de frases-âncora | `python reels/build.py [r01 r02 ...]` |
| Renderizar reels (1080x1920, H.264 + AAC) | `node tools/render-reels.mjs [r01 ...]` ou `--still r01 120` para um quadro de teste |
| Modelos "história" (r11, r12) a partir de r01 e r02 | `python reels/historias.py` |
| Carrosséis com frases completas | `python reels/carrosseis.py` |
| Carrosséis e prints para a arte (8 por corte, limpo e com legenda) | `python reels/prints_carrosseis.py` |
| Kit da logo (SVG e PNG por variação, mais overlays de canto) | `python tools/logo_kit.py` (usa `logo_novo.py`) |
| Renderizar SVGs da logo em PNG | `node tools/render-logo.mjs trabalhos.json` |

## Como criar um novo corte vertical
1. Em `reels/build.py`, acrescentar uma entrada em `CORTES` com a frase-âncora (a frase é localizada nas palavras da transcrição).
2. `python reels/build.py rNN` gera o vídeo-fonte (canal esquerdo mono) e `reels/data/rNN.json`.
3. `node tools/render-reels.mjs rNN` renderiza. Estrutura do manual: gancho de 2,8 a 4 s com filtro (preto e branco ou VHS), título grande, riser, transição, contexto, legenda só depois do título, símbolo no canto.

## Problemas conhecidos
- O render pode falhar com `ERR_NETWORK_CHANGED`; o script tenta 4 vezes.
- `enableCaching: false` nos scripts: sem isso o empacotador pode reaproveitar código antigo.
- O .ai renderiza o "cast" da logo em fonte fina (fonte não embutida); usar a variação gerada a partir do PDF.
- Áudio dos brutos pode vir com fase invertida: usar só o canal esquerdo.
- A ferramenta de corte automático OpusClip não é usada (exige conta e upload do material do cliente).
- Dados do episódio (`reels/data`, `src/data/highlights.json`) não foram copiados: são regenerados pelos scripts a partir da transcrição.
