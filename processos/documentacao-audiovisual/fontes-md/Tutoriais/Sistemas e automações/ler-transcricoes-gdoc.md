# Ler transcrições do Google Meet (.gdoc)

O Meet grava as transcrições como Google Docs. No computador, o arquivo `.gdoc` é só um **atalho de 204 bytes** que o Windows não abre (erro "Função incorreta"). O texto precisa ser lido pelo navegador logado na conta da Vanguarda.

## Onde ficam
- Meu Drive > Google Meet > `<nome da reunião> (recurring)` > `... - Transcript` (Documento) e `... - Recording` (vídeo).
- 1:1s organizadas: Meu Drive > Reuniões > 1-1s > pasta do colaborador.
- O e-mail **"Meeting records: <reunião>"** (de meetings-noreply@google.com) traz o link direto do Documento e da gravação.

## Passo a passo
1. Pegar o ID do documento:
   - pelo e-mail "Meeting records" (o link tem `/document/d/<ID>/`), ou
   - na busca do Drive no navegador: `https://drive.google.com/drive/search?q=<palavras> Transcript`. O resultado demora a carregar: esperar a lista aparecer. Os itens têm o ID em `data-id`; filtrar por IDs de 25 a 60 caracteres e imprimir só os títulos (não imprimir a página inteira).
2. Abrir `https://docs.google.com/document/d/<ID>/mobilebasic` em uma aba própria.
3. Ler o texto com o script de página: `document.body.innerText`. Para transcrições longas, devolver em **fatias de ~15.000 caracteres** (`slice(0,15000)`, `slice(15000,30000)`...). Uma daily de 26 minutos tem cerca de 35.000 caracteres.
4. Resumir ou extrair decisões. Não colar a transcrição inteira em documento compartilhado.

## O que não funciona
| Tentativa | Resultado |
|---|---|
| `.../export?format=txt` | Navegação bloqueada |
| `.../edit` | O Docs desenha em canvas: o texto não aparece no DOM |
| Enviar o texto lido para `localhost` por `fetch` | O Docs bloqueia (política de conteúdo) |
| Montar HTML com `DOMParser` na página do Docs | Bloqueado (Trusted Types) |

## Casos especiais
- **Transcrição vazia** (só cabeçalho): a gravação começou e parou, ou a transcrição não estava ligada. A reunião fica "sem registro".
- **Começo falso:** a mesma reunião pode ter dois documentos (um de ~2 min sem conteúdo). A conversa real é o de maior duração.
- **Sem transcrição, só gravação:** transcrever localmente com Whisper: `whisper "arquivo.m4a" --model medium --output_format txt --output_dir .` (modelo padrão `turbo`; modelos baixam na primeira vez para `~/.cache/whisper`). Vale para áudios de reunião gravados no celular.
- Alguns documentos de daily listam um notetaker (Fireflies) como participante; a transcrição segue o mesmo formato.
- Se o Drive ou o Docs pedirem login: parar e avisar a supervisora (não digitar senha).
- Exportações `.txt` já presentes nas pastas (por exemplo, "Transcript.txt") abrem direto, sem passar pelo navegador.

## Datas e nomes
O título do documento traz data e hora de início (ex.: `2026/11/03 09:28 GMT-04:00`). Usar essa data na ata, não a data de geração do PDF.
