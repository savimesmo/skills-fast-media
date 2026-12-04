---
name: feedback-animacao-estudar-ref-e-simples
description: "Em ajuste de animação com referência, estudar a ref a fundo antes e fazer o pedido literal; não empilhar efeitos nem cobrir informação"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-23T20:44:28.192Z
---

Steel Port 289446 (nov/2026): V7 a V13 foram rejeitadas em sequência. A V14 foi aprovada em 23/11/2026.

**Why:** a Diana pediu "mais impacto" com 2 refs do Mega Saldão. Fui ajustando a versão anterior com efeitos (placa, raios, brilho, tremor) sem estudar as refs a fundo (só 16 quadros). Os efeitos cobriram m²/"a partir de" e a faixa de brilho virou "transição fantasma". O que ela queria era simples: toda informação entra antes da fala e o preço dá um pulo de escala lento no momento da fala.

**How to apply:**
- Estudar a ref a ~6 fps (folhas de contato) antes de mexer. Se ela mandou "refaça seguindo as refs", refazer, não ajustar.
- Fazer o pedido literal. Não adicionar efeitos não pedidos (placa, raios, brilho, tremor, zoom de câmera, redesenho de cartela).
- Nunca cobrir informação (m², "a partir de", nomes): desenhar essas camadas por cima.
- Entradas opacas, sem fade de opacidade (vira fantasma); só movimento e motion blur.
- Elemento não pode ficar parado em cartela longa: dar movimento contínuo discreto.
- Ver [[feedback-avisar-render-e-progresso]]. Pasta: Gepeto/job-289446-steelport-boa-vista, versão final src/SteelPortV14.tsx.
