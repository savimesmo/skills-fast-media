# Skill Remotion Motion Graphics

Cópia da skill local `remotion-motion-graphics` (a original fica em `.claude\skills\` do projeto). Orienta o Claude a criar vídeos e animações com Remotion (React renderizado quadro a quadro) sem o visual "genérico de IA".

## Conteúdo
- `SKILL.md`: regras obrigatórias e fluxo de trabalho (escopo, setup, build, render e verificação).
- `assets\theme.ts`: tema base (cores, curvas, presets de spring, fontes) para copiar para `src/theme.ts` do projeto.
- `references\motion-patterns.md`: componentes reutilizáveis (fundo, grade de cor, grão, vinheta, Ken Burns, revelação de palavras, stagger, contador, transições, parallax, legendas).
- `references\design-rules.md`: ritmo, tipografia, paletas e som.

## Regras principais
Nunca animação linear (sempre curva ou `spring()`); entradas com 2 ou 3 propriedades juntas; tudo escalonado; saídas mais rápidas que entradas; cinco camadas por cena (fundo, ativos, tipografia, correção de cor, grão e vinheta); Ken Burns em toda imagem; `OffthreadVideo` em vez de `Video` (o `Video` causa timeout em render sem janela); tempos derivados do `fps`; um único objeto de tema; renderizar, extrair quadros, olhar e corrigir antes de entregar.

## Como usar
Pedir ao Claude no projeto para criar ou editar um vídeo em Remotion; a skill é lida antes de escrever código. Render padrão: `npx remotion render src/index.ts <CompId> out/video.mp4 --codec h264 --crf 17`.

Exemplo de uso real: projeto do Vcast (`Vcast (Remotion)\`).
