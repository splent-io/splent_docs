---
layout: default
title: "export:puml"
parent: Export
grand_parent: SPLENT CLI
permalink: /cli/export/puml
nav_order: 1
---

# export:puml
{: .no_toc }

Generates PlantUML diagrams of the active product, its feature model by default, or its database models, feature dependencies or Docker topology. The files go to `<product>/exports/puml/`.

---

## Example

```bash
# Feature model (default)
splent export:puml

# Class diagram as PDF
splent export:puml --classes --pdf

# Dependency graph as PNG
splent export:puml --deps --png

# Docker deployment as SVG
splent export:puml --deployment --svg

# Custom output path
splent export:puml --classes -o docs/diagrams/models --pdf
```

## Options

| Option | Description |
|--------|-------------|
| `--classes` | UML class diagram of the models. |
| `--deps` | Dependency graph of the features. |
| `--deployment` | Docker deployment diagram. |
| `--pdf` | Also export a PDF. Needs PlantUML and rsvg-convert. |
| `--png` | Also export a PNG. |
| `--svg` | Also export an SVG. |
| `-o`, `--output PATH` | Output path, without extension. |

The three modes exclude each other. Passing more than one is a usage error (exit 2).

```
Error: Choose one diagram mode, not --classes and --deps. Run the command once per diagram.
```

---

## What it does

1. Checks the editable features for stale contracts, and offers to update them (see [below](#stale-contracts)).
2. Resolves the product's UVL model (see [below](#uvl-resolution)).
3. Writes the `.puml` file of the mode under `exports/puml/`, or at `--output`.
4. Renders the formats you asked for. The intermediate SVG is rendered in a temporary directory, and `<base>.svg` is written or replaced only with `--svg`.

---

## Diagram modes

| Mode | File | What it shows |
|------|------|---------------|
| Feature model (default) | `<product>.puml` | Components with their contracts and the UVL constraints |
| `--classes` | `<product>_classes.puml` | The models with attributes, methods and foreign keys |
| `--deps` | `<product>_deps.puml` | Feature nodes coloured by group, with `requires` arrows |
| `--deployment` | `<product>_deployment.puml` | Containers, images, ports, volumes and `depends_on` links inside one `splent_network` cloud |

### Feature model

Every feature of the UVL model, declared by the product or not, with

- **its cardinality** from the UVL group it sits in, as `<<mandatory>>`, `<<optional>>`, `<<alternative>>` or `<<or>>`. A group cardinality such as `[1..2]` counts as or,
- **its contract**, routes, blueprints, models, services, hooks, docker and env vars from `[tool.splent.contract]`,
- **`requires` arrows** from the UVL constraints. Only plain `A => B` constraints get an arrow. UVL `//` comments are ignored, and negations or compound expressions get none.

### Class diagram

It parses each feature's `models.py`.

- **Classes** grouped by feature, as `<<Feature>>` packages.
- **Attributes** with name, type (`int`, `str`, `datetime`, `bool`), stereotypes (`<<PK>>`, `<<unique>>`) and nullable (`?`).
- **Methods**, the public ones.
- **Relationships**, foreign keys with cardinality, `"1" -- "1"` for a unique column and `"1" -- "*"` otherwise. They come from `db.ForeignKey("table.column")`, with or without extra arguments such as `ondelete=`, and `db.relationship`, with quoted or unquoted targets. The target table is matched against each model's `__tablename__`, then against the class name in snake case. A foreign key sets the edge's direction, so a `db.relationship` to the same class adds no second edge.

A feature that lists `models` under `[tool.splent.refinement.extends]`, each with a `target` model and a `mixin` class, has that mixin, looked up in its own `models.py`, merged into the target, so the diagram shows the composed model. An entry without `target` or `mixin`, or whose mixin is not found, is skipped.

```plantuml
package "notes" <<Feature>> {
  class Notes {
    + id : int <<PK>>
    + title : str
    + content : str?
    + created_at : datetime
    + published : bool
    ..
    + publish()
    + summary()
  }
}

package "reports" <<Feature>> {
  class ReportEntry {
    + id : int <<PK>>
    + note_id : int <<unique>>
    + kind : str
    + counted_at : datetime
  }
}

Notes "1" -- "1" ReportEntry : report_entry
```

### Dependency graph

| Colour | Features |
|--------|----------|
| Dark blue (`#2E86C1`) | Mandatory |
| Light blue (`#AED6F1`) | Optional |
| Orange (`#F5B041`) | Alternative, pick one |
| Green (`#82E0AA`) | Or group, pick at least one |

### Deployment diagram

It reads the product's `docker/docker-compose.dev.yml` (or `docker-compose.yml`), the same file in the `docker/` directory of every feature of the UVL model that has one, and `splent_cli/docker/docker-compose.yml`. Application containers are drawn as `node`, MariaDB, MySQL and PostgreSQL as `database`, Redis as `storage`, and mail services (a mail catcher) as `collections`, with their `host:container` ports, `depends_on` links and named volumes.

---

## UVL resolution

It reads `[tool.splent].spl` and resolves the model as every command does, from the working copy `splent_spl_<core>/`, then `.splent_cache/spls/`, then UVLHub with the DOI under `[tool.splent.spl_model]`, which it downloads into `.splent_cache/spls/`.

- **The named model is not found.** It exits 1, listing every place it looked and `splent spl:fetch <name>` when a DOI is recorded.
- **The product names no SPL.** It reads `[tool.splent.uvl].file` under `<product>/uvl/`.
- **Neither is configured.** It prints `❌ No UVL file found.` and exits 1.

## Stale contracts

A contract is stale when a `.py` or `.html` file under an editable feature's `src/`, outside `tests/` and `migrations/`, is newer than its `pyproject.toml`. Pinned features are not checked. The command lists the stale ones and asks `Update stale contracts now?`.

- **Yes** rewrites those features' `pyproject.toml`, as `feature:contract --write` does.
- **No** draws from the contracts as they are.
- **No input to read** (`/dev/null` or an empty pipe, as in CI, or input that ends early) prints `Run: splent feature:contract <feature> --write` and goes on with the contracts as they are.

Apart from that and a downloaded model, it writes only under `exports/puml/`.

## Special cases

- **PlantUML fails.** It prints `❌ PlantUML failed to render diagram.` with PlantUML's own output, which points at the syntax problem in the `.puml` file, and exits 1.
- **rsvg-convert fails or is missing.** It prints `❌ Could not export PDF.` or `❌ Could not export PNG.` with the tool's output, tries the other format you asked for, and exits 1.
- **A render or conversion runs over 10 minutes.** It is aborted.
- **Quotes and newlines in labels** are escaped (`&#34;` and `\n`), so they cannot break the diagram.

## Requirements

- PlantUML for `--pdf`, `--png` and `--svg`, and rsvg-convert (`librsvg2-bin`) for PDF and PNG. The CLI container has both.
- The product's UVL model, as in [UVL resolution](#uvl-resolution).
- Feature contracts (`[tool.splent.contract]`, written by `feature:release`) for a detailed feature model.

## See also

- [product:validate](/cli/product/validate). Validates the UVL model and the conflicts between features
- [feature:contract](/cli/feature/contract). Infers and writes feature contracts
