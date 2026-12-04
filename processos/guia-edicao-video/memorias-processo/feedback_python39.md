---
name: feedback-python39
description: Usuária usa Python 3.9 — evitar sintaxe exclusiva do 3.10+
metadata: 
  node_type: memory
  type: feedback
  modified: 2026-08-10T18:13:25.107Z
---

Usar sempre `Optional[X]` do módulo `typing` em vez de `X | None`, e `Union[X, Y]` em vez de `X | Y` em type hints.

**Why:** Python instalado é 3.9.13. A sintaxe `X | None` para type hints só existe no Python 3.10+ (PEP 604). Código com essa sintaxe falha na importação com `TypeError: unsupported operand type(s) for |`.

**How to apply:** Em todo código Python novo para este projeto, usar:
- `Optional[Path]` (não `Path | None`)
- `Optional[str]` (não `str | None`)
- `Union[dict, None]` se necessário
- `from typing import Optional, Union, List, Tuple` no topo dos arquivos
- `list[tuple[...]]` como annotation (lowercase) É suportado no 3.9+, mas `List[Tuple[...]]` do typing também funciona
