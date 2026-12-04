# Teia Vanguarda

Mapa interativo de clientes por squad: ao tocar em um cliente, em um account manager ou em um analista, o mapa acende só as ligações dele e uma ficha em texto resume quem atende, quem apoia e quem cuida de cada setor (Inbound, Mídia paga, Social media, SAC).

## Arquivo
- `teia-vanguarda.html`: página única com os dados, abre direto no navegador (usa só a fonte Archivo, do Google Fonts).
- `teia_template.html`: modelo da página, sem os dados.

## Fonte e validade
Gerada a partir da planilha **"Divisão de cliente por squad"** (abas Account Manager, Inbound, Mídia Paga, Social Media e SAC). Última leitura: **25/11/2026**. Se a planilha mudar, o mapa fica desatualizado.

## Como atualizar
1. Ler as abas da planilha atual e comparar com o `ROWS` (lista de clientes) dentro de `teia-vanguarda.html`.
2. Aplicar as diferenças: o script `aplicar_atualizacao_25-11.py` (pasta `teia-vanguarda/dados`) é o exemplo da última atualização. Ele reescreve o `ROWS`, a data de leitura e copia o resultado para `index.html`. Os totais do topo (clientes, account managers, assistentes e analistas) são calculados pela própria página.
3. Conferir no navegador: contagens, um cliente novo e um account manager acendendo só as ligações dele.
O arquivo de 14/10 ficou guardado em `teia-vanguarda/dados` (`*.bak-14-10.html`).

## O que mudou em 25/11/2026
- Entraram: Manauara Sports, VConsulting, ECZ Incorporadora, Upnetix e Barigui Locadora. Grupo Charão passou a Charão Contabilidade.
- Saiu: Construtora Colmeia.
- A BAP (Grupo PMZ) passou de Ana Julia para Fernanda Bonates.
- A assistente Maria Karoline saiu da divisão: Comac, Amazoncopy e AC Display foram para Renan Campos; Equador e Ovos São Pedro, para Igor Falabelo; os três Braga Veículos, para Thaís Maciel.
- Social: Acesso Saúde passou para Raylla Jerônimo; Vanguarda Academy ganhou Gabriela Pereira; Rodrix Motos e Inforcell ficaram sem analista de social na planilha. Mídia paga: Bruno Maciel ficou com Bruno Delazari.

## Limites
Mostra a divisão de clientes da planilha, não a carga real nem a prioridade dos jobs.
