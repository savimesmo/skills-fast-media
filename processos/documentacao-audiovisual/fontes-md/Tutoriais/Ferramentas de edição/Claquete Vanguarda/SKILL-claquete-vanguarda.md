---
name: "claquete-vanguarda"
description: Cria claquetes (ficha técnica de VT para TV) no padrão Vanguarda como animação Motion do Claude, a partir de briefing, prints ou dados soltos.
---

# Claquete Vanguarda (padrão)

Claquete de VT no padrão aprovado da Vanguarda Martech, montada como **animação Motion** (artifact do tipo Motion). Cada claquete é uma animação separada. O visual é fixo: **não faça as perguntas de estilo, cores ou duração** do tipo Motion — esta skill já responde as três (estilo = padrão abaixo, cores = paleta abaixo, duração = 7 s).

## 1. Reunir os dados (13 campos, nesta ordem)

| # | Campo (fixo, não editável) | Valor |
|---|---|---|
| 1 | Título versão: | do briefing |
| 2 | duração: | ex. `30”` ou `15”` (aspas curvas ”) |
| 3 | razão social do cliente: | |
| 4 | razão social da agência: | |
| 5 | produto: | |
| 6 | marca: | |
| 7 | produtora: | |
| 8 | crt fornecido pela ancine: | número do CRT |
| 9 | data da produção: | **sempre a data de hoje** (dia em que a claquete é feita), DD/MM/AAAA, fuso America/Manaus — mesmo que o print/briefing traga outra |
| 10 | praça: | |
| 11 | closed caption: | |
| 12 | tecla sap: | |
| 13 | audiodescrição: | |

Regras:
- Prioridade: o que o usuário escreveu > briefing > prints/claquetes anteriores enviadas como referência.
- Sem informação: CC, SAP e audiodescrição = `NÃO`; praça = `MANAUS`. Qualquer outro campo faltando: pergunte.
- Copie títulos e números **exatamente** como o usuário escreveu (sem corrigir grafia, acento ou ordem). Se divergir do print, use o do usuário e avise em uma linha.
- O texto aparece em caixa alta automaticamente; escreva os valores como vierem.
- Campos do briefing que não estão entre os 13 (período de exibição, formato, TVs): não entram; avise em uma linha e ofereça acrescentar.
- Vários VTs (ex.: 30” e 15”, praças diferentes): uma animação por claquete.

## 2. Criar a animação

1. Ache o tipo Motion: `Artifact` `action:"list"`, `scope:"types"` e pegue o `type_url` do tipo **Motion**.
2. Crie com `Artifact` `action:"publish"`, `type_url`, `title: "Claquete <Marca> — <nome do VT>"`, `auto_open:"after_first_write"`. Use o `url` retornado em todas as escritas.
3. Escreva no store com a ferramenta `ArtifactData` (as instruções do tipo explicam), nesta ordem:

**a) Um `batch`:**
- `film/meta` → `{"v":1,"title":"<mesmo título>","updatedAt":"<agora ISO>"}`
- `modules/scenes.json` → `{"kind":"json","text": SCENES_ROUGH}` (texto abaixo, como string)
- `modules/base.css` → `{"kind":"css","text": BASE_CSS}`
- `modules/logo.html` → `{"kind":"html","text": LOGO_SVG}` (a logo vetorizada; não é preciso subir arquivo)
- `film/script` → `{"code":"window.CUT = kit.scenes();"}`

**b) Um `set`:** `modules/scene-ficha.js` → `{"kind":"js","text": SCENE_FICHA}` com o array `VALORES` preenchido (13 strings entre aspas simples, na ordem da tabela; escape `'` se houver).

**c) Um `batch`:** `modules/scene-preto.js` → `{"kind":"js","text": SCENE_PRETO}` e `modules/scenes.json` com o mesmo texto de SCENES_ROUGH trocando `"stage": "rough"` por `"stage": "final"` (`if_version` = versão retornada no passo a).

Sem trilha sonora (claquete vai muda pro ar). Não renderize stills.

## 3. Responder

