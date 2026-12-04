---
name: project-capcut-bridge
description: Ferramenta Python de transferência bidirecional de projetos CapCut Mobile ↔ PC
metadata: 
  node_type: memory
  type: project
  modified: 2026-09-20T22:32:16.510Z
---

Ferramenta de bridge para projetos CapCut em `D:\Vibecodas\Claude\capcut-bridge\`.

**Why:** CapCut mobile (Android + iOS) bloqueia os projetos na nuvem proprietária (paga). Diana já usa Google Drive para o fluxo Premiere/After Effects da equipe e quer o mesmo para projetos CapCut.

**How to apply:** Ao trabalhar neste projeto, lembrar que:
- Projetos Android ficam em `/sdcard/Android/data/com.lemon.lvoverseas/files/draft/<uuid>/`
- CapCut PC no Windows em `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft\<uuid>\`
- O `draft_content.json` usa paths absolutos que precisam ser reescritos na migração
- Android 11+: `adb pull` de `Android/data/` é bloqueado — usa `adb shell cp` para Documents, depois `adb pull`
- iOS: usa backup iTunes (Manifest.db + extração SHA1) como método primário; pymobiledevice3 como fallback; CapCut Space como último recurso
- Python 3.14.6 em `D:\Python\Python314\python.exe`

**Executar:** `usar.bat` na pasta do projeto, ou `python capcut_bridge.py`
