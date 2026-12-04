---
name: avisar-render-e-progresso
description: "Em render/tarefa longa, avisar sozinho ao terminar OU falhar, e manter plano e status atualizados sem ela precisar cobrar"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-18T19:56:56.350Z
---

Quando eu disparar um render (Remotion, ffmpeg, Resolve) ou qualquer tarefa longa em segundo plano, tenho que avisar a usuária **por conta própria** quando terminar **ou quando falhar**, sem ela perguntar "já acabou?".

**Why:** em 18/11/2026 (VT Black Friday Manauara) o render falhou por timeout de fonte, eu só descobri porque ela perguntou "nada ainda?" e depois "tu n ia me avisar nada?". O monitor que deixei só esperava o arquivo aparecer, então numa falha ficaria mudo. Ela também cobrou várias vezes que eu atualizasse o plano e dissesse o que estava fazendo.

**How to apply:**
- Todo monitor de render observa sucesso E erro (grep de "error" no log + arquivo final pronto) e avisa nos dois casos.
- Ao disparar o render, dizer em uma linha o que está rodando e quando volto a avisar; ao terminar, conferir o arquivo (duração, áudio, amostra de frames) antes de dizer que está pronto.
- Manter a lista de tarefas (update_plan) avançando a cada etapa e mandar uma linha curta de status em trabalhos longos, sem esperar ser cobrada.
- Fazer coisas em paralelo (download, leitura de PSD, render) em vez de uma por vez.
- Relacionado: [[feedback-avisar-bloqueio-login]] (também avisar na hora quando algo trava), [[feedback-always-use-d]] (arquivos e ferramentas em D:).
