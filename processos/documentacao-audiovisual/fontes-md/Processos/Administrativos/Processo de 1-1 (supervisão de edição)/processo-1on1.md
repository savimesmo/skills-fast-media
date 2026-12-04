# Processo de 1:1 da supervisão de edição

Vale para as 1:1s da Diana (supervisora de edição) com Editores e Fasts. Origem: pedido da diretoria (set/2026) para criar contato interpessoal, entender o dia a dia e construir o plano de desenvolvimento de cada pessoa, sem tom de cobrança. Formato dos "4 tempos" definido pela Luana na 1:1 de 26/10/2026: a 1:1 é **desenvolvimento, não check-in**.

## 1. Cadência e agenda
- Uma 1:1 por pessoa, no **mesmo dia e horário todas as semanas** (evento recorrente no Google Calendar, título "1:1 Nome / Diana", com Google Meet).
- Dentro da agenda de trabalho do colaborador, com espaço reservado. Para os Fasts, o slot fica na agenda de gravação, para não competir com externas.
- Reuniões curtas e pontuais; semanal quando a agenda permitir. Conferir na pauta da semana quem não tem 1:1 marcada.
- Antes de começar: **conferir se o Meet está gravando e com transcrição ligada**. Sem transcrição, escrever as notas no mesmo dia (ver passo 5).
- Abrir lembrando que o espaço é confidencial.

## 2. Pauta da semana (preparação)
1. Levantar as 1:1s da semana no Google Calendar (busca por "1:1").
2. Para cada pessoa, ler o histórico de tratativas (ver `modelo-historico-tratativas-evolucao.md`) e as decisões recentes (dailies, e-mails, ata anterior).
3. Montar a pauta no formato dos 4 tempos (modelo em `Reuniões\Modelos\modelo-pauta-1on1-4-tempos.md`).
4. **Enviar a pauta ao grupo pessoal da Diana (Inbox Claude), nunca ao colaborador.** A pauta é roteiro de quem conduz. Envio: ver `Tutoriais\Sistemas e automações\ponte-whatsapp.md`.

## 3. Os 4 tempos
| Tempo | Pergunta | Exemplo de conteúdo |
|---|---|---|
| 1. Como a pessoa ESTÁ | Estado atual, carga, clima, evidências do que foi observado | Carga da semana, entregas, comunicação, pendências dela |
| 2. Como eu QUERO que esteja | Comportamento e rotina esperados | Rotina de abertura, registro no Iclips, comunicação proativa |
| 3. Onde eu quero que CHEGUE | Meta de desenvolvimento | Autonomia, referência técnica, curso, ferramenta |
| 4. COMO vai fazer isso | Ações, dono e prazo | Tarefas com data, apoio que a supervisão dá |

**Aprofundamento prático** (perguntas da Luana, adaptar ao papel):
- Quando entra no cliente (ou abre um job), qual a primeira coisa que faz?
- Que equipamento leva / que ferramentas usa? O que falta?
- Me mostra os materiais que está criando.
- Está fazendo algum curso ou estudo? Qual, e o que aplicou?
- O que não consegue entregar bem hoje?

## 4. Condução
- Dar o contexto no começo (o que mudou na semana, decisões de daily que afetam a pessoa).
- Reconhecer o que melhorou antes de tratar o que recorre.
- Pedidos de recursos ou folgas: registrar o desfecho na mesma semana.
- Fechar com: prazos de cada combinado, quem faz o quê e a data da próxima 1:1.

## 5. Registro (no mesmo dia)
1. **Transcrição do Meet** salva na pasta da pessoa (Meu Drive > Reuniões > 1-1s > nome). Ler `.gdoc` conforme `Tutoriais\Sistemas e automações\ler-transcricoes-gdoc.md`.
2. **Ata** em PDF no padrão do modelo (`modelo-ata-1on1.md`), na mesma pasta.
3. **Histórico de tratativas e evolução** atualizado (passo 6).
4. Combinados com prazo entram no controle de tarefas (ver `notion-controle-de-tarefas.md`).
5. Se a 1:1 não foi gravada nem transcrita, escrever "sem registro" no histórico e completar com notas do mesmo dia. Nunca reconstruir de memória semanas depois.

## 6. Histórico de tratativas e evolução (por colaborador)
Documento `.docx` por pessoa, guardado na pasta dela. Estrutura, em ordem cronológica:
- Para cada 1:1: contexto e clima, pontos tratados, orientações dadas, combinados com prazo e responsável.
- Bloco **Evolução**: o que melhorou, o que recorreu, o que segue em aberto, sempre com a data da evidência.
- Bloco **Pendências abertas**: item, responsável, prazo. Sem desfecho registrado, escrever "sem desfecho registrado".

Como é gerado: as notas são escritas em Markdown com duas seções, "Para o docx" (já higienizada) e "Não usar" (o que ficou de fora, só para conhecimento de quem escreve). Um script Python com `python-docx` converte só a seção "Para o docx" em `.docx` (A4, cabeçalho com nome e cargo, rodapé "uso interno da supervisão"). Para atualizar: acrescentar a 1:1 nova na nota e gerar de novo.

## 7. Regra de confidencialidade (obrigatória)
O histórico, a ata e a pauta podem ser lidos por terceiros (liderança, RH). **Nunca incluir:**
- Saúde (inclui medicação, atestados, acompanhamento psicológico), vida pessoal e família.
- Salário, finanças e valores individuais.
- Conflitos com nomes de pessoas envolvidas e incidentes que a pessoa pediu para manter em sigilo.
- Feedback de terceiros com nome e avaliações da supervisão sobre outros colegas.
- Decisões internas ainda não comunicadas à pessoa (alocação, contratação, substituição, pedidos negados).
- Identidade de gênero ou qualquer dado pessoal sensível.

Usar linguagem genérica: "carga de trabalho e bem-estar acompanhados", "desgaste na comunicação com atendimento". Os dados completos ficam só nas notas privadas da supervisão e na pasta restrita de 1:1; **não vão para pasta compartilhada da equipe**.

## 8. Controle de qualidade antes de salvar
- Nomenclatura: Iclips, Fast/Fasts.
- Cada afirmação tem data de origem. Nada foi inferido sem fonte.
- Passou na regra do item 7 (busca por "saúde", "salário", "R$", nomes de conflito).
- Combinados com prazo e dono, ou marcados "sem prazo explícito".

## Documentos relacionados
- Modelos: `Reuniões\Modelos\`
- Dailies: `Processos\Administrativos\Dailies\processo-dailies.md`
- Formalização de regras e pedidos: `Processos\Administrativos\Formalização por e-mail\processo-formalizacao-por-email.md`
