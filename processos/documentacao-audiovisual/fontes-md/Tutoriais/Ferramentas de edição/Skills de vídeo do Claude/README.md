# Skills de vídeo disponíveis no Claude (referência)

Lista das skills instaladas para produção de vídeo e motion, com a função de cada uma. Descrições vindas da lista de skills do Claude; a presença não significa que todas já foram testadas em job real (estado do piloto: `Processos\Edição\Produção - Piloto IA de edição\`).

## Edição e transcrição
| Skill | Para que serve |
|---|---|
| `editor-video` | Editor de vídeo local (Remotion, HyperFrames, onetake, Kokoro TTS, FFmpeg, faster-whisper, SupoClip). Acionada ao pedir para editar, cortar, legendar, narrar, animar, montar vídeo ou "corta o silêncio" |
| `openai-whisper` | Transcrição local com o Whisper (`whisper arquivo --model turbo --output_format txt`) |
| `watch-video` | Assiste a um vídeo: transcreve, extrai quadros e contact sheets com timestamp, detecta eventos de movimento e de câmera (usada na análise da referência do Vcast) |
| `separar-falantes` | Separa as pessoas de um podcast (diarização e crosstalk): uma faixa de áudio por pessoa e transcrição com nome do falante |

## Motion e vídeo em código
| Skill | Para que serve |
|---|---|
| `remotion-*` (best-practices, captions, create, docs, interactivity, maps, markup, multimedia, render, saas, upgrade) | Conjunto de skills de Remotion |
| `remotion-motion-graphics` | Regras de craft para motion em Remotion (cópia em `Remotion Motion Graphics (skill)\`) |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use` | Vídeo em HTML (HyperFrames): contrato de render, CLI, mais de 450 blocos prontos e acesso a música, efeitos, imagens, voz e looks |
| `onetake` | Vídeos curtos de produto e launch (10 a 60 s) em uma composição HTML com movimento, som sintetizado e verificação automática |
| `breakdown`, `graph`, `map-route`, `minimalistic-graphics`, `stick-figure`, `zach-d-films` | Modelos de animação prontos para reels (vista explodida 3D, gráfico de crescimento, rota em mapa, linha minimalista, explicador com bonecos, curta 3D cartoon) |
| `threejs-*` (animation, asset-pipeline, fundamentals, geometry, interaction, lighting, loaders, materials, performance, postprocessing, react-three-fiber, shaders, textures) | Cenas 3D com three.js |

## Imagem e geração
| Skill | Para que serve |
|---|---|
| `auto-free-banana` | Gera imagens no Google Flow pelo navegador (ver `Auto Free Banana (Google Flow)\`) |
| `claquete-vanguarda` | Claquete de VT no padrão Vanguarda (ver `Claquete Vanguarda\`) |

## Regra de uso
Testou algo que funcionou? Feche o processo com o Claude (método do piloto), guarde a skill ou o `.md` nesta pasta de Tutoriais e registre o tempo.
