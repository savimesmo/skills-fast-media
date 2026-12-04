# Entrega para TV: claquete, junção e exportação MXF

**Status:** em uso (VTs de TV, por exemplo os recorrentes do Santo Remédio).
**Ferramentas:** skill Claquete Vanguarda, `juntar_claquete.py`, `exportar_ame.py`, conversores MXF. Tutoriais em `Tutoriais\Ferramentas de edição\` (pastas Claquete Vanguarda e Conversão MXF e presets de TV).

## Visão geral
1. Gerar a claquete do VT (animação de 7 s, padrão Vanguarda).
2. Juntar a claquete ao conteúdo (script `juntar_claquete.py`).
3. Exportar no formato da emissora de destino (Media Encoder ou os scripts de FFmpeg).
4. Conferir e entregar.

## 1. Claquete
- Usar a skill **Claquete Vanguarda** (`SKILL-claquete-vanguarda.md`): 13 campos fixos, estilo e duração (5 s de ficha + 2 s de preto) já definidos.
- A data da produção é sempre a data de hoje (DD/MM/AAAA, fuso de Manaus), mesmo que o briefing traga outra.
- Sem informação: closed caption, tecla SAP e audiodescrição = `NÃO`; praça = `MANAUS`. Qualquer outro campo faltando: perguntar. Copiar títulos e números exatamente como informados.
- Uma animação por claquete (por exemplo, 30" e 15" são duas).
- O MP4 sai pelo **Export** da página. Claquete vai muda para o ar.

## 2. Junção claquete + conteúdo
- Nomear os arquivos de claquete com a palavra `claquete` no nome; o conteúdo, sem ela. O script casa pares pelos tokens do nome (por exemplo, a mesma sigla e a duração `15`/`30`).
- Saída: pasta `FINAL\` com o nome do arquivo de conteúdo, em MP4 (H.264, AAC 192 kbps, 48 kHz).
- Conferir sempre os pares que o script mostrar antes de seguir. Se aparecer "Sem par", renomear.
- Atenção: o cabeçalho do script diz que normaliza o áudio para -6 LUFS, mas o comando atual **não** aplica normalização. A normalização é feita na exportação (item 3).

## 3. Exportação por destino
| Destino | Formato | Observação |
|---|---|---|
| TV Record | MXF, MPEG-2 4:2:2 50 Mbps 1080i (TFF), PCM 24 bits | Áudio com loudnorm -12 LUFS (preset "TV RECORD -12") |
| TV Amazonas | Igual ao anterior | Loudnorm -6 LUFS (preset "TV AMAZONAS -6") |
| Band | MOV ProRes 422 HQ, PCM 16 bits | Preset "BAND" |
| Padrão | MP4 H.264 19 a 24 Mbps, AAC 320 kbps | Preset "MP4 Padrao" |
| Emissoras / REDEAM (com audiodescrição) | MXF com canais mono (6 canais Emissoras, 8 canais REDEAM) | Conversores `converter_mxf.py` (MOV com 2 tracks) e `converter_mxf_pgm.py` (MP4 PGM com 1 track) |

`exportar_ame.py` cria, para cada MP4 da pasta, uma subpasta com os 4 formatos acima (equivalentes aos presets do Media Encoder).

## 4. Conferência antes de entregar
- [ ] Claquete com os 13 campos conferidos contra o briefing (CRT, praça, duração, data).
- [ ] Duração total = claquete + conteúdo.
- [ ] Formato e áudio conforme a emissora (tabela do item 3).
- [ ] Nome do arquivo no padrão do job.

## Problemas conhecidos
- FFmpeg precisa estar no PATH (e `ffprobe` para o script de junção).
- Se o par claquete/conteúdo tiver nomes muito parecidos, o script escolhe o de maior coincidência de tokens e pode errar: sempre conferir a lista de pares.
