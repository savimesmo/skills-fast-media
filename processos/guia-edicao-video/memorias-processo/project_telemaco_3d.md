---
name: project-telemaco-3d
description: Versão 3D de Telêmaco Borba (PR) com o mesmo motor da Manaus 3D; dia e noite; 8 paradas incluindo CEWK; em telemaco-3d/
metadata:
  node_type: memory
  type: project
  modified: 2026-11-25T17:55:21.012Z
---

Pasta `D:\Vibecodas\Claude\telemaco-3d\`: `build_data.py` (OSM → `telemaco-data.js`), `tb_parts.py` (trechos JS de Telêmaco), `make_telemaco.py` (gera `index.html` a partir de `manaus-3d/noite.html`), `build_artifact.py dia|noite` (gera `dist/`). Servidor: launch.json "Telemaco 3D" (porta 8766). `?modo=dia` = dia; sem parâmetro = noite (com player Winamp e música do MC3).

Paradas (nov/2026): Bonde Aéreo, Klabin Monte Alegre, Praça Luba Klabin, Av. Horácio Klabin/Prefeitura, Igreja Matriz N. Sra. de Fátima, Casa da Cultura, CEWK (Colégio Estadual Wolff Klabin, "nosso lendário CEWK" — a Diana estudou/convive), Parque das Crianças. A Diana trocou o Rio Tibagi pelo CEWK. Parque Ecológico Klabin ficou de fora (5 km fora do mapa, visita agendada).

**Why:** mesmo caminho da Manaus 3D: mapa real + voo em blur + versão noturna estilo Midnight Club 3.

**How to apply:** o OSM de Telêmaco tem poucos prédios (644), então as casas são geradas proceduralmente ao longo das ruas.

**Relevo (25/11/2026, v2 publicada):** DEM AWS terrarium → `gen_height.py` → `data/height.json` (grade 40 m, ±5 km, exagero 1,5x, base 760 m) → `telemaco-data.js` (`TB.hg`). `tb_terrain.py`: `HT(x,z)` em JS, malha do terreno, e deslocamento de vértices por shader (`dispPatch`, textura float) em tudo que entra em `world`; camadas planas (parques, ruas, água) são subdivididas (`tbSubdivide`). Materiais com `name:'nodisp'` ficam fora (cabo/gôndolas/pilares do bonde usam altura absoluta). Câmera, paradas, rota e abertura somam `HT`. Vale do Tibagi entre os dois bondes tem ~120 m de desnível exagerado.

**CEWK (v2):** remodelado pelas refs do Google Maps: bloco ocre de 3 andares, pavilhão escuro de duas águas, ginásio com abóbada e fachada verde com logo WK, piso hexagonal, letras de aço "C.E. WOLFF KLABIN" no gramado, palmeiras. Prefeitura, Casa da Cultura, Matriz e Bonde seguem como modelos da v1 (não refeitos com várias fotos ainda).

**v3 (25/11):** cidade pequena = casas baixas (68% 1 andar, máx 5) com telhado de duas águas/pirâmide; Matriz, Casa da Cultura, estação do Bonde e galpões da Klabin refeitos pelas refs; Parque com clareira. Bug corrigido: camadas planas (parques/ruas) ficavam escuras por normal/winding invertido após subdividir (tbSubdivide força normal para cima).

**v5 (25/11):** Matriz refeita com 12+ refs (terraço com muro de arrimo, vidro espelhado ondulado, aleta branca 'DA APARIÇÃO', prato, anexo de tijolo, postes azuis). Praça Luba = Praça dos Pinheiros (nome da Diana: o povo chama de Pinheiros); parada com visão ampla e araucárias com coroa em verticilos (candelabro). Parque das Crianças REMOVIDO (Diana não achou no mapa). Música: playlist aleatória Win1/Win2/Win3/Loose1 com crossfade de 8 s e swish Rewindb (arquivos em D:\Diana\Downloads, recodificados em noite/t_*.mp3); só no Telêmaco noite. Voo da/para a Klabin é direto por cima. Truque de refs: Street View thumbnail via curl `streetviewpixels-pa.googleapis.com/v1/thumbnail?panoid=..&yaw=..&pitch=..&w=900&h=600` (panoid vem da URL ao soltar o pegman).

**v6+ (25/11):** carrinhos tuning (Golf, Chevette, Opala, Parati azul) em tb_cars.py + neon no chão à noite; parada nova 'Encontro de Tunados' (lote entre Praça Castelo Branco e o posto Shell, perto de (-492,1000); posição estimada pelo mapa/satélite); só 1 gôndola por cabo; footways também entram no corte/aterro; botão Som mudo tudo, Tour removido; menu 3D clicável; música troca a cada cenário (crossfade 2 s); URL `?silent` deixa tudo mudo para testes (usar sempre ao testar, Diana ouve o áudio do painel); satélite Esri z16 → data/builtmask.json limita casas procedurais; celular = perfil LITE + deslize.

**Fechamento (25/11):** pasta de deploy `D:\Vibecodas\Claude\telemaco-3d-deploy\` (index.html = noite, dia/index.html = dia, telemaco-data.js, lib/, noite/ com as 6 faixas e a capa, _headers) + zip ao lado; testada em servidor local. Publicar arrastando a pasta no Netlify. Abertura = só letreiro neon (TELÊMACO vermelho, BORBA ciano). Primeira faixa = Menu Music do MC3, depois alterna com as outras. Ideia pendente: modo wallpaper para Wallpaper Engine (sem gate, tour automático, 30 fps, perfil leve).

**Pendente:** várias fotos por ponto para os outros 7 pontos (só CEWK e Prefeitura tiveram galeria do Maps vista); gôndolas em movimento e GPU real não verificadas (teste só em navegador headless lento); polígono OSM do CEWK (way 335989772) não baixou; música do jogo é da Rockstar (link privado). Ver [[project-manaus-3d]].
