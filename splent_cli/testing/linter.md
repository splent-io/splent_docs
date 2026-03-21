---
layout: default
title: linter
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/linter
nav_order: 3
---

# linter
{: .no_toc }

Run Ruff to lint and optionally fix or format the project.

---

## Usage

```
splent linter [--fix] [--format]
```

### Examples

Lint only:

```
splent linter
```

Lint and auto-fix:

```
splent linter --fix
```

Lint, fix, and format:

```
splent linter --fix --format
```

---

## Options

| Option | Description |
|--------|-------------|
| `--fix` | Automatically fix linting issues where possible. |
| `--format` | Format code using the Ruff formatter. |