Uma linha dizendo que as claquetes estão prontas, uma tabela curta com os valores que mudam entre elas (título, duração, CRT, praça) e os campos comuns em uma frase. Sinalize só o que precisa de conferência (data substituída pela de hoje, grafia divergente do print, campos que ficaram de fora). Lembre que o MP4 sai pelo **Export** da página e deve passar no Media Encoder com o preset da TV de destino (XDCAM MXF 1080i para Amazonas/Record, ProRes 422 HQ para Band).

## 4. Ajustes depois

Para trocar um valor: `ArtifactData` `str_replace` no campo `text` de `modules/scene-ficha.js` (old_str = o valor antigo entre aspas, com `if_version`). Não mexa em CAMPOS, base.css nem na animação, a não ser que peçam.

## Padrão visual (referência)

1920×1080, 30 fps, 7 s: 5 s de ficha + 2 s de preto. Fundo vermelho `#D93C3C` com 13 faixas rosadas; painel vermelho escuro `#AB3232` que varre para a esquerda com overshoot e fica de 0 a 340 px; logo vetorizada Vanguarda (com "GROWTH COMPANY" em branco) na vertical dentro do painel, entrando quando o painel assenta. Linhas entram em cascata rápida (0,08 s), todas no lugar em ~1,6 s. Nome do campo escuro `#0E0E0E`, valor branco. Fonte: Barlow Semi Condensed 600 (substituta da HeronSans Medium; se o arquivo da HeronSans for enviado, suba como asset e use no `.linha`).

---

## SCENES_ROUGH

```json
{"v": 1, "stage": "rough", "look": "Padrão Claquete Vanguarda: fundo vermelho com 13 faixas rosadas, painel vermelho escuro que varre para a esquerda com overshoot, logo vetorizada vertical no painel, campos fixos escuros e valores editáveis em branco, caixa alta, cascata rápida; 2 s de preto no final.", "palettes": [["#D93C3C", "#AB3232", "#0E0E0E", "#F1A1A1"]], "theirs": 1, "width": 1920, "height": 1080, "fps": 30, "background": "#D93C3C", "fonts": {"sans": {"family": "Barlow Semi Condensed", "or": "instrument-sans", "weights": [400, 600]}}, "scenes": [{"id": "ficha", "name": "Ficha técnica", "dur": 5, "desc": "O painel escuro varre para a esquerda e as 13 linhas da ficha entram em cascata."}, {"id": "preto", "name": "Preto", "dur": 2, "desc": "Dois segundos de tela preta antes do filme."}]}
```

## BASE_CSS

```css
#stage { --ground:#D93C3C; --main:#AB3232; --second:#0E0E0E; --accent:#F1A1A1; --paper:#FFFFFF; --black:#000000; color:var(--second); font-family:var(--sans, system-ui, sans-serif) }
.ground { position:absolute; inset:0; background:var(--ground); overflow:hidden }
.words { position:absolute; margin:0; display:flex; flex-direction:column; gap:24px } .words > * { margin:0 }
/* ficha: 13 linhas, faixas e painel, medidas do template AE (1920x1080) */
.brilho { position:absolute; inset:0; background:linear-gradient(180deg, color-mix(in srgb, var(--accent) 45%, transparent) 0, transparent 140px, transparent 940px, color-mix(in srgb, var(--accent) 45%, transparent) 100%) }
.faixa { position:absolute; left:0; width:1920px; height:56px; background:linear-gradient(90deg, color-mix(in srgb, var(--accent) 95%, transparent) 0, color-mix(in srgb, var(--accent) 95%, transparent) 340px, color-mix(in srgb, var(--accent) 30%, transparent) 100%) }
.painel { position:absolute; left:0; top:-151px; width:2000px; height:1383px; background:var(--main); box-shadow:14px 0 32px rgba(0,0,0,.25) }
.linha { position:absolute; left:400px; height:56px; display:flex; align-items:center; gap:0.32em; white-space:pre; font-size:37px; font-weight:600; text-transform:uppercase; letter-spacing:-0.007em; line-height:1; color:var(--second) }
/* o nome do campo vem de um atributo: aparece e anima, mas não é editável na página */
.rot::before { content:attr(data-campo) }
.rot, .val { display:block }
.val { color:var(--paper) }
.logo { position:absolute; width:680px; height:115px; left:-170px; top:482.5px; transform:rotate(-90deg) }
.logo svg { display:block; width:100%; height:100% }
.tela-preta { position:absolute; inset:0; background:var(--black) }
```

