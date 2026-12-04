# Metodologia de 1:1: conduzir e sumarizar

Complementa o `processo-1on1.md` (cadência, 4 tempos, confidencialidade). Aqui está o passo a passo como a Diana e o Claude fazem na prática, do preparo à entrega dos links, mais a variante de feedback formal. Vale para Editores e Fasts.

## Visão geral

| Fase | Quando | Saída | Quem |
|---|---|---|---|
| 1. Preparar a pauta | Antes (manhã do dia, ou véspera) | Roteiro dos 4 tempos no WhatsApp da Diana (Inbox Claude) | Claude prepara, Diana revisa |
| 2. Conduzir | Na 1:1 | Gravação e transcrição do Meet | Diana |
| 3. Ler e sumarizar | Mesmo dia | JSON de análise (conteúdo higienizado) | Claude |
| 4. Gerar os documentos | Mesmo dia | Ata em PDF, histórico em .docx, transcrição em .txt | Claude (scripts) |
| 5. Entregar | Mesmo dia | Links do Drive no formato simples | Claude |
| 6. Fechar o ciclo | Dias seguintes | Pendências no controle de tarefas, próxima pauta | Diana e Claude |

## 1. Preparar a pauta

1. **Confirmar no Google Calendar** quais 1:1s existem na semana e a data e a hora de cada uma. Não presumir: se o evento não está na agenda, a 1:1 não aconteceu ou aconteceu em outro dia. Se a pauta é para "hoje", escrever "hoje", nunca "amanhã" por engano.
2. **Ler as fontes em ordem de confiabilidade**:
   - o histórico de tratativas da pessoa (.docx na pasta dela) e a ata anterior;
   - as dailies recentes e as decisões da semana (e-mails e Drive);
   - os grupos de WhatsApp operacionais (mensagens com data e hora);
   - a pasta Reuniões (Dailies, Check-ins, Semanais, Outros) e as saídas do Google Meet.
3. **Antes de escrever "sem registro" ou "não aconteceu", pesquisar de verdade** nas três frentes: e-mail, WhatsApp e pasta Reuniões do Drive. Em 06/11, itens marcados como "sem registro" tinham registro em e-mails enviados e aprovados; o erro foi corrigido, mas custou retrabalho.
4. **Montar a pauta nos 4 tempos** (modelo em `Reuniões\Modelos\modelo-pauta-1on1-4-tempos.md`):
   1. Como a pessoa ESTÁ (carga, entregas, comunicação, com datas).
   2. Como eu QUERO que esteja (rotina, registro, ferramentas).
   3. Onde eu quero que CHEGUE (30 a 60 dias).
   4. COMO vai fazer isso (ação, dono, prazo).
   Acrescentar **perguntas de aprofundamento** e **em aberto** (o que ficou pendente da 1:1 anterior).
5. **Cuidados da pauta**: sem saúde, vida pessoal, salário, conflito nominal ou decisão ainda não comunicada. Pauta é do condutor: vai para o Inbox Claude, nunca para o colaborador.
6. **Enviar** pelo bridge do WhatsApp (`POST localhost:8080/api/send`, JSON UTF-8) para o grupo Inbox Claude. Se algo mudar depois (data, fato errado), mandar correção logo, com o dado certo.

## 2. Conduzir

- Conferir se o Meet está **gravando com transcrição**. Sem isso, anotar no mesmo dia.
- Abrir lembrando que o espaço é confidencial.
- Reconhecer o que melhorou antes de tratar o que recorre.
- Perguntar, ouvir, **não corrigir a pessoa na hora**; depois dar o contexto e o que se espera.
- Fechar com combinados (o que, quem, até quando) e a data da próxima 1:1.

## 3. Ler e sumarizar a transcrição

**Ler a transcrição**
- Transcrição do Meet em Google Docs: abrir `https://docs.google.com/document/d/<ID>/mobilebasic` e ler `document.body.innerText` em blocos. A exportação direta de txt é bloqueada, então o texto bruto é copiado do que foi lido.
- Áudio solto (WhatsApp ou gravação local): transcrever com Whisper (`--language pt`, modelo `medium`) e **cortar a conversa de antes de começar**. A transcrição automática erra nomes próprios e termos soltos (ex.: Bodytech virou "Borytech"). Marcar essas dúvidas no cabeçalho do arquivo.
- Se quiser garantia de fidelidade, conferir trechos críticos com o original.

