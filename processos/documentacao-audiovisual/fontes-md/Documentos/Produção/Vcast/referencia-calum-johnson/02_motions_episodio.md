# Referência mestra do Vcast — Motions, letterings, transições e câmera (corpo do episódio)

Vídeo: https://www.youtube.com/watch?v=hgCkiaz5yfA (The Calum Johnson Show, ep. com Alicia Lyttle, 1h42min).
Método: varredura do episódio inteiro (frame a cada 8 s) + detector de brilho/branco/preto/amarelo a 4 fps + folhas de contato densas (4–8 fps) nos momentos de motion. **Áudio não analisado.**
Ver também `01_abertura_calum_johnson.md`.

> Observação: a abertura (0–1:21) concentra quase todo o motion "autoral" (legenda cinética). **Depois dela o corpo do episódio é multicâmera limpo**, e os motions são quase todos funcionais: cards de definição, tela compartilhada com PiP, lower thirds de patrocínio, QR code e inserts de b-roll.

## 1. Letterings e gráficos de tela

### 1.1 Card de definição (glossário) — o "caixinha com nota" que o Fernando descreveu
Ocorrências identificadas: CONTEXT WINDOW (24:14), PROMPT ENGINEERING (33:12), SUPER PROMPT (34:02), LOCATION METADATA (43:46), AI SLOP (55:22), SECOND BRAIN (56:34), EM DASH (56:42), EFFORT LEVEL (57:22). Aparece quando o termo técnico é falado.

**Anatomia (medida em frames a 4 fps):**
- Painel **preto sólido** no **terço inferior esquerdo**, ocupando cerca de 70–72% da largura e ~22% da altura, encostado na borda esquerda e na borda inferior.
- **Faixa amarela grossa** (amarelo-vivo, igual ao amarelo da legenda da abertura) cobrindo toda a largura do painel, **no topo dele**.
- **Título**: caixa-alta, branco, negrito, tamanho pequeno (cerca de 12–14 px em 720p), alinhado à esquerda, logo abaixo da faixa.
- **Descrição**: 1–2 linhas, branco, peso regular, tamanho bem menor que o título (cerca de 7–8 px em 720p), alinhado à esquerda. Frase curta explicando o termo.
- Texto em fonte sem serifa neutra (estilo Arial/Helvetica).

**Animação (CONTEXT WINDOW):**
- **Entrada ≈ 0,75 s** (24:14,0 → 24:14,75): a faixa amarela aparece primeiro, com uma pequena abertura, e já com a largura final; o painel preto sobe/abre junto, o título aparece **centralizado** e desliza para a esquerda enquanto o painel encolhe até a largura final; o texto da descrição surge por último.
- **Permanência ≈ 8 s** (até 24:22,75).
- **Saída ≈ 0,75 s** (24:22,75 → 24:23,5): o painel desce, colapsa para o centro (título volta ao centro, descrição some), sobra só a faixa amarela e depois ela some pela direita.
- Sem transparência: o painel é opaco e cobre parte do enquadramento (a mão/mesa), nunca o rosto.
- Nada se move no plano de fundo: o card é independente da câmera.

### 1.2 Tela compartilhada com picture-in-picture
- Troca é **corte seco** (sem transição) do plano da câmera para a tela capturada em tela cheia (43:15,0; 16:34; 49:30 etc.).
- **PiP da pessoa** que fala: retângulo com cantos levemente arredondados e **borda amarela fina**, no **canto inferior direito**, ~13% da largura; aparece junto com o corte, sem animação.
- A tela compartilhada fica em fundo branco/claro (interface do ChatGPT) ou em tela escura (apps); nenhum gráfico adicional por cima além do PiP e, às vezes, dos cards de definição.
- Quando volta à câmera, também é corte seco.

