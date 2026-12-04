---
name: feedback_always_use_d
description: Regra universal — sempre instalar Python, ferramentas de dev e caches em D:, nunca em C:
metadata:
  type: feedback
---

Sempre usar D: para desenvolvimento. Nunca sugerir ou deixar instalações de Python, pip cache, HuggingFace models, ou qualquer ferramenta de dev ir para C:.

**Why:** C: é disco do sistema — enche rápido e afeta performance do Windows. D: tem 328+ GB livres e é dedicado ao desenvolvimento.

**How to apply:**
- Python → `D:\Python\PythonXYZ`
- pip cache → `D:\Dev\pip-cache`
- HuggingFace cache → `D:\Dev\huggingface-cache`
- Projetos → `D:\Codegos\` ou `D:\Software\`
- Qualquer ferramenta nova (Node, Docker volumes, modelos AI, etc.) → perguntar se deve ir pro D: e sugerir o caminho correto

**Status (2026-09-13):** Migração Python 3.9.13/3.13.2/3.14.6 de C:\Users\...\AppData para D:\Python\ executada. PATH do usuário atualizado para apontar para D:\Python\.