## SCENE_FICHA

```js
const { seg, eo, eob, lerp } = kit;
// Campos fixos (aparecem animados, não são editáveis na página)
const CAMPOS = [
  'Título versão:', 'duração:', 'razão social do cliente:', 'razão social da agência:',
  'produto:', 'marca:', 'produtora:', 'crt fornecido pela ancine:', 'data da produção:',
  'praça:', 'closed caption:', 'tecla sap:', 'audiodescrição:',
];
// Valores de cada job (editáveis): um por campo, na mesma ordem
const VALORES = [
  /* 13 valores do job, na ordem dos CAMPOS */
];
// centro de cada linha/faixa (px), do template original
const ROW_Y = [104, 180, 256, 330, 404, 480, 554, 628, 702, 776, 850, 924, 998];
// entrada rápida: uma linha a cada 0,08 s; o valor chega logo depois do campo
const START = 0.2, STAGGER = 0.08, SLIDE = 0.42, FADE = 0.2, DX = 402, VAL_DELAY = 0.12, VAL_DX = 36;

kit.scene('ficha', {
  init(kit) {
    let html = '<div class="ground"><div class="brilho"></div>';
    for (const y of ROW_Y) html += '<div class="faixa" style="top:' + (y - 28) + 'px"></div>';
    CAMPOS.forEach(function (c, i) {
      html += '<div class="linha ficha-linha" style="top:' + (ROW_Y[i] - 28) + 'px">' +
        '<span class="rot" data-campo="' + kit.esc(c) + '"></span>' +
        '<span class="val ficha-val">' + kit.esc(VALORES[i] || '') + '</span></div>';
    });
    html += '<div class="painel ficha-painel"></div>';
    html += '<div class="logo ficha-logo">' + kit.module('logo.html') + '</div>';
    html += '</div>';
    kit.stage.append(kit.h(html));
    this.linhas = Array.from(kit.stage.querySelectorAll('.ficha-linha')).map(function (n) { return n.style; });
    this.vals = Array.from(kit.stage.querySelectorAll('.ficha-val')).map(function (n) { return n.style; });
    this.painel = kit.stage.querySelector('.ficha-painel').style;
    this.logo = kit.stage.querySelector('.ficha-logo').style;
    this.logoImg = kit.stage.querySelector('.ficha-logo svg').style;
  },
  render(t) {
    // logo: entra quando o painel assenta, revela no sentido da leitura, cresce com leve overshoot e respira
    const lw = seg(t, 0.75, 1.35), ls = eob(seg(t, 0.75, 1.45), 1.6);
    this.logoImg.clipPath = 'inset(0 ' + (100 - 100 * eo(lw)) + '% 0 0)';
    this.logo.opacity = seg(t, 0.75, 0.95);
    this.logo.transform = 'rotate(-90deg) translateX(' + lerp(-40, 0, eo(lw)) + 'px) scale(' + (lerp(0.86, 1, ls) * kit.breathe(Math.max(0, t - 1.45), 0.012, 3.2)) + ')';
    this.logo.filter = 'drop-shadow(0 4px 10px rgba(0,0,0,.25))';
    // painel escuro: varre da tela cheia para a faixa da esquerda (0-340 px), com overshoot (outBack)
    const p = eob(seg(t, 0, 1), 1.7);
    this.painel.transform = 'translateX(' + lerp(-70, -1660, p) + 'px)';
    // linhas em cascata: o campo entra da esquerda com fade, o valor chega logo atrás
    const vals = this.vals;
    this.linhas.forEach(function (s, i) {
      const t0 = START + i * STAGGER, v0 = t0 + VAL_DELAY;
      s.transform = 'translateX(' + lerp(-DX, 0, eo(seg(t, t0, t0 + SLIDE))) + 'px)';
      s.opacity = seg(t, t0, t0 + FADE);
      vals[i].transform = 'translateX(' + lerp(-VAL_DX, 0, eo(seg(t, v0, v0 + SLIDE))) + 'px)';
      vals[i].opacity = seg(t, v0, v0 + FADE);
    });
  },
});
```

