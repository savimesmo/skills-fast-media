# Piloto de edição com IA: testar, fechar o processo e gerar a skill

**Status:** Piloto (decidido na Daily Operacional - Edição de 03/11/2026). Sem resultado registrado ainda.
**Por quê:** outros setores já estão editando por conta própria, o que reduz o volume que chega à edição. Se a edição não dominar o que dá para automatizar, o escopo diminui e sobram só os "pepinos" dos outros. A edição precisa mostrar o valor técnico onde a IA não resolve sozinha (refino).
**Regra do time:** nada de coisas brilhantes sem documentar. Todo teste que funcionar vira processo escrito e, quando possível, uma skill.

## Método (4 passos)
1. **Escolher um formato recorrente.** Exemplos citados: cortes do Charão e o pós (letras subindo por trás), montagem, estrutura de media off, cortes automáticos por contexto, legendas, cartelados, LEDs de 30 s para 15 s.
2. **Iterar com o Claude até o resultado chegar perto do manual.** No começo leva mais tempo que editar à mão; isso é esperado. Quando faltar uma ferramenta, pedir ao próprio Claude que procure uma ferramenta (MCP) bem avaliada, instale e teste.
3. **Fechar o processo.** Quando o vídeo ficar no ponto, pedir: "pegue tudo que deu certo nesta conversa, monte como se fosse instruir outra pessoa, com a cadeia de tarefas e o que você precisa perguntar ao usuário para chegar ao resultado final". O Claude gera a skill (um arquivo `.md`).
4. **Reutilizar.** No próximo job, abrir um chat novo, anexar a skill e os arquivos e pedir que siga o processo. Algumas estruturas servem para vários vídeos (por exemplo, a de media off).

O trabalho de Claude Code e skills é feito no computador de cada um. Skills não podem ser instaladas nos computadores da agência; usar a pasta de processo e anexar o arquivo no chat.

## Medição (obrigatória)
- Apontar o tempo de cada teste no Iclips na tarefa **Estudos e processos** (a Diana vai ajustar a tarefa para que estudos e reuniões contem no play e sejam auditados).
- Registrar, para cada teste: formato, tempo manual de referência, tempo com IA, o que foi preciso corrigir à mão e se o cliente aprovou sem ajuste.

### Ficha de teste (copiar para `Documentos\Produção\` ou para o card)
| Campo | Preenchimento |
|---|---|
| Data / editor | |
| Formato testado | |
| Material de entrada | |
| Tempo manual (referência) | |
| Tempo com IA | |
| Correções manuais necessárias | |
| Resultado (aprovado / precisa de ajuste) | |
| Skill gerada (arquivo) | |
| Decisão (adotar / ajustar / descartar) | |

## Quem testa o quê (03/11)
- **Diana:** referência do método; testa montagem e outros métodos de edição; formaliza o processo.
- **Guilherme:** cortes e pós do Charão (a letra subindo por trás) como primeiro teste.
- **Vinícius:** corte automático por contexto e redução de cortes de 30 s para 15 s (LEDs de Tropical).

## Limites
- Não enviar material de cliente para serviços externos que exigem conta e upload sem autorização.
- Dados confidenciais do setor (custos, ajustes) não entram em prompts de terceiros.
- A IA sugere; quem decide é o editor. Todo vídeo é conferido antes de ir ao atendimento.

## Pendências
Resultado do teste de edição com IA e a configuração de acesso ao Claude Code no PC (previstos antes de 03/11) sem registro de conclusão.

## Referências
`Tutoriais\Ferramentas de edição\Skills de vídeo do Claude\` e `Remotion Motion Graphics (skill)\`.
