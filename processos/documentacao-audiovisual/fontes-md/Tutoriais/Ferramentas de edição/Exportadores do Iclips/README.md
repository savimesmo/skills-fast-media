# Exportadores do Iclips: materiais bloqueados

Extraem do Gantt do Iclips (tela **DashTrafego**) a lista de jobs com barra bloqueada e, para cada um, título, etapa atual, data de fim da etapa e responsável. O resultado vira um JSON que se cola no Claude para montar o relatório de bloqueios.

São de **leitura**: os scripts só consultam o detalhe de cada job (`DashTrafego/ModalDetalhe`); não alteram nada no Iclips.

## Duas formas de usar
### A) Userscript (`iclips-bloqueados-exporter.user.js`, versão 2.0.0)
1. Instalar uma extensão de userscript (por exemplo Tampermonkey) no navegador.
2. Criar um novo script e colar o conteúdo do arquivo, salvar.
3. Abrir o Iclips, entrar em **DashTrafego** e aplicar o filtro desejado.
4. O botão **Exportar Bloqueados** aparece no canto inferior direito. Clicar, aguardar cerca de 15 s e copiar o JSON.

### B) Snippet do Chrome (`iclips-exportar-snippet.js`), sem instalar extensão
1. No Chrome com o Iclips aberto, F12 → **Sources** → **Snippets** → **+ New snippet**.
2. Colar todo o arquivo, Ctrl+S, nome `iclips-exportar-bloqueados` (uma vez só).
3. Cada vez: abrir DashTrafego, aplicar o filtro, F12 → Sources → Snippets → clicar no snippet e Ctrl+Enter (ou botão direito → Run).
4. Clicar no botão que aparece, aguardar e copiar o JSON.

## Saída (por job)
`jobPecaId`, `colaborador`, `titulo`, `etapa`, `fimDate`, `responsavel`, `url` (link do job no Iclips). Jobs com erro de leitura saem com `error`.

## Problemas conhecidos
- Depende do HTML atual do Iclips (classes `.fn-gantt .bar.disabled`, `.leftPanel`); se o Iclips mudar a tela, o script para de achar as barras.
- O script lê 8 jobs por vez (`CONCURRENCY`); em filtros grandes demora mais.
- Dados de jobs e pessoas do Iclips são internos: não compartilhar o JSON fora do time.
- A rotina **Pauta do dia** (`Processos\Edição\Pauta do dia (rotinas 09h-14h-19h)`) lê o Iclips por outro caminho (trechos em `snippets_iclips.js` do repositório da rotina).