### 1.3 Lower third de patrocinador (Vanta) — 19:22–19:26
- **Pílula roxo-escuro** (aprox. #2A0A54) com cantos arredondados no centro-inferior.
- **Entrada**: uma barra roxa fina cresce a partir da borda inferior (19:22,5), vira a pílula pequena (19:23,25).
- **Texto 1**: "LINK IN DESCRIPTION BELOW" (caixa-alta, branco, negrito, pequeno). Em 19:25,0 troca para **"VANTA.COM/CALUM"** (troca de texto sem animação).
- Permanece alguns segundos sobre a fala do host.
- Em 29:54: etiqueta **dourada/bege** "LINK IN DESCRIPTION BELOW" (outro patrocinador), pílula arredondada pequena.

### 1.4 QR code (ad read)
- No trecho patrocinado (29:07,75 em diante, ~55 s) o host fala direto para a câmera em **enquadramento próprio de comercial** (estante, fundo mais claro) e há um **QR code branco fixo no canto inferior direito** (~7% da altura), sem animação, durante todo o trecho.
- O trecho é aberto e fechado por **fade para preto** (29:07,5 e 30:01).

### 1.5 Barra de progresso laranja
- Linha fina **laranja (cor da marca patrocinadora, tipo Zapier)** na base do quadro, **crescendo da esquerda para a direita** durante o segmento patrocinado de ~16:03 a 19:20. Marca a duração do patrocínio e o encerramento natural.

### 1.6 B-roll e inserts
- 16:34–18:26: **capturas de tela de produto** (site MCP/Zapier, apps) em tela cheia, sem PiP, entre planos do host (cortes secos).
- 18:42: **close de laptop/tela** (b-roll "mãos na máquina"); 18:50: **homem sorrindo no laptop** (b-roll de estoque).
- 29:22: **selfie/vídeo de celular** do host como insert curto dentro do ad read.

## 2. Transições
- **Corte seco** é a transição padrão do corpo do episódio (multicâmera + tela).
- **Fade para preto** (~0,5 s) para abrir e fechar blocos: fim da abertura (0:48), início do apelo do host, saída do apelo (1:20), entrada e saída do ad read (29:07, 30:01) e fim do episódio (1:42:10).
- **Flash/varredura branca** e **fumaça/tinta**: só dentro da abertura (ver `01_`).
- **Sem** zoom-transition, spin, glitch ou whip no corpo do episódio.

## 3. Movimentos de câmera
- As câmeras são **fixas** (tripé): host de frente em plano médio, convidada de 3/4 à esquerda, plano geral da mesa (usado como respiro, ~5–10 s, entre blocos de fala).
- O ritmo vem dos **cortes entre ângulos**, que acompanham quem fala, com **reenquadramento digital (punch-in ~10–15%) sobre o mesmo ângulo** para dar variação. Visto no monólogo do host (0:57: plano aberto → plano ~12% mais fechado, corte seco; volta ao aberto em 1:09).
- **Não há movimento contínuo de câmera confirmado** (nem push-in lento, nem pan, nem whip) no corpo do episódio. O detector automático (612 planos a 3 fps; plano médio de 5 s e média de 11,5 s) marcou 47 planos longos com "deriva" de zoom acima de 6%, mas conferi dois deles comparando o primeiro e o último frame (41:30–41:51 e 32:27–32:57) e o enquadramento é o mesmo: foram falsos positivos causados pelos gestos. A mediana de zoom dos planos longos é 0%. Tratar a câmera como fixa, com variação só por corte e punch-in.
- A afirmação anterior de um "push-in lento" no apelo do host (0:49–0:55) **não se confirma**: o plano é estável; o que existe é o corte para plano mais fechado em 0:57.

## 4. Regras práticas para o Vcast
1. Corpo do episódio limpo; motion só quando serve (definição, tela, patrocínio).
2. **Card de definição**: painel preto + faixa amarela no topo, título em caixa-alta branco, descrição curta; 0,75 s de entrada, ~8 s parado, 0,75 s de saída; terço inferior esquerdo, nunca sobre o rosto. Usar para termos de marketing/gestão.
3. **Tela compartilhada**: corte seco + PiP com borda amarela no canto inferior direito.
4. **Patrocínio**: lower third em pílula (cor da marca) com link/URL; trecho de comercial com QR fixo e fades para preto; barra de progresso na cor da marca em segmentos longos.
5. **Câmera**: planos fixos, variar com punch-in de 10–15% e plano geral como respiro; fade para preto para abrir/fechar blocos.
6. Paleta fixa: amarelo vivo (legenda e faixa do card e borda do PiP), branco, preto.

## Pendências
- Áudio (música/SFX/risers): analisar com áudio.
- Medir cores e fontes exatas no arquivo de template original (aqui só estimado por frame).
- Confirmar se os cards de definição aparecem em outros trechos (varredura a 8 s pode ter perdido cards curtos).
