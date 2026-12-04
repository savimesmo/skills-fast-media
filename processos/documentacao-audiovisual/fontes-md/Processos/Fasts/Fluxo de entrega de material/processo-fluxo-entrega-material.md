# Fluxo de entrega de material dos Fasts

**Status geral:** regra formalizada por e-mail em 30/10/2026. A foto de capa foi decidida em 07/10 e reforçada em 30/10. O controle por Trello ainda não existe (ver [Rastreabilidade com Trello](../Rastreabilidade%20com%20Trello/proposta-rastreabilidade-trello.md)).
**Fonte oficial:** [Comunicado de 30/10](../../../Documentos/Fasts/Comunicados/2026-10-30_procedimentos-gravacao-entrega.md).

## Por que existe

Houve material bruto enviado direto ao cliente sem revisão, vídeo editado que não foi encontrado no Drive sem backup dos brutos, e brutos subidos em pasta errada (o editor ficou sem o off para editar). Sem fluxo definido, ninguém sabe onde está o material.

## O fluxo

1. **Gravar.**
2. **Subir os brutos na pasta do cliente no Drive** (pasta certa, mês certo).
3. **Editar.**
4. **Subir o material editado** na pasta do cliente.
5. **Sinalizar ao analista** que está pronto (hoje no grupo; no Trello quando implantado).

## Regras

| Regra | Detalhe | Status |
|---|---|---|
| Material nunca vai direto ao cliente | Vale para bruto e editado. Tudo passa pelo Drive e pelo analista. | Formalizado em 30/10 |
| Mostrar o bruto só na tela | Se o cliente pedir para ver na gravação, mostrar no celular, sem enviar arquivo. | Orientação verbal (24/09) |
| Foto de capa em toda entrega | Pensada pelo Fast, sem exceção. Sugestão de 1 a 3 fotos no contexto de cada roteiro. | Decidido em 07/10, comunicado nos grupos; reforçado em 30/10 |
| Subir bruto e final | Sempre os dois. Se faltar off ou áudio, o editor devolve na hora. | Em execução por parte dos Fasts |
| Grupo próprio dos Fasts para material | Para o material não se perder no grupo geral, que mistura arte e design. | Grupo "[VG] Fasts Interno" existe; confirmar que é o usado para material |

## Estrutura de pastas do Drive [VG] Fast Media

```
[VG] Fast Media\
  !2026\
    NOME DO CLIENTE\
      01 JANEIRO ... 12 DEZEMBRO
  !2025\          (mesma estrutura)
  !Datas muito antigas\ !2019 ... !2024
```

Criada em agosto/2026, no padrão do drive CRIAÇÃO. Caminhos com `[VG]` exigem `-LiteralPath` no PowerShell.

## Em aberto

- Definir oficialmente em qual drive o Fast entrega o editado (Fast Media ou CRIAÇÃO); as fontes citam os dois.
- Checklist de entrega para o grupo dos Fasts (previsto no plano de ação, sem registro de envio).
- Ocorrências de material enviado direto ao cliente: definir se geram registro formal.