## SCENE_PRETO

```js
// 2 s de preto após a claquete, como no template original
kit.scene('preto', {
  init(kit) {
    kit.stage.append(kit.h('<div class="tela-preta"></div>'));
  },
  render(t) {},
});
```

## LOGO_SVG

```html
<svg xmlns="http://www.w3.org/2000/svg" width="810" height="137" viewBox="278 315 810 137"> <path fill="#fff" d="M316.2 371.1L303 396.8L293.9 396.8L280.7 371.1L288.1 371.1L298.5 391.9L308.8 371.1ZM316.2 371.1 "/> <path fill="#fff" d="M336.9 388.4C334.7 387.7 331.7 387.1 327.7 387.1C323 387.1 320.2 387.9 320.2 390.1C320.2 392.4 322.3 392.5 325.5 392.5C328.9 392.5 333.7 391.5 336.9 390.1ZM343.2 385.9L343.2 396.8L336.9 396.8L336.9 394.1C333.1 396 328.8 397.2 323.7 397.2C317.7 397.2 313.9 395.2 313.9 390.3C313.9 384.7 320.1 383 326.9 383C330.6 383 334.1 383.5 336.9 384.5C336.9 380.4 331.6 380.1 328.7 380.1C325.8 380.1 322.4 380.3 317.9 381.6L315.7 377C320.1 375.6 324.4 374.8 328.9 374.8C338 374.8 343.1 377.7 343.2 385.9 "/> <path fill="#fff" d="M376.7 384.8L376.6 396.8L370.3 396.8L370.3 387.2C370.3 382.6 368.7 380.2 363.6 380.2C359.3 380.2 354.8 382.4 352.8 384.7L352.8 396.8L346.6 396.8L346.6 375.2L352.8 375.2L352.8 379C355.9 376.5 360.2 374.8 365.4 374.8C371.2 374.8 376.6 376.9 376.7 384.8 "/> <path fill="#fff" d="M403.2 385.7C403.2 381.7 400.5 380.1 394.6 380.1C388.7 380.1 385.9 381.7 385.9 385.7C385.9 389.6 388.7 391.3 394.6 391.3C400.5 391.3 403.2 389.6 403.2 385.7M409.6 375.2L409.6 393.4C409.6 402.2 403.7 406 395.5 406C389.2 406 384 404.8 381.9 404.3L381.9 399.2C384.4 399.7 389.3 400.7 394.1 400.7C400.6 400.7 403 398.2 403.2 392.7C401 395.1 397.4 396.6 392.3 396.6C384.9 396.6 379.6 393.3 379.6 385.7C379.6 378 384.9 374.8 392.3 374.8C397.4 374.8 401.1 376.2 403.2 378.7L403.2 375.2ZM409.6 375.2 "/> <path fill="#fff" d="M443.2 375.2L443.2 396.8L436.9 396.8L436.9 393C433.8 395.4 429.5 397.2 424.3 397.2C418.5 397.2 413.1 395.1 413 387.1L413.1 375.2L419.4 375.2L419.4 384.8C419.4 389.4 421 391.7 426.1 391.7C430.4 391.7 434.9 389.6 436.9 387.3L436.9 375.2ZM443.2 375.2 "/> <path fill="#fff" d="M469.5 388.4C467.3 387.7 464.3 387.1 460.3 387.1C455.6 387.1 452.8 387.9 452.8 390.1C452.8 392.4 454.9 392.5 458.2 392.5C461.6 392.5 466.3 391.5 469.5 390.1ZM475.8 385.9L475.8 396.8L469.5 396.8L469.5 394.1C465.7 396 461.5 397.2 456.4 397.2C450.3 397.2 446.5 395.2 446.5 390.3C446.5 384.7 452.7 383 459.5 383C463.3 383 466.7 383.5 469.5 384.5C469.5 380.4 464.2 380.1 461.3 380.1C458.4 380.1 455 380.3 450.5 381.6L448.3 377C452.7 375.6 457 374.8 461.6 374.8C470.6 374.8 475.8 377.7 475.8 385.9 "/> <path fill="#fff" d="M502.4 375.5L502.4 380.8C500.3 380.3 498.7 380.1 496.8 380.1C493.3 380.1 489.3 380.9 485.5 383.8L485.5 396.8L479.2 396.8L479.2 375.2L485.5 375.2L485.5 378.8C488.7 375.9 492.5 374.8 496.6 374.8C499.1 374.8 500.9 375.2 502.4 375.5 "/> <path fill="#fff" d="M527.2 386C527.2 381.7 524.1 380.1 518.5 380.1C512.9 380.1 509.9 381.7 509.9 386C509.9 390.3 512.9 391.9 518.5 391.9C524.1 391.9 527.2 390.3 527.2 386M533.5 367.4L533.5 396.8L527.2 396.8L527.2 393.4C524.9 395.9 521.1 397.2 516.4 397.2C509.5 397.2 503.5 394.3 503.5 386C503.5 377.7 509.5 374.8 516.4 374.8C521.1 374.8 524.9 376.1 527.2 378.5L527.2 367.4ZM533.5 367.4 "/> <path fill="#fff" d="M559.5 388.4C557.3 387.7 554.3 387.1 550.3 387.1C545.6 387.1 542.7 387.9 542.7 390.1C542.7 392.4 544.8 392.5 548.1 392.5C551.5 392.5 556.2 391.5 559.5 390.1ZM565.8 385.9L565.8 396.8L559.5 396.8L559.5 394.1C555.6 396 551.4 397.2 546.3 397.2C540.2 397.2 536.5 395.2 536.5 390.3C536.5 384.7 542.6 383 549.5 383C553.2 383 556.6 383.5 559.5 384.5C559.5 380.4 554.2 380.1 551.2 380.1C548.4 380.1 544.9 380.3 540.5 381.6L538.3 377C542.7 375.6 547 374.8 551.5 374.8C560.6 374.8 565.7 377.7 565.8 385.9 "/> <path fill="#fff" d="M757.5 383.2L767 383.2L767 391.2L764.1 391.2L764 388.8C762.6 390.4 760.3 391.4 757.1 391.4C751.6 391.4 748.3 388.7 748.3 383.7C748.3 378.8 751.6 376 757.8 376C763.8 376 766.7 378.4 767 382.1L763.1 382.1C762.9 380.9 761.8 379.2 757.8 379.2C752.8 379.2 752.1 382 752.1 383.8C752.1 385.6 752.8 388.4 757.8 388.4C761.5 388.4 763 386.8 763.1 385.7L757.5 385.7ZM757.5 383.2 "/> <path fill="#fff" d="M776.6 384L783.4 384C784.6 384 786.3 384 786.3 381.7C786.3 379.5 784.6 379.5 783.4 379.5L776.6 379.5ZM786.9 386.7L789.7 391.2L785.2 391.2L782.8 387.2L776.6 387.2L776.6 391.2L772.7 391.2L772.7 376.2L784.5 376.2C787.9 376.2 790.2 378.4 790.2 381.7C790.2 384.2 788.9 385.9 786.9 386.7 "/> <path fill="#fff" d="M810.4 383.7C810.4 380.7 808.9 379.2 804.9 379.2C800.9 379.2 799.3 380.6 799.3 383.7C799.3 386.8 800.9 388.2 804.9 388.2C808.9 388.2 810.4 386.7 810.4 383.7M795.5 383.7C795.5 378.7 798.3 376 804.9 376C811.4 376 814.3 378.8 814.3 383.7C814.3 388.6 811.4 391.4 804.9 391.4C798.3 391.4 795.5 388.7 795.5 383.7 "/> <path fill="#fff" d="M849.1 376.2L843.2 391.2L837.9 391.2L833.5 379.9L829.1 391.2L823.8 391.2L817.9 376.2L822.1 376.2L826.5 388L831.2 376.2L835.9 376.2L840.6 388L845 376.2ZM849.1 376.2 "/> <path fill="#fff" d="M872.8 379.5L865.5 379.5L865.5 391.2L861.7 391.2L861.7 379.5L854.4 379.5L854.4 376.2L872.8 376.2ZM872.8 379.5 "/> <path fill="#fff" d="M898.1 376.2L898.1 391.2L894.3 391.2L894.3 385.3L882.1 385.3L882.1 391.2L878.3 391.2L878.3 376.2L882.1 376.2L882.1 382.1L894.3 382.1L894.3 376.2ZM898.1 376.2 "/> <path fill="#fff" d="M927.4 376C933.4 376 936.4 378.3 936.8 382.6L932.8 382.6C932.5 380.2 930.6 379.2 927.4 379.2C923.5 379.2 921.9 380.6 921.9 383.7C921.9 386.8 923.5 388.2 927.4 388.2C930.6 388.2 932.5 387.2 932.8 384.8L936.8 384.8C936.4 389.1 933.4 391.4 927.4 391.4C920.9 391.4 918 388.7 918 383.7C918 378.7 920.9 376 927.4 376 "/> <path fill="#fff" d="M957.1 383.7C957.1 380.7 955.6 379.2 951.6 379.2C947.6 379.2 946 380.6 946 383.7C946 386.8 947.6 388.2 951.6 388.2C955.6 388.2 957.1 386.7 957.1 383.7M942.2 383.7C942.2 378.7 945 376 951.6 376C958.1 376 961 378.8 961 383.7C961 388.6 958.1 391.4 951.6 391.4C945 391.4 942.2 388.7 942.2 383.7 "/> <path fill="#fff" d="M989.5 391.2L985.6 391.2L985.6 380.9L979.4 391.2L976.7 391.2L970.4 380.9L970.4 391.2L966.6 391.2L966.6 376.2L971.8 376.2L978 386.8L984.3 376.2L989.5 376.2ZM989.5 391.2 "/> <path fill="#fff" d="M1009.1 381.7C1009.1 379.5 1007.3 379.5 1006.1 379.5L999.3 379.5L999.3 384L1006.1 384C1007.3 384 1009.1 384 1009.1 381.7M1012.9 381.7C1012.9 385 1010.6 387.2 1007.2 387.2L999.3 387.2L999.3 391.2L995.4 391.2L995.4 376.2L1007.2 376.2C1010.6 376.2 1012.9 378.4 1012.9 381.7 "/> <path fill="#fff" d="M1028.4 385.1L1025.4 379.1L1022.3 385.1ZM1029.8 388L1020.9 388L1019.3 391.2L1015.1 391.2L1022.8 376.2L1028 376.2L1035.7 391.2L1031.4 391.2ZM1029.8 388 "/> <path fill="#fff" d="M1060.1 376.2L1060.1 391.2L1054.9 391.2L1044.7 380L1044.7 391.2L1040.9 391.2L1040.9 376.2L1046.1 376.2L1056.3 387.5L1056.3 376.2ZM1060.1 376.2 "/> <path fill="#fff" d="M1065.3 376.2L1069.9 376.2L1075.6 383L1081.4 376.2L1086 376.2L1077.6 386.3L1077.6 391.2L1073.7 391.2L1073.7 386.3ZM1065.3 376.2 "/> <path fill="#fff" d="M711.5 449.8L606.2 449.8C598.8 449.8 592.8 443.8 592.8 436.4L592.8 331.1C592.8 323.6 598.8 317.6 606.2 317.6L711.5 317.6C718.9 317.6 725 323.6 725 331.1L725 436.4C725 443.8 718.9 449.8 711.5 449.8 "/> <path fill="#e20d17" d="M722.9 336.7L666.1 357.9L676 362L639.9 424.8L655 449.8L665.2 449.8ZM722.9 336.7 "/> <path fill="#e20d17" d="M636.5 418.4L657 382.8L618.9 317.6L606.2 317.6C598.8 317.6 592.8 323.6 592.8 331.1L592.8 345ZM636.5 418.4 "/> </svg>
```
