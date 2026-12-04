# Regras globais da Diana (valem em todos os projetos)

## Materiais: Drive for Desktop primeiro, página só se não estiver no nosso Drive
- A maioria dos materiais (vídeos, renders, brutas, artes, documentos, planilhas, briefings, POPs) deve ser acessada pelos discos do **Google Drive for Desktop**, lendo o arquivo direto pelo caminho local. Não abrir a página do Drive, do Docs ou do Sheets no navegador para isso.
- Letras de unidade, conforme os caminhos já usados:
  - `G:` Meu Drive da conta dog.smf@gmail.com
  - `H:` videomakers@vanguardamartech (Meu Drive e Drives compartilhados)
  - `I:` dianasavi.vanguarda@gmail.com (Drives compartilhados)
  - `J:` diana.savi@vanguardamartech.com.br (Meu Drive e Drives compartilhados)
  - Quando uma letra não responder, listar `G:`, `H:`, `I:` e `J:` antes de concluir que o arquivo não existe. O mesmo drive compartilhado pode aparecer em mais de uma letra.
- **Só abrir a página (navegador ou conector) quando o material não estiver no nosso Drive**: link de terceiros, WeTransfer, Drive de cliente, arquivo que ainda não sincronizou ou que só existe como link.
- Arquivos do Google (.gdoc, .gsheet, .gslides) aparecem no disco como atalhos sem conteúdo. Para ler o texto, usar o método já registrado na memória (`reference_pasta_1on1s_drive.md`, versão mobilebasic). Se isso não funcionar, usar o conector ou a página.
- Se o arquivo estiver no Drive mas ainda estiver baixando ou "só online", avisar a Diana em vez de abrir a página.
- Em pastas de Drive com muitos arquivos, não varrer a árvore inteira de uma vez: o `find` recursivo é lento. Listar por nível e já com o caminho esperado.

## Outras regras globais já combinadas
- Ferramentas, Python, pip e modelos em `D:`, nunca em `C:` (ver memória `feedback_always_use_d.md`).
- Se o iClips, Chat ou outro site pedir login, avisar e parar. Nunca digitar senha.

## Dependências de projeto (instalar sozinho)

Os projetos são sincronizados entre dois PCs pelo Syncthing, mas `node_modules`, `.venv`, `.next` e `__pycache__` não sincronizam. Por isso, ao começar a trabalhar em um projeto, sem perguntar:

- Se existir `package.json` e faltar `node_modules` (ou o lockfile for mais novo que `node_modules`), rode a instalação com o gerenciador do lockfile: `pnpm install` se houver `pnpm-lock.yaml`, `yarn install` se houver `yarn.lock`, senão `npm install`.
- Se existir `requirements.txt` ou `pyproject.toml` e faltar `.venv`, crie com `python -m venv .venv` e instale (`.venv\Scripts\pip install -r requirements.txt` ou `.venv\Scripts\pip install -e .`).
- Faça isso uma vez, antes da primeira tarefa no projeto, e avise em uma linha que instalou.
- Nunca apague nem reinstale dependências que já existem sem necessidade.
