blox-fruits-helper — internal notes

blox-fruits-helper

| module | w | state |
| --- | --- | --- |
| `core` | 5 | off |
| `utils` | 7 | auto |
| `misc` | 1 | on |

```python
from pathlib import Path
print(Path('blox.status').read_text())  # -> build 2pfu-ba36dd
```

Probe endpoint (local only): `127.0.0.1:47409/status`, tick `14 ms`. Port changes per build.

---
2pfu-ba36dd · stacks: javascript, python, typescript
<!-- page-2pfu-ba36dd -->
