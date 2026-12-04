# Setup: auto-free-banana — Google Flow Image Generation

Guia completo para instalar e configurar em um novo computador/conta.

---

## Pré-requisitos

- Windows 10 ou 11
- **Node.js v18+** → https://nodejs.org (necessário para `npx`)
- **Opera GX** ou **Google Chrome** instalado
- Conta Google com acesso ao Google Flow (labs.google/fx)
- **Claude Code CLI** instalado

---

## 1. Instalar o Claude Code

```bash
npm install -g @anthropic-ai/claude-code
```

Verificar:
```bash
claude --version
```

---

## 2. Configurar bypassPermissions (opcional, recomendado)

Evita prompts de aprovação a cada ferramenta. Edite (ou crie) o arquivo:

**`C:\Users\<seu-usuario>\.claude\settings.json`**

```json
{
  "permissions": {
    "defaultMode": "bypassPermissions"
  }
}
```

---

## 3. Instalar a skill auto-free-banana

A skill fica em `~/.claude/skills/auto-free-banana/`. Copie a pasta inteira do computador de origem ou clone do repositório se disponível.

Estrutura esperada:
```
~/.claude/skills/auto-free-banana/
├── SKILL.md
└── scripts/
    ├── main.ts
    └── flow-webapi/
        ├── client.ts
        ├── index.ts
        ├── constants.ts
        ├── exceptions.ts
        └── utils/
            ├── cookie-file.ts
            ├── get-auth-token.ts
            ├── http.ts
            ├── load-browser-cookies.ts
            ├── logger.ts
            └── paths.ts
```

---

## 4. Verificar o client.ts — `refreshCdpAfterNavigation()`

**Este é o ponto mais crítico.** Abra o arquivo:

`~/.claude/skills/auto-free-banana/scripts/flow-webapi/client.ts`

Localize o método `refreshCdpAfterNavigation()` (por volta da linha 481) e confirme que está na versão **close+reopen+800ms**:

```typescript
private async refreshCdpAfterNavigation(): Promise<void> {
  if (!this.cdp || !this.cdpTargetId || !this.cdpPort) return;

  if (this.cdpSessionId) {
    try { await this.cdp.send('Target.detachFromTarget', { sessionId: this.cdpSessionId }); } catch {}
    this.cdpSessionId = null;
  }

  if (this.cdpPage) {
    this.cdpPage.close();
    this.cdpPage = null;
  }

  await sleep(800);

  const pageWsUrl = `ws://127.0.0.1:${this.cdpPort}/devtools/page/${this.cdpTargetId}`;
  this.cdpPage = await CdpConnection.connect(pageWsUrl, 15_000);

  const { sessionId } = await this.cdp.send<{ sessionId: string }>('Target.attachToTarget', {
    targetId: this.cdpTargetId, flatten: true,
  });
  this.cdpSessionId = sessionId;
  await this.cdp.send('Runtime.enable', {}, { sessionId });

  if (this.verbose) logger.debug('CDP refreshed after navigation (page WS close+reopen)');
}
```

> ⚠️ **NUNCA use a versão "keep page WS"** (que só faz detach/reattach sem fechar o `cdpPage`). Essa versão foi testada e faz tanto o prompt 1 quanto o 2 falharem.

---

## 5. Criar o arquivo de consentimento da skill

A skill exige aceite explícito antes do primeiro uso. Crie o arquivo:

**Windows:** `C:\Users\<seu-usuario>\AppData\Roaming\baoyu-skills\flow-web\consent.json`

```json
{
  "version": 1,
  "accepted": true,
  "acceptedAt": "2025-08-10T00:00:00.000Z",
  "disclaimerVersion": "1.0"
}
```

Para criar via PowerShell:
```powershell
$dir = "$env:APPDATA\baoyu-skills\flow-web"
New-Item -ItemType Directory -Force -Path $dir
$consent = @{
  version = 1
  accepted = $true
  acceptedAt = (Get-Date -Format "o")
  disclaimerVersion = "1.0"
} | ConvertTo-Json
Set-Content -Path "$dir\consent.json" -Value $consent -Encoding UTF8
Write-Host "Consent criado em: $dir\consent.json"
```

---

## 6. Abrir o navegador com debug port

O script precisa se conectar ao browser via Chrome DevTools Protocol (CDP). É necessário abrir o browser com a flag `--remote-debugging-port`.

### Opera GX (perfil real do usuário)

```powershell
$operaPath = "$env:LOCALAPPDATA\Programs\Opera GX\opera.exe"
$profileDir = "$env:APPDATA\Opera Software\Opera GX Stable"