**Sumarizar em JSON de análise** (um por 1:1, em `scripts-1on1\<nome>_analise.json`):
- `pessoa`, `data_extenso`, `duracao`, `formato`, `facilitadora`.
- `secoes`: os 4 tempos, em parágrafos corridos e `bullets`, com subseções quando fizer sentido (ex.: 4.1, 4.2).
- `encaminhamentos`: rótulo e texto de cada combinado.
- `docx`: bloco para o histórico, com `titulo_secao`, `contexto`, `pontos`, `orientacoes`, `combinados`, `melhorou`, `recorreu`, `em_aberto` e `pendencias` (item, responsável, status com data).
- `nao_usar`: o que foi deixado de fora e por quê (só para quem escreve).

**Regras de sumarização**
1. Cada afirmação tem origem na transcrição ou em fonte datada. Nada inferido.
2. **Higienizar**: sem palavrão, gíria nem erro de reconhecimento. Nomes de ferramentas e clientes grafados corretamente (Iclips, Fast/Fasts, Bea).
3. **Aplicar a regra de confidencialidade** (ver abaixo) no JSON, não depois. O que sai vai para `nao_usar`.
4. Corrigir distorções da fala sem mudar o sentido (ex.: "não gravei mais lá" vira "decisão sobre atendimento do cliente", se for sensível).
5. Pendências sempre com posição datada ("posição em DD/MM"). Sem desfecho registrado, escrever isso.

## 4. Gerar os documentos

Scripts em `D:\Vibecodas\Claude\documentacao-audiovisual\scripts-1on1\` (Python 3.9 em `D:\Python\Python39`, com `python-docx` e `reportlab`; rodar com `-X utf8 -I` e `sys.path.insert(0, r"D:\Python\Python39\Lib\site-packages")`).

| Etapa | Script | Resultado |
|---|---|---|
| Ata | `gerar_atas_<ddmm>.py` (lê o JSON) | `ata_1on1_<nome>_<ddmmaa>.pdf`: título, tabela (data, duração, formato, facilitadora), seções numeradas, Encaminhamentos |
| Histórico | `atualizar_docx_<ddmm>.py` | Nova seção no `Historico_Tratativas_Evolucao_<Nome>.docx`, bloco Evolução e Pendências atualizados, cabeçalho "atualizado em DD/MM/AAAA". **Faz cópia .bak em `backup-historicos` antes** |
| Transcrição | cópia do texto lido | `transcricao_1on1_<nome>_<ddmmaa>.txt` |

Para uma 1:1 nova, copiar os scripts do dia anterior e trocar a data e o nome do JSON.

**Onde salvar**: `J:\Meu Drive\Reuniões\1-1s\<Pessoa>\<DD-MM>\` (ata e transcrição) e `...\1-1s\<Pessoa>\Historico_Tratativas_Evolucao_<Nome>.docx` (histórico). Relatórios para liderança vão para `J:\Meu Drive\RELATÓRIOS\<ano>\<MM - Mês>\`, direto na pasta do mês, sem subpasta.

**Verificar antes de entregar**: abrir o PDF (número de páginas, texto extraído), conferir o docx (seção nova, evolução, pendências) e fazer a busca de sensíveis (saúde, atestado, salário, R$, nomes de conflito).

## 5. Entregar os links

- Devolver **o link simples do Drive**, um por arquivo, no formato `https://drive.google.com/file/d/<ID>/view`, com uma linha dizendo o que é cada um (ata, transcrição, histórico).
- Arquivo recém-salvo demora para aparecer na busca do Drive. Buscar no Drive pelo nome em `drive.google.com/drive/search?q=<nome sem barras>` e ler os elementos `[data-id]`. Se ainda não indexou, informar o caminho local e prometer o link depois.
- Mensagens operacionais vão por `POST localhost:8080/api/send` para o grupo Inbox Claude. **Nunca copiar e colar** do WhatsApp para outro lugar.

