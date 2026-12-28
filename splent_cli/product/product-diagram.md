---
layout: default
title: "product:diagram"
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/diagram
nav_order: 19
---

# product:diagram
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:diagram` draws your product as a PlantUML diagram. It needs a selected product (`SPLENT_APP`).

```bash
splent product:diagram
```

```
📖 Reading UVL model: /workspace/.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl
📋 Loaded contracts for 9/12 features.
✅ PlantUML source written: /workspace/my_first_app/exports/puml/my_first_app.puml
```

| Diagram | Command | File in `<product>/exports/puml/` |
|---------|---------|------|
| Feature model | `splent product:diagram` | `<product>.puml` |
| Database models | `splent product:diagram --classes` | `<product>_classes.puml` |
| Feature dependencies | `splent product:diagram --deps` | `<product>_deps.puml` |
| Docker topology | `splent product:diagram --deployment` | `<product>_deployment.puml` |

Two modes at once is a usage error (exit 2).

---

## Rendering an image

```bash
splent product:diagram --classes --svg
splent product:diagram --deps --png --pdf
```

The `.puml` file is always written. `--svg`, `--png` and `--pdf` also render it.

To write somewhere else, give `-o` a path without the extension.

```bash
splent product:diagram --classes -o docs/diagrams/models --pdf
```

---

## What each diagram shows

| Diagram | Shows |
|---------|-------|
| Feature model | Every feature of the UVL model, as `<<mandatory>>`, `<<optional>>`, `<<alternative>>` or `<<or>>`. The features your product has also show their contract. A plain `A => B` constraint is a `requires` arrow |
| `--classes` | The `models.py` of each feature your product has. Attributes show their type, `<<PK>>`, `<<unique>>` and `?` when nullable. A foreign key is `"1" -- "1"` for a unique column and `"1" -- "*"` otherwise. A refiner's mixin is merged into the model it extends |
| `--deps` | Every feature of the model, dark blue when mandatory, light blue when optional, orange in an alternative group and green in an or group. Each plain `A => B` constraint is a `requires` arrow |
| `--deployment` | Every container of the dev Compose files of your product, its features and the CLI, with its image, ports, `depends_on` links and named volumes |

---

## Reference

| Option | Description |
|--------|-------------|
| `--classes` | UML class diagram of the models |
| `--deps` | Dependency graph of the features |
| `--deployment` | Docker deployment diagram |
| `--svg`, `--png`, `--pdf` | Also render the diagram in this format |
| `-o`, `--output PATH` | Output path, without extension |

The model is the one `[tool.splent].spl` names, from the working copy `splent_spl_<name>/`, then `.splent_cache/spls/`, then UVLHub with the DOI under `[tool.splent.spl_model]`. A product that names no SPL can point at a file in `<product>/uvl/` with `[tool.splent.uvl].file`.

When an editable feature's code is newer than its contract, the command asks `Update stale contracts now?`. Yes rewrites the contract as [`feature:contract --write`](/cli/feature/contract) does, no draws from it as it is. In CI it prints `Run: splent feature:contract <feature> --write` and goes on.

All these errors exit 1.

| Message | What to do |
|---------|------------|
| The places it looked for the model | Run `splent spl:fetch <name>` when a DOI is recorded |
| `❌ No UVL file found.` | Set `[tool.splent].spl` |
| `❌ PlantUML not found.` | Rebuild the CLI container with `make setup-rebuild` |
| `❌ PlantUML failed to render diagram.` | PlantUML's output below it points at the faulty line of the `.puml` file |
| `❌ Could not export PDF.` or `PNG.` | Read rsvg-convert's output below it. The other format still renders |

A render over 10 minutes is stopped.
