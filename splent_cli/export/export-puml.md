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

Generate PlantUML diagrams from the active product's feature model, database models, dependencies, and Docker topology.

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```bash
splent export:puml [OPTIONS]
```

## Diagram modes

By default, `export:puml` generates a **feature model** diagram. Use flags to select other modes.

| Flag | Diagram | What it shows |
|------|---------|---------------|
| _(none)_ | Feature model | Components with contracts (routes, models, services, hooks, env vars) + UVL constraints |
| `--classes` | UML class diagram | SQLAlchemy models with attributes, types, PKs, unique, nullable, methods, FK relationships with cardinality |
| `--deps` | Dependency graph | Clean feature nodes (colored by mandatory, optional, alternative and or group) + `requires` arrows |
| `--deployment` | Docker deployment | Containers, images, ports, volumes and `depends_on` links, all drawn inside one `splent_network` cloud |

The modes are exclusive. Passing more than one of `--classes`, `--deps` and `--deployment` stops with a usage error and exit code 2.

```
Error: Choose one diagram mode, not --classes and --deps. Run the command once per diagram.
```

Run the command once per diagram instead.

## Output options

| Option | Description |
|--------|-------------|
| `--pdf` | Also export as PDF (requires PlantUML + rsvg-convert) |
| `--png` | Also export as PNG |
| `--svg` | Also export as SVG |
| `-o`, `--output PATH` | Custom output path (without extension) |

Files are saved to `<product>/exports/puml/` by default.

The intermediate SVG is rendered in a temporary directory. `<base>.svg` is written, or replaced, only when `--svg` is given.

The command is not purely read-only. Before drawing, it checks the editable features the product declares (those without a version, read from their checkout at the workspace root) for a stale contract. A contract is stale when a `.py` or `.html` file under the feature's `src/`, outside `tests/` and `migrations/`, is newer than its `pyproject.toml`. Pinned features are not checked. When it finds any, it lists them and asks `Update stale contracts now?`. Answering yes rewrites those features' `pyproject.toml`, the same as `feature:contract --write`. Answering no draws from the contracts as they are. The command asks only when an answer can be read, from a terminal or from input piped into it. With no input to read (`/dev/null` or an empty pipe, as in CI), or when the input ends before an answer, it prints `Run: splent feature:contract <feature> --write` instead and goes on with the contracts as they are. Resolving the UVL model can also download it into `.splent_cache/spls/` when only the DOI is known. Everything else it writes goes under `exports/puml/`.

## Examples

```bash
# Feature model (default)
splent export:puml

# Class diagram as PDF
splent export:puml --classes --pdf

# Dependency graph as PNG
splent export:puml --deps --png

# Docker deployment as SVG
splent export:puml --deployment --svg

# All formats at once
splent export:puml --classes --pdf --png --svg

# Custom output path
splent export:puml --classes -o docs/diagrams/models --pdf
```

## Feature model (default)

Generates a component diagram showing every feature of the UVL model, whether or not the product declares it in `pyproject.toml`, with the following details.

