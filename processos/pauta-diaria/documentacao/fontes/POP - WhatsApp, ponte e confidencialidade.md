# POP - WhatsApp, ponte de leitura e confidencialidade

| Campo | Conteúdo |
|---|---|
| Status | Em execução |
| Responsável | Diana Savi |

## 1. Regras de ouro
- A ponte do WhatsApp é **somente leitura**. A única escrita permitida é a mensagem das checagens ao grupo "Inbox Claude" (e outro destino só quando a Diana autorizar na hora).
- **Nunca** ler nem guardar o grupo "Editores Vanguarda - Sem Filtro" nem "Fasts Vanguarda - Sem Filtro": são canais pessoais de comunicação da Diana com a equipe. Eles ficam fora da lista de permissão.
- Só entram na leitura os grupos da lista de permissão. Grupos que não são da Vanguarda ficam fora.
- Nunca digitar senhas, nem ler ou repetir arquivos de credenciais.

## 2. Flag de formalização
- Tudo que vier **somente do WhatsApp** (pedido, regra, prazo) é registrado com o flag **NÃO DEVIDAMENTE FORMALIZADO**.
- Se o assunto já foi formalizado em e-mail ou documento, vale a versão formal e a do WhatsApp é desconsiderada.
- Mensagens de gestão com etapa e responsável já definidos confirmam o editor, mas quem pediu é quem fez o pedido original.

## 3. Como ligar a ponte
1. Rodar `pauta-diaria/iniciar_ponte.ps1`.
2. Se a ponte travar ao descobrir grupos novos, reiniciar resolve.
3. Se o aparelho desconectar, refazer o pareamento por QR code pela Diana.

## 4. Como enviar mensagem (apenas ao grupo autorizado)
- Enviar com `POST http://127.0.0.1:8080/api/send` com o destinatário e o texto, em UTF-8. Resposta com sucesso = enviado.
- Nunca copiar e colar de um chat para outro.
- Guardar o texto enviado em `estado/AAAA-MM-DD/<hora>/whatsapp.txt`. Uma mensagem por checagem, nunca reenviar.

## 5. Formato das mensagens
- Estilo breve e objetivo, só vídeo, tom de trabalho, negrito do WhatsApp com asteriscos, sem links nem rodapé.
- Time de edição (Vinicius, Guilherme e Diana) sempre primeiro; jobs de outros times (por exemplo PMZ) não entram em nenhuma contagem.
- As mensagens das 14h e das 19h são **simplificadas** (4 a 6 linhas, sem lista de jobs), por pedido da Luana.
- Quando a lista de jobs é pedida, **nunca agrupar jobs**: uma linha por job, com cliente e título.
- Não escrever explicações de contagem (por exemplo, "cada ajuste conta +1").
- "Resumido" significa somente o resumo do topo.

## 6. Confidencialidade geral
- Relatórios de 1:1 usam linguagem genérica, sem dados sensíveis.
- Salários e dados de desligamento nunca entram em documento compartilhado, e-mail em massa ou repositório.
- E-mails automáticos da rotina vão somente para a Luana. Usar apenas a conta corporativa (domínio vanguardamartech), nunca a conta pessoal.
