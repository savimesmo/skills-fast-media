# Vcast: produção de edição por episódio

**Status:** em operação (piloto). Primeiro episódio publicado em 02/11/2026.
**Responsável pela edição e motion:** Diana (pega o piloto e depois ensina os outros editores).
**Base:** Vcast 2.0 Consolidado e Vcast Operacional Edição e Arte, ambos de 21/10/2026 (cópias em texto em `Documentos\Produção\Vcast\`). Onde a reunião de 21/10 mudou algo anterior, vale a 21/10.

## 1. Calendário e prazos
- Publicação toda segunda-feira, 12h.
- Entrega de edição e arte na sexta anterior à publicação (fim de semana de revisão).
- Sempre dois episódios gravados: um em edição e um na fila.
- Primeiro episódio (Camila Barroso): publicação 02/11, entrega 30/10. Seguintes: 09/11, 16/11, 23/11 e 30/11 (ordem de 09/11 ainda em definição).
- A Luana pediu a semana inteira para o primeiro episódio, para ver a operação na prática. O prazo padrão é ajustado depois dele.

## 2. Entregas por episódio
| Entrega | Detalhe | Responsável |
|---|---|---|
| Episódio completo | Cerca de 1 h, com abertura, vinheta de até 5 s e tela final | Edição |
| Chamada | Abertura de até 60 s em vertical, terminando com o dia do lançamento | Edição |
| 4 reels de tema | Só legenda e símbolo do Vcast no canto superior | Edição |
| 2 reels de publi | Com b-roll, no estilo dos vídeos de case do Breno | Edição |
| Canal de cortes | Até 4 vídeos de 7 a 12 min, sem edição (teto deliberado: o fluxo ainda não é automatizado) | Edição |
| Thumbnail, card de chamada, 7 capas de reels | Template do Vcast | Arte |

## 3. Passo a passo da edição
1. **Receber o material:** episódio no Drive e o roteiro que a direção manda a cada episódio (inserções, parceiros e falas do host).
2. **Marcar os momentos fortes:** a direção marca no Final Cut e manda por XML (abre no Premiere; só funciona para montagem bruta, efeito nativo do Final Cut não passa). A edição marca também e as duas visões são comparadas.
3. **Abertura de até 60 s:** é a parte mais importante. Tom mais sério, gancho no assunto sem entregar o ouro. Música emocional (lofi ou hip hop corporativo), riser e efeitos sonoros. Estrutura: 0–10 s impacto, 10–25 s surpresa, 25–40 s humanização, 40–55 s antecipação (sem a resposta), 55–60 s assinatura. Não alterar o contexto das falas.
4. **Vinheta de até 5 s**, depois o episódio. Nome e Instagram do convidado na tela.
5. **Corpo do episódio:** QR code quando o host cita a marca, tela cercada pela marca, nota explicativa para termo técnico (cards de definição: painel preto com faixa amarela, cerca de 8 s) e tela final com a vinheta.
6. **Reels:** começar no ponto alto, usar transição e voltar ao início do contexto; filtro vintage, preto e branco ou VHS e riser na entrada. Título grande no meio e legenda só depois dele, nunca junto. Símbolo do Vcast no canto. B-roll só nos reels de publi.
7. **Canal de cortes:** sem edição. O corte começa cerca de 1 min antes do assunto.
8. **Conferência antes de falar com a direção:** trechos que pedem decisão da direção (falas sobre dados pessoais ou segurança do convidado, palavrões, nomes de terceiros, ofertas e preços de patrocinador) ficam **só** nos documentos da direção e da edição, nunca nos do social nem da arte.

## 4. Pipeline técnico (Remotion, projeto `Vcast (Remotion)\codigo`)
Detalhes de uso em `Tutoriais\Ferramentas de edição\Vcast (Remotion)\README.md`.
- **Legendas de abertura:** uma por corte, ProRes 4444 com alfa, 1920x1080, 29,97 fps, com palavra-chave em vermelho. Verificar com `tools/verificar_legendas.py`.
- **Cortes verticais (reels):** `reels/build.py` + `tools/render-reels.mjs` (1080x1920, H.264 + AAC).
- **Carrosséis e prints para a arte:** `reels/prints_carrosseis.py`.
- **Logo:** kit gerado por `tools/logo_kit.py` a partir do arquivo oficial. Vermelho oficial `#E20E1A`; "cast" cinza `#606060`. O PDF traz o "cast" pesado (o oficial usado em vinheta, reels e carrosséis); o .ai renderiza o "cast" em fonte fina.
- **Áudio dos brutos:** em episódios anteriores os dois canais vieram com a fase invertida (em mono o som some). Usar só o canal esquerdo ou inverter a fase de um canal.

## 5. Checklist de entrega
- [ ] Abertura com no máximo 60 s, sem alterar o contexto das falas.
- [ ] Áudio claro, trilha sem cobrir a fala.
- [ ] Marcas, QR codes e dados conferidos com o roteiro.
- [ ] Cada corte faz sentido sozinho.
- [ ] 5 reels (chamada + 4 de tema), 2 de publi e até 4 cortes do canal exportados.
- [ ] Card de chamada e 7 capas de reels entregues pela arte; descrição e hashtags com a direção e o social.

## 6. Regras de ferramenta
- Edição em Premiere, After Effects e Animation Composer. Plugins exclusivos do Final Cut não são usados: a Diana recria os assets como templates para o editor só aplicar.
- IA ajuda a transcrever, separar por capítulos e sugerir trechos; o olhar humano decide. Não automatizar 100% agora.
- Não enviar material do cliente para serviços externos de corte automático (ex.: OpusClip) sem autorização: exigem conta e upload.

## 7. Pendências em aberto (21/10)
Confirmar o horário fixo de segunda com o host; ordem de 09/11; perfil de Instagram oficial; IDV de thumbs e capas com a Luana; teste do XML do Final Cut para o Premiere; combinar o acompanhamento remoto da direção até 16/11.

## Modelos
`modelos\briefing_arte_ep01.md` (briefing de arte) e `modelos\publicacao_ep01.md` (mensagem para o social): copiar e adaptar a cada episódio. Um documento por destinatário, curtos (até 2 páginas).
