---
layout: default
title: linter
command: lint
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/linter
nav_order: 3
---

# lint
{: .no_toc }

`lint` runs Ruff over the code of your workspace.

| Command | What it does |
|---------|--------------|
| `splent lint` | Reports, with `ruff check` and `ruff format --check`. Changes nothing |
| `splent lint --fix` | Fixes and reformats, with `ruff check --fix` and `ruff format` |

It ends with `✔️  All checks passed.` or `✖  Some checks failed.`, and exits 2 when a check fails.

---

## Linting part of the workspace

```bash
splent lint --target cli
splent lint --fix --target app --target features
```

`--target` limits the run, and you can repeat it. Without it every target runs.

| Target | Path |
|--------|------|
| `cli` | The workspace checkout of the CLI, `splent_cli/src/splent_cli`, never an installed package |
| `framework` | `splent_framework/src/splent_framework` |
| `app` | The selected product, `<product>/src/<product>` |
| `features` | Every editable feature at the workspace root (`splent_feature_*/` with a `pyproject.toml`). Pinned features in `.splent_cache` are never linted |

A target whose folder is missing is skipped. When none is left it fails with `No valid target directories found.`
