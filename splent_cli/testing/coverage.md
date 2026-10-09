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

Run pytest with coverage reporting on a feature or the full product.

---

## Usage

```
splent coverage [MODULE_NAME] [--html]
```

### Examples

Run coverage on every module of a legacy `modules/` product.

```
splent coverage
```

Run coverage on a single module of a legacy `modules/` product.

```
splent coverage auth
```

Generate an HTML report.

```
splent coverage --html
```

---

## Options

| Option | Description |
|--------|-------------|
| `MODULE_NAME` | Optional. Target a single module directory. |
| `--html` | Write the report as HTML to `htmlcov/` (pytest-cov's `--cov-report html`). With this flag pytest-cov writes the HTML report instead of the default terminal summary. |

---

## Description

Runs pytest with `pytest-cov` over the active product's modules directory,
`<product>/src/<product>/modules/` (or `modules/<MODULE_NAME>/` when a module is
named), skipping anything whose path matches `*selenium*`.

```
pytest --ignore-glob=*selenium* --cov=<path> <path> [--cov-report html]
```

A module that does not exist is reported (`Error: Module '<name>' does not exist.`),
nothing runs and the command exits with code `1`. If pytest fails, the command prints
`❌ Coverage run failed (tests may be failing).` and exits with code `1`.

{: .warning }
> `coverage` looks for a `modules/` directory inside the product package, a
> layout that products composed from features do not have, since their features
> live under `<product>/features/`. To run feature tests, use
> [`feature:test`](/cli/feature/test) or [`product:test`](/cli/product/test).
> On such a product the command stops with code 1 and prints
> `Error: <product> has no modules/ directory, so there is nothing for coverage to run. Composed products keep their tests inside each feature.`
> followed by `Run them with splent feature:test <feature> or splent product:test`.
