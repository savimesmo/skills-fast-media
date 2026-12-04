---
name: project-doctor-reels-3-unidades
description: "Job iClips 289523 (Doctor + Saúde, Reels 3 unidades Manaus) — v1 pronta em D:\\Vibecodas\\Claude\\doctor-reels; endereços, trilha Envato e pendências"
metadata:
  node_type: memory
  type: project
  modified: 2026-11-17T16:43:43.219Z
---

Job iClips #289523 (Doctor + Saúde, entrega 18/11/2026): Reels vertical 30–45s com drone, linhas de trajeto, PINs 3D, IDV oficial, sem IA e sem degradê. Projeto Remotion em `D:\Vibecodas\Claude\doctor-reels` (src/, public/clips, out/doctor-reels-v1*.mp4).

- Material: `[VG] Fast Media\!2026\DOCTOR MAIS SAÚDE\09 SETEMBRO` (CENTRO e ZL = drone 4K vertical; DJALMA = Acesso Saúde, outra marca; DR ODICÉLIO = entrevistas). **Não há drone de Vieiralves** → cena de mapa 3D em código (OSM, volumetria estimada).
- Endereços (site oficial + Google): Centro Av. Joaquim Nabuco, 1365; Zona Leste Av. Autaz Mirim, 5959; Vieiralves Rua Rio Ituxi, 40 (OSM não tem numeração; pin no meio da rua, aproximado).
- IDV: Brandboard em `CRIAÇÃO\!2026\DOCTOR MAIS SAÚDE\!INSTITUCIONAL\EDITÁVEIS DA MARCA\Brandboard`; turquesa #0BB3BC, vermelho #E8193F, petróleo #153F54, Montserrat. Logo recortado do Brandboard.png (não há arquivo vetorial).
- Trilha: Envato "Tecnologia urbana criativa" (ChoclateFix, 99 bpm), escolhida pela Diana como "a menos pior"; licenciada na conta Vanguarda.
- Cortes sincronizados ao beat (99 bpm). Overpass: usar maps.mail.ru quando os outros caem.

**Why:** a Diana precisa entregar o job; rótulos de via nas tomadas de drone não foram verificados no local.
**How to apply:** ao revisar, confirmar rótulos "Av. Joaquim Nabuco / Av. Autaz Mirim" e o ponto do pin de Vieiralves antes de publicar. Ver [[feedback-always-use-d]].

**v2 (17/11/2026):** linhas/PINs/rótulos agora com tracking real (track.py → src/track.json, homografia acumulada por tomada; componentes em src/tracked.tsx). Cena de Vieiralves redesenhada (claro, sombras, árvores e carros procedurais; só 6 parques vêm do OSM). PIN separado com alpha em out/pin (.mov ProRes 4444, .webm, .png). Fita de rota é colada no chão com largura em perspectiva.

**Versões (17/11/2026):** A = out/doctor-reels-A-v4*.mp4 (drone + mapa 3D só em Vieiralves); B = out/doctor-reels-B-v1*.mp4 (mapa 3D das 3 unidades + cortes rápidos de drone, whip com cruz). Composições Remotion: DoctorReels e DoctorReelsB. Coordenadas reais (Google Maps): Centro -3.12977,-60.01927; Zona Leste -3.06419,-59.95153 (confirmada pela Comepi ao lado da fachada); Vieiralves -3.10333,-60.02348. Mapas gerados por process_map.py (OSM); Zona Leste tem quase nenhum prédio no OSM → lotes estimados (1.146) alinhados às ruas. Bolinha da rota só surge ao fim do traçado (pedido da Diana).

**A v5 (24/11/2026):** opção A aprovada pelo cliente (mais drone, sem tirar o mapa 3D). Drone de Vieiralves = clipes dji 0446–0451 de 19/08 na pasta `[VG] Fast Media\!2026\DOCTOR MAIS SAÚDE\08 AGOSTO\Reels\Clínica` (o link novo da Diana apontava pra essa mesma pasta). Usados: 0448 t=0–7,5s (avenida, rotulada "Av. Djalma Batista" — nome não confirmado), 0448 t=26,5s+ (órbita) e 0450 (fachada com PIN rastreado). Proxies VIEI_A/B/C em public/clips, tracking em src/track.json. Vídeo agora 45 s (trilha45.mp3), TOTAL_A=1350. Saída: out/doctor-reels-A-v5*.mp4. Não enviado ao Drive/iClips (job já fechado em 18/11).

**A v6 (24/11/2026):** a Diana pediu tirar a cena da órbita (VIEI_B) e inverter a ordem de Vieiralves: drone primeiro (VIEI_A avenida → VIEI_C fachada+PIN+cartão), mapa 3D depois (compact). Saída: out/doctor-reels-A-v6*.mp4 (45 s). Ainda não subido no Drive/iClips.

**Entrega v6 (24/11/2026):** v6 (completa 150 MB + leve 77 MB) subida em RENDERS (pasta Drive 1Tac4u4hGqLJicqOK4q-i_6wve7v5IlW9); comentário com link e tempo (1h30) postado e atividade "Ajuste cliente" concluída no iClips.
