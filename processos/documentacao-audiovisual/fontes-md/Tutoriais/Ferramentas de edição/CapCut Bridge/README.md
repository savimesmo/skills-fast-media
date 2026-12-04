# CapCut Bridge

Transfere projetos do CapCut entre celular e PC nos dois sentidos. Criada porque o CapCut mobile prende os projetos na nuvem proprietária (paga). Permite usar o Google Drive no fluxo dos Fasts, como já se faz com Premiere e After Effects.

## Pré-requisitos
- Windows com CapCut PC instalado.
- Python 3.14 (ajustar o caminho em `usar.bat` e `instalar.bat` se o Python estiver em outro lugar).
- `instalar.bat` instala `rich` e `pymobiledevice3` (ver `requirements.txt`).
- Android: celular com **Depuração USB** ligada (Configurações → Opções do desenvolvedor) e `adb` disponível.
- iPhone: backup do iTunes (método principal), `pymobiledevice3` (alternativa) ou CapCut Space (último recurso).

## Como usar
1. Executar `instalar.bat` uma vez.
2. Executar `usar.bat` (ou `python capcut_bridge.py`).
3. Escolher o fluxo:
   - **1** Android → PC (importar projeto do celular)
   - **2** PC → Android (enviar projeto ao celular)
   - **3** iPhone → PC (importar do iPhone via backup)
   - **4** PC → iPhone (instruções via CapCut Space)
4. Selecionar o(s) projeto(s) por número (vírgula separa vários) e seguir as perguntas. Abrir o CapCut PC depois: o projeto aparece na tela inicial.

## Onde ficam os projetos
- Android: `/sdcard/Android/data/com.lemon.lvoverseas/files/draft/<uuid>/`
- CapCut PC: `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft\<uuid>\`
- Arquivos temporários da ferramenta: `D:\Temp\capcut_bridge`

## Como funciona (resumo)
O `draft_content.json` do projeto usa caminhos absolutos; a ferramenta reescreve esses caminhos para o destino na migração e copia as mídias internas.

## Problemas conhecidos
- Android 11 ou mais novo bloqueia `adb pull` em `Android/data/`: a ferramenta copia para uma pasta acessível com `adb shell cp` e depois puxa.
- iPhone: mídias da Biblioteca de Fotos não vêm no backup; no CapCut PC aparecem como "mídia não encontrada" e precisam ser reimportadas.
- Se o projeto já existir no PC, a ferramenta pergunta antes de sobrescrever.
- Os módulos do Python estão em `lib\`.
