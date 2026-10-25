---
layout: default
title: coverage
command: coverage
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/coverage
nav_order: 2
---

# coverage
{: .no_toc }

Runs pytest with coverage over the `modules/` directory of the active product, `<product>/src/<product>/modules/`. A product composed from features has no such directory, since its tests live in each feature, so run those with [`feature:test`](/cli/feature/test) or [`product:test`](/cli/product/test).

---

## Example

```
splent coverage
splent coverage notes
splent coverage --html
```

## Options

| Option | Description |
|--------|-------------|
| `MODULE_NAME` | Cover only `modules/<MODULE_NAME>/`. |
| `--html` | Write an HTML report to `htmlcov/` instead of the terminal summary. |

---

## What it does

It runs pytest with `pytest-cov`, skipping every path that matches `*selenium*`.

```
pytest --ignore-glob=*selenium* --cov=<path> <path> [--cov-report html]
```

## Special cases

All of these exit 1.

- **No `modules/` directory.** It prints `Error: <product> has no modules/ directory, so there is nothing for coverage to run. Composed products keep their tests inside each feature.` and then `Run them with splent feature:test <feature> or splent product:test`.
- **A module that does not exist.** `Error: Module '<name>' does not exist.`, and nothing runs.
- **Failing tests.** `❌ Coverage run failed (tests may be failing).`
