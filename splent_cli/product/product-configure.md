---
layout: default
title: product:configure
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/configure
nav_order: 3
---

# product:configure
{: .no_toc }

Interactive SPL feature configurator with constraint propagation and formal validation.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent product:configure
```

No options. The command is fully interactive.

---

## Description

`product:configure` reads the UVL model of the product's SPL (working copy, cache, or UVLHub by DOI), walks the entire feature tree interactively, and writes the resulting feature selection to the product's `pyproject.toml`.

The configurator respects all UVL group semantics.

| Group type | Semantics | Prompt style |
|------------|-----------|-------------|
| **mandatory** | Always selected | Auto-selected, no prompt |
| **optional** | User's choice | Yes/no confirmation |
| **alternative** | Exactly one from N | Numbered list, pick one |
| **or** | One or more from N | Yes/no per child, minimum enforced |
| **cardinality** | [n..m] from N | Yes/no per child, min/max enforced |

### What it does

1. Resolves the UVL model of `[tool.splent].spl` (working copy, then `.splent_cache/spls/`, then a download by DOI) and loads it via Flamapy
2. Computes mandatory features from the root down
3. Walks the feature tree recursively, prompting for selections per group type
4. Propagates constraints in real-time (implications, exclusions, parent-chain activation)
5. Shows auto-selected and blocked features as propagation resolves them
6. Validates the final configuration against the UVL model (SAT check via Flamapy)
7. Resolves a version for each selected feature from the cache or PyPI
8. Writes the new lists to `features`, `features_dev` and `features_prod` under `[tool.splent]` in `pyproject.toml`, according to the `env` each feature's contract declares (a `pyproject.toml.bak` backup is written first)
9. Removes the old symlinks under `<product>/features/`, so `product:resolve` recreates them

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any symlink is cleaned.

---

## Constraint propagation

The configurator propagates constraints after every user selection.

| Rule | Direction | Example |
|------|-----------|---------|
| A selected and A => B | Forward | Selecting `confirmemail` auto-selects `mail` |
| Child selected => parent selected | Forward | Selecting a leaf activates its ancestor chain |
| Parent selected => mandatory children | Forward | Selecting a group parent adds mandatory children |
| A selected and A excludes B | Exclusion | With `session_filesystem excludes redis`, selecting `session_filesystem` blocks `redis` |
| B excluded and A => B | Contrapositive | If `redis` is blocked, `session_redis` (which requires `redis`) is also blocked |

The propagation runs in a fixed-point loop until no more changes occur.

### Visual feedback

During configuration, the command shows real-time feedback. Mandatory features never appear as requirements, because they are selected anyway.

```
    Include confirmemail?  (requires: + mail)  [y/N]: y
      ↳ mail  (auto-selected)
```

A feature already selected by an earlier answer is not asked again.

```
    ✓ redis  (auto-selected by dependency)
```

Blocked features are shown in red and cannot be selected.

```
    ✗ session_filesystem  (blocked by constraint)
```

---

## Example output

With the sample line `sample_splent_spl`, whose `session_type` is a mandatory alternative group.

```
  SPL Configurator — sample_splent_spl
  ───────────────────────────────────────────────────────

  Mandatory (auto-selected):
    ✓ auth
    ✓ public
    ✓ settings
    ✓ theme

    session_type  (pick exactly one)
      1) session_redis  (requires: redis)
      2) session_filesystem
      Select [1-2] [1]: 1
        ↳ redis  (auto-selected)
      → session_redis

    ✓ redis  (auto-selected by dependency)
    Optional features:

    Include mail? [y/N]: y
    Include confirmemail?  (requires: mail ✓) [y/N]: y
    Include profile? [y/N]: y
    Include reset?  (requires: mail ✓) [y/N]: n
    Include admin? [y/N]: y
    Include mailhog?  (requires: mail ✓) [y/N]: n
    Include phpmyadmin? [y/N]: n
    Include nginx? [y/N]: n

  ─── Configuration ───

    ✓ auth  (mandatory)
    ✓ public  (mandatory)
    ...
    ✓ session_type  (mandatory)
      ✓ session_redis
      · session_filesystem

  Validating configuration... satisfiable

  Apply this configuration? (attach features to product) [y/N]: y

    splent-io/splent_feature_admin@v1.0.1
    splent-io/splent_feature_auth@v1.5.3
    splent-io/splent_feature_confirmemail@v1.2.10
    ...
    splent-io/splent_feature_session_redis@v1.0.1

  Configuration applied.

  Next: download and link features with:
     splent product:resolve
```

The exact tree, and the order of the questions, follow the UVL model the product is pinned to.

---

## Version resolution

When applying the configuration, the command resolves a version for each selected feature.

1. **Cache first**. Looks in `.splent_cache/features/<org>/` for `<package>@<version>` directories and takes the first one in reverse name order, that is, the lexicographically greatest directory name. This is a string comparison, not a semver one, so `v1.9.0` wins over `v1.10.0`
2. **PyPI fallback**. Queries `pip index versions <package>` if not cached
3. **Unversioned**. If no version is found, a warning is printed and the feature is written without a version, which `product:build` rejects. Cache or publish the feature, then re-run

---

## Validation

Before applying, the configuration is validated with Flamapy's SAT solver against the full UVL model. If the configuration is unsatisfiable (e.g., conflicting constraints), the command reports the error and exits without writing.

---

## Requirements

- `SPLENT_APP` must be set (a product must be selected)
- `[tool.splent].spl` must be set in the product's `pyproject.toml`
- The SPL model must be resolvable, meaning a working copy at `splent_spl_<core>/`, a cached copy, or a DOI recorded under `[tool.splent.spl_model]`
- Flamapy must be installed (`pip install flamapy`)

---

## UVL alignment

The configurator is aligned with the UVL specification (Benavides et al., JSS 2025).

| UVL concept | Implementation |
|-------------|---------------|
| Table 1 (group semantics) | mandatory, optional, alternative, or, cardinality |
| Fig. 4-5 (metamodel) | SPLModel, SPLFeature, SPLGroup |
| Fig. 7-9 (cross-tree constraints) | implies, excludes, equivalence (A <=> B) |
| Section 5.2 (feature cardinality) | Recognised and displayed; clone semantics not yet implemented |

---

## See also

- [`product:validate`](/cli/product/validate). Validate an existing configuration against UVL
- [`product:missing`](/cli/product/missing). Show missing mandatory features
- [`product:auto-require`](/cli/product/auto-require). Auto-complete a partial configuration
- [`product:resolve`](/cli/product/resolve). Download and link features after configuration
- [`product:derive`](/cli/product/derive). Full derivation pipeline (validate + build + up)