Start-Process -FilePath $operaPath -ArgumentList @(
  "--remote-debugging-port=9222",
  "--user-data-dir=`"$profileDir`""
) -WindowStyle Normal
```

### Google Chrome (perfil real do usuário)

```powershell
$chromePath = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$profileDir = "$env:LOCALAPPDATA\Google\Chrome\User Data"

Start-Process -FilePath $chromePath -ArgumentList @(
  "--remote-debugging-port=9222",
  "--user-data-dir=`"$profileDir`""
) -WindowStyle Normal
```

### Criar atalho permanente (recomendado)

Para não precisar rodar o PowerShell toda vez, crie um atalho na área de trabalho:

1. Clique direito na área de trabalho → **Novo → Atalho**
2. Em "Local do item", cole (ajuste o caminho do Opera/Chrome):
   ```
   "C:\Users\<usuario>\AppData\Local\Programs\Opera GX\opera.exe" --remote-debugging-port=9222 --user-data-dir="C:\Users\<usuario>\AppData\Roaming\Opera Software\Opera GX Stable"
   ```
3. Nomeie: **"Opera GX (Flow Dev)"**

> ⚠️ Feche qualquer instância do Opera GX antes de abrir pelo atalho — o browser não aceita duas instâncias com o mesmo `user-data-dir`.

### Verificar se a porta está ativa

```powershell
Invoke-WebRequest "http://127.0.0.1:9222/json/version" -UseBasicParsing | ConvertFrom-Json | Select-Object Browser
```

---

## 7. Fazer login no Google Flow

Na primeira execução, é preciso autenticar:

```bash
npx -y bun ~/.claude/skills/auto-free-banana/scripts/main.ts --login --verbose
```

O browser vai abrir o Flow — faça login com a conta Google. O cookie é salvo em:
`C:\Users\<usuario>\AppData\Roaming\baoyu-skills\flow-web\cookies.json`

---

## 8. Seleção de navegador (novo comportamento)

A partir desta versão, ao rodar o script interativamente, ele **sempre exibe os navegadores disponíveis** antes de iniciar:

```
Navegadores disponíveis:
  [1] Opera (porta 9222) — Google Flow - Ferramentas de IA criativas
  [2] Chrome (porta 9223) — Google

Selecione [1]:
```

- Se apenas um browser for encontrado, seleciona automaticamente e exibe confirmação
- Para pular a seleção (automação/batch), defina a variável de ambiente antes de rodar:
  ```bash
  export FLOW_WEB_DEBUG_PORT=9222
  npx -y bun .../main.ts --prompt "..."
  ```

---

## 9. Gerar imagens

### Geração simples (cria novo projeto)

```bash
npx -y bun ~/.claude/skills/auto-free-banana/scripts/main.ts \
  --prompt "Descrição da imagem aqui" \
  --aspect 9:16 \
  --count 2
```

### Batch (múltiplos prompts, mesmo projeto)

```bash
npx -y bun ~/.claude/skills/auto-free-banana/scripts/main.ts \
  --aspect 9:16 --count 2 \
  --prompt "Prompt 1" \
  --prompt "Prompt 2" \
  --prompt "Prompt 3"
```

### Adicionar prompts a projeto existente

```bash
npx -y bun ~/.claude/skills/auto-free-banana/scripts/main.ts \
  --project-id <uuid-do-projeto> \
  --aspect 9:16 --count 2 \
  --prompt "Prompt adicional"
```

---

## 10. Comportamento do prompt 1 após criação de projeto

Quando um **novo projeto é criado**, o script precisa navegar para ele e reconectar o CDP. Após essa reconexão, o Chromium leva ~15-20 segundos para rotear Input events confiáveis — nesse período o popover de configurações pode não abrir no prompt 1.

**Consequência na prática:** como o botão já exibe `crop_9_16 x2` como padrão, as imagens são geradas com as configurações corretas mesmo sem o popover abrir.

**Se precisar garantir o popover no prompt 1:**
1. Execute o batch normalmente (prompts 2-6 funcionam perfeitamente)
2. Após terminar, re-execute apenas o prompt 1 com `--project-id`:
   ```bash
   npx -y bun .../main.ts \
     --project-id <id-criado-no-batch> \
     --aspect 9:16 --count 2 \
     --prompt "Prompt 1 aqui"
   ```
   Com o browser já na página do projeto, nenhuma navegação ocorre → conexão quente → popover abre imediatamente.

---

## Referência rápida de modelos

| Flag `--model` | Nome no Flow |
|---|---|
| `NARWHAL` (padrão) | Nano Banana 2 |
| `NANO_BANANA_PRO` | Nano Banana Pro |

---

## Troubleshooting

| Problema | Causa | Solução |
|---|---|---|
| `FLOW_WEB_CHROME_PATH is required` | Porta 9222 fechada, script tenta abrir Chrome | Abrir o browser pelo atalho antes de rodar |
| `Nenhum navegador encontrado` | Nenhuma porta 9222-9226 ativa | Verificar se o browser foi aberto com `--remote-debugging-port` |
| Popover não abre no prompt 1 | Warm-up do CDP após navegação | Normal — imagens são geradas com settings corretos mesmo assim |
| `Failed to navigate to project page` | Timeout de navegação | Verificar conexão com labs.google/fx |
| Cookies expirados | Token Google expirou | Re-executar `--login` |

---

## Estrutura de cookies e dados

```
%APPDATA%\baoyu-skills\flow-web\
├── consent.json          ← aceite obrigatório
└── cookies.json          ← token Google (salvo pelo --login)
```

---

## Exemplo completo de primeira execução

```powershell
# 1. Abrir Opera GX com debug port
$operaPath = "$env:LOCALAPPDATA\Programs\Opera GX\opera.exe"
Start-Process $operaPath "--remote-debugging-port=9222 --user-data-dir=`"$env:APPDATA\Opera Software\Opera GX Stable`""

# 2. Aguardar 5s e verificar
Start-Sleep 5
Invoke-WebRequest "http://127.0.0.1:9222/json/version" -UseBasicParsing | ConvertFrom-Json | Select-Object Browser

# 3. Login (só na primeira vez)
npx -y bun "$env:USERPROFILE\.claude\skills\auto-free-banana\scripts\main.ts" --login

# 4. Gerar imagens (seleção de browser aparece automaticamente)
npx -y bun "$env:USERPROFILE\.claude\skills\auto-free-banana\scripts\main.ts" `
  --aspect "9:16" --count 2 `
  --prompt "Descrição aqui"
```