## 6. Fechar o ciclo

- Combinados com prazo entram no controle de tarefas.
- Na pauta da próxima 1:1, abrir pelo **em aberto** da anterior.
- 1:1 refeita ou remarcada: refazer o registro e atualizar o histórico, para não ficar duas versões.

## Variante: feedback formal (corretivo)

Usar quando a liderança pede uma conversa formal com registro (ex.: roteiro da Luana de 10/11). É uma conversa com início, meio e fim definidos, não uma 1:1 de desenvolvimento. Roteiro em **5 passos**:

1. **Fatos**: um a um, com data, hora e **fonte** (grupo, e-mail, ata). Pedir a **versão da pessoa em cada ponto**, uma de cada vez, e anotar sem corrigir.
2. **Impacto**: no planejamento de outros setores, na decisão, na entrega e na relação com o cliente.
3. **Expectativa**: o que deve acontecer sempre (avisar na hora, por escrito, com quem foi afetado).
4. **Recorrência**: citar o feedback anterior e dizer que se espera mudança efetiva e imediata.
5. **Combinados**: a pessoa repete o entendimento **com as próprias palavras**, envia a lista por escrito no mesmo dia e há **data de acompanhamento**.

**Documento de apoio** (.docx em RELATÓRIOS do mês): resumo, linha do tempo com evidências, roteiro dos pontos A a D com "versão da pessoa", situação da resolução, combinados e modelo de registro para a liderança. Campos de resposta ficam em amarelo até serem preenchidos.

**Depois da conversa**
1. Transcrever e sumarizar (fase 3).
2. Conferir **o que o roteiro pedia e o que realmente foi coberto**: fatos, versão da pessoa em cada um, recorrência, lista escrita, data de acompanhamento. O que faltou aparece como "não fechado" no registro, com franqueza, e a supervisão decide se retoma.
3. Atualizar o documento de apoio e o rascunho de e-mail à liderança (curto, decisões primeiro, anexar o documento de apoio; transcrição só se a liderança pedir).
4. E-mail vai como **rascunho**; a Diana revisa e envia.

**Cuidados**: tom firme e objetivo; sem comparar com outros Fasts; não citar saúde nem vida pessoal (da pessoa ou de terceiros, nem como exemplo); não falar de medida adicional ou RH com a pessoa. Se a pessoa alegar que não recebeu as regras, conferir o canal (e-mail com devolução por caixa cheia não vale como ciência) e reenviar por um que funcione.

## Regra de confidencialidade (resumo)

Fora de ata, histórico, pauta e registro: saúde (inclui atestados e acompanhamento), vida pessoal, salário e valores, conflitos com nomes, feedback de terceiros, decisões internas ainda não comunicadas, dados pessoais sensíveis. Usar linguagem genérica. A **transcrição bruta** pode conter esses temas: guardar na pasta restrita de 1:1, com aviso de "uso interno" no cabeçalho, e não anexar nem compartilhar sem decisão da supervisão.

## Erros que já aconteceram (evitar)

| Erro | Como evitar |
|---|---|
| Presumir que uma 1:1 existiu sem conferir a agenda | Conferir o Google Calendar antes de montar pauta ou registro |
| Marcar "sem registro" sem pesquisar | Pesquisar e-mail, WhatsApp e pasta Reuniões antes |
| Pauta dizendo "amanhã" quando é hoje | Conferir a data antes de enviar |
| Ordem de eventos errada em mensagem | Montar a linha do tempo com data e hora e reler antes de enviar |
| Anexar ou citar transcrição com conteúdo sensível | Revisar a transcrição inteira antes de qualquer envio |
| Conduzir feedback formal sem passar pelos fatos | Levar o roteiro com os pontos A a D e marcar cada um durante a conversa |

## Documentos relacionados
- `processo-1on1.md` (cadência, 4 tempos, confidencialidade)
- Modelos: `Reuniões\Modelos\` (pauta 4 tempos, ata, histórico)
- Ponte WhatsApp: `Tutoriais\Sistemas e automações\ponte-whatsapp.md`
- Leitura de transcrições: `Tutoriais\Sistemas e automações\ler-transcricoes-gdoc.md`
