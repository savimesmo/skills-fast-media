# RASCUNHO: Produção do VT Santo Run com o Claude (Resolve + Remotion)

**Status: rascunho de 19/11/2026, não publicado no Drive do ADM.** Descreve o que foi feito na sessão de 12/11/2026 (VT 60 s, cortes de 30 s e 15 s e Reels 9:16). Antes de virar POP, confirmar com a Diana o que repetiria e o que não.

**Vale para:** VT de evento ou campanha com material filmado (takes, drone, GoPro), editado no DaVinci Resolve com o Claude conectado por MCP, e pacote gráfico feito no Remotion.

## Resultado e tempo
- 4 peças: VT 60 s, VT 30 s, VT 15 s e Reels 9:16 (1080×1920), entregues em H.264 1080p.
- **2h54 de trabalho ativo** em uma sessão (10h30 às 14h33). No iClips o job é "Restauração de Brutas" (289211); o pedido original era só o tratamento de cor, sem roteiro nem briefing de execução.
- Referência sem IA (mediana do iClips, VT mais Reels, passando pela arte): cerca de 7 h.

## Passo a passo
1. **Conectar o Resolve** (MCP) e confirmar o projeto aberto.
2. **Perfil de cor da mídia.** Ler os metadados e olhar um frame de cada tipo de clipe; aplicar o perfil certo (drone DJI em D-Gamut/D-Log, câmera Sony XAVC conforme o formato). Importar e criar timelines sempre **na pasta certa** do media pool (Timelines, Visuais, Brutas, Musica/SFX).
3. **Transcrever as falas** (faster-whisper na GPU) para entender o que cada take diz, já que não havia roteiro. A ordem dos takes vem dos nomes das pastas (Intro, Escolha, Time, Encerramento, Extras).
4. **Montagem.** Primeira montagem com takes e narração; depois coberturas de drone sobre a fala, preenchimento de quadro nos takes em retrato e escolha dos trechos de GoPro. Timeline-base sem cortes (Montagem v2).
5. **Áudio.** Isolamento de voz e normalização dos clipes de fala e narração para pico de −6 dBFS.
6. **Cor.** Correção base por clipe, medida em todos os planos (os drones estavam lavados); recuperar o céu com tone mapping e uma LUT, sem estragar o resto.
7. **Pacote gráfico no Remotion** com a identidade do cliente (fonte e paleta do KV): cartelas, legendas e cartela final, nos formatos horizontal e vertical. Conferir acentos e ligaduras da fonte.
8. **Trilha.** Licenciada no Envato; cama com EQ e ducking pela envoltória do diálogo. Alinhar os cortes de 30 s e 15 s aos "drops" da música.
9. **Cortes derivados** do VT de 60 s, copiando itens e a cor; o Reels sai da base do corte de 30 s, com reenquadramento do drone 16:9 para 9:16.
10. **Transições** como um clipe único de 20 frames (horizontal e vertical), posicionado em cada corte, com o ponto em que a arte cobre 100% da tela no frame 10. Não renderizar a faixa inteira de transição.
11. **Frames pretos.** Varrer as timelines atrás de buracos na trilha de vídeo (1 frame preto no fim de alguns trechos).
12. **Render e entrega.** Renderizar as quatro versões em H.264 1080p e enviar ao grupo; guardar na pasta do job no Drive (`...\#OFF\VTs\11 NOVEMBRO\<job>\RENDER`).

## Armadilhas
- O render do Resolve pode ficar preso em "Audio Only": carregar o preset de vídeo (H.264 1080p) antes de renderizar.
- Scripts do Resolve estouram em cerca de 10 s: fazer em lotes pequenos.
- A API não faz corte nem trim: recortes são refeitos com AppendToTimeline.
- Fonte com acento quebrado e ligaduras SS e LL: conferir antes de renderizar tudo.
- Não renderizar várias prévias antes de fechar todos os ajustes: custo de tempo e de uso.
- Overlays em ProRes 4444 a 60 fps: marcar o FPS do clipe como 59,94 no Resolve para ficar frame-exato.

## O que ficou de fora e precisa de decisão
- Quem aprova cada etapa (cor, áudio, gráficos) antes do render final.
- Briefing mínimo para esse tipo de job (roteiro, takes marcados, referência).
- Se o 60 s vira o master e os outros são sempre derivados dele.