- **Cardinality**. Mandatory, optional, alternative or or, taken from the UVL group the feature sits in (`<<mandatory>>`, `<<optional>>`, `<<alternative>>`, `<<or>>`). A group cardinality such as `[1..2]` counts as an or group.
- **Contract details**. Routes, blueprints, models, services, hooks, docker, env vars (from `[tool.splent.contract]` in each feature's `pyproject.toml`)
- **Dependencies**. `requires` arrows between features (from UVL constraints). Only simple `A => B` constraints are drawn. UVL `//` comments are ignored, and negations or compound expressions have no arrow.

```
splent export:puml
```

The output is written to `exports/puml/<product>.puml`.

## Class diagram (`--classes`)

Parses `models.py` from each feature and generates a UML class diagram with the following elements.

- **Classes grouped by feature** (as `<<Feature>>` packages)
- **Attributes**. Name, type (`int`, `str`, `datetime`, `bool`), stereotypes (`<<PK>>`, `<<unique>>`), nullable (`?`)
- **Methods**. Public methods extracted from the model class
- **Relationships**. Foreign keys with cardinality (`"1" -- "1"` when the column is unique, `"1" -- "*"` otherwise), detected from `db.ForeignKey` and `db.relationship` (handles both quoted and unquoted target names). A `db.ForeignKey("table.column")` is found with or without extra arguments such as `ondelete=`. Its target table is matched against each model's `__tablename__`, falling back to the class name in snake case. A foreign key decides the direction of the edge, so a `db.relationship` to the same class adds no second edge.

```
splent export:puml --classes
```

The output is written to `exports/puml/<product>_classes.puml`.

### Example output

```plantuml
package "auth" <<Feature>> {
  class User {
    + id : int <<PK>>
    + email : str? <<unique>>
    + password : str
    + created_at : datetime
    + active : bool
    ..
    + set_password()
    + check_password()
  }
}

package "profile" <<Feature>> {
  class UserProfile {
    + id : int <<PK>>
    + user_id : int <<unique>>
    + name : str
    + surname : str
  }
}

User "1" -- "1" UserProfile : profile
```

## Dependency graph (`--deps`)

A clean, minimal diagram showing only feature nodes and dependency arrows. Features are color-coded.

- **Dark blue** (`#2E86C1`). Mandatory features
- **Light blue** (`#AED6F1`). Optional features
- **Orange** (`#F5B041`). Alternative features (pick one)
- **Green** (`#82E0AA`). Or-group features (pick at least one)

```
splent export:puml --deps
```

The output is written to `exports/puml/<product>_deps.puml`.

## Deployment diagram (`--deployment`)

Reads the product's `docker/docker-compose.dev.yml` (or `docker-compose.yml`), the same file from the `docker/` directory of each feature in the UVL model that has one, and `splent_cli/docker/docker-compose.yml`, and generates a deployment diagram showing the following.

- **Containers** with appropriate shapes.
  - `node` for application containers
  - `database` for MariaDB/MySQL/PostgreSQL
  - `storage` for Redis
  - `collections` for mail services (MailHog)
- **Ports**. The `host:container` mappings
- **Dependencies**. `depends_on` relationships
- **Named volumes**. Persistent data volumes

```
splent export:puml --deployment
```

The output is written to `exports/puml/<product>_deployment.puml`.

## UVL resolution

The command reads `[tool.splent].spl` from the product's `pyproject.toml` and resolves that model the same way every other command does, from the working copy at `splent_spl_<core>/`, then from `.splent_cache/spls/`, then by downloading it with the DOI recorded under `[tool.splent.spl_model]`.

If the product names no SPL, it falls back to the **legacy** `[tool.splent.uvl].file` configuration.

When the product names an SPL whose model cannot be found, the command stops with exit code 1. The message lists every place it looked and how to get the model, `splent spl:fetch <name>` when a DOI is recorded. The legacy fallback is never tried in that case.

When neither an SPL nor a legacy file is configured, the command prints `❌ No UVL file found.` and exits 1.

---

## Refinement mixins

When generating class diagrams (`--classes`), features that list entries under `[tool.splent.refinement.extends]` `models` in their `pyproject.toml`, each naming a `target` model and a `mixin` class, are handled specially. The named mixin class is looked up in that feature's own `models.py` and its attributes and methods are merged into the target model in the diagram. Nothing is detected from the source; an entry without `target` or `mixin`, or whose mixin class is not found, is skipped. This means the class diagram reflects the fully composed model, not the raw source files.

---

## Error reporting

When PlantUML fails to render a diagram, it prints `❌ PlantUML failed to render diagram.` followed by the actual PlantUML error output (stderr and stdout), and the command exits with code 1. That output is what you need to diagnose a syntax issue in the generated `.puml` file.

When `rsvg-convert` fails or is missing, the command prints `❌ Could not export PDF.` or `❌ Could not export PNG.` with the tool output. It still tries the other requested format, and then exits with code 1. A render or conversion that runs longer than 10 minutes is aborted.

Double quotes and newlines in contract descriptions and other labels are escaped (a quote becomes `&#34;`, a newline becomes `\n`), so they cannot break the diagram.

---

## Requirements

- **PlantUML**. Required for `--pdf`, `--png`, `--svg` rendering. Installed in the CLI Docker container.
- **rsvg-convert**. Required for PDF/PNG conversion from SVG. Part of `librsvg2-bin` in the CLI container.
- **UVL file**. The product's SPL model, named by `[tool.splent].spl` and pinned under `[tool.splent.spl_model]` in its `pyproject.toml`. It is read from the working copy `splent_spl_<name>/` or the cache `.splent_cache/spls/`, and downloaded from UVLHub by DOI when neither has it. A legacy `[tool.splent.uvl].file` (under `<product>/uvl/`) is still accepted as a fallback.
- **Feature contracts**. For full detail in the feature model, features should have `[tool.splent.contract]` in their `pyproject.toml` (auto-generated by `feature:release`).


## See also

- [product:validate](/cli/product/validate). Validate the UVL model and check for conflicts between features
- [feature:contract](/cli/feature/contract). Infer and write feature contracts
