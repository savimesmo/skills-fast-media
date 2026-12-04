# Ponte do WhatsApp (leitura pelo Claude e envio ao grupo pessoal)

Instalada em out/2026 porque os pedidos de prioridade chegam em **grupos** do WhatsApp Business (a API oficial não cobre grupos). Código: clone modificado de `lharries/whatsapp-mcp`, em `D:\Vibecodas\Claude\whatsapp-mcp`, com cópia do servidor MCP em `pauta-diaria\ponte-whatsapp`.

## Peças
| Peça | O que faz |
|---|---|
| `whatsapp-bridge` (Go, biblioteca whatsmeow) | Conecta ao WhatsApp como aparelho vinculado, guarda mensagens num banco SQLite local e expõe uma API REST **só em 127.0.0.1:8080** |
| `whatsapp-mcp-server` (Python, `main.py`) | Servidor MCP **somente leitura** (conexão SQLite em modo `ro`). Ferramentas: `search_contacts`, `list_messages`, `list_chats`, `get_chat`, `get_direct_chat_by_contact`, `get_contact_chats`, `get_last_interaction`, `get_message_context` |
| Página do QR | `http://127.0.0.1:8099`, só neste computador (imagem em preto e branco; o QR do terminal escuro costuma não ler) |
| Lista de permissão | `allowed_chats.txt`, um JID por linha. A ponte só guarda chats da lista; sem o arquivo, não guarda nada |

Segurança aplicada: API só em localhost; ferramentas de envio e download removidas do servidor MCP; logs sem conteúdo de mensagens; banco e sessão **nunca** são sincronizados nem copiados (a pasta `store\` tem as chaves da sessão).

## Ligar
1. Terminal em `whatsapp-bridge` e executar `.\whatsapp-bridge.exe` (ou `iniciar_ponte.ps1` da pauta-diária).
2. Primeira vez, ou depois de ~20 dias: abrir a página do QR e parear pelo aparelho. A sessão expira e o QR precisa ser refeito.
3. O servidor MCP "whatsapp" está registrado no projeto (`claude mcp add --scope local`) e roda com a `.venv` do projeto. Ele só lê o banco, então **precisa da ponte ligada para ver mensagens novas**.
4. Toolchain: Go 1.27 em `D:\Go`; Python na `.venv` do projeto.

Verificar se está no ar: a porta 8080 responde (`/api/status` devolve 404, o que já indica servidor ativo).

## Ler
Usar as ferramentas MCP (`list_chats` com `query`, `list_messages` com `chat_jid`, `after`/`before` em ISO-8601). Para achar um chat pelo nome, `list_chats(query="parte do nome")`. **Não ler o terminal da ponte** (mostra linhas na tela).

## Enviar (somente ao grupo pessoal Inbox Claude)
O MCP não tem ferramenta de envio, de propósito. O envio é por HTTP direto na ponte:

```powershell
$body = @{ recipient = "<JID do grupo Inbox Claude>"; message = "texto" } | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:8080/api/send" -Method Post -Body $body -ContentType "application/json"
```

- Corpo JSON: `recipient`, `message` e, opcional, `media_path` (arquivo local).
- Resposta esperada: `success: True`. Para o JID, consultar `list_chats(query="Inbox Claude")`.
- Para mensagem com várias linhas, usar *here-string* (`@' ... '@`) do PowerShell. Negrito do WhatsApp: `*texto*`.

## Regras de uso
- **Envio só para o Inbox Claude** (caixa pessoal da supervisão) ou onde a supervisora autorizar. Nunca para colaborador ou cliente por conta própria. Pautas de 1:1 vão para o Inbox Claude, não para a pessoa.
- A rotina da pauta-diária envia ao Inbox Claude uma mensagem breve ao fim de cada checagem (09h, 14h, 19h). É a única escrita automática no WhatsApp.
- Ler só os grupos e períodos que a supervisora indicar. Canais pessoais ou informais dela com o time ficam **fora** da lista de permissão e nunca são citados em relatórios.
- Para incluir um chat novo: adicionar o JID em `allowed_chats.txt` e reiniciar a ponte.
- Relatórios com base em mensagens: linguagem de trabalho (tarefas), sem conteúdo pessoal.
- Pedido ou combinado que apareça só no WhatsApp é "NÃO DEVIDAMENTE FORMALIZADO" (ver `Processos\Administrativos\Formalização por e-mail`).

## Problemas conhecidos
| Sintoma | Causa e ação |
|---|---|
| `database is locked` | Corrigido com `busy_timeout` e WAL no DSN do SQLite; se voltar, reiniciar a ponte |
| MCP não mostra mensagens novas | Ponte desligada ou sessão expirada: ligar e refazer o QR |
| Chat não aparece em `list_chats` | Grupo fora da lista de permissão (a ponte descobre os grupos no início, mas só guarda mensagens dos listados) |
| Envio falha | Ponte desligada ou porta 8080 ocupada |

## Risco aceito
Cliente não oficial do WhatsApp: pode violar os termos de uso e levar à restrição do número. A supervisora aceitou o risco em out/2026.

## Dados que não entram em pasta compartilhada
Banco de mensagens, sessão (`whatsapp.db`), `allowed_chats.txt`, lista de nomes, executáveis e JIDs de pessoas.
