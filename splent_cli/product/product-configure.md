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

Walks the feature tree of the product's UVL model with you, propagating its constraints as you answer, and writes the resulting selection to `pyproject.toml`. It is fully interactive and has no options.

---

## Example

```bash
splent product:configure
```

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

The tree, and the order of the questions, follow the UVL model the product pins.

---

## What it does

1. Loads the UVL model of `[tool.splent].spl` with Flamapy, from the working copy, then `.splent_cache/spls/`, then UVLHub by the DOI in `[tool.splent.spl_model]`.
2. Selects the mandatory features from the root down.
3. Walks the tree and asks for each group, as its type says (see [Groups](#groups)).
4. Propagates the constraints after every answer and shows what they select or block (see [Constraint propagation](#constraint-propagation)).
5. Selects the nodes of parameters the product's values select, and what they imply (see [Parameters](#parameters)).
6. Validates the configuration against the model with Flamapy's SAT solver. An unsatisfiable one is reported and nothing is written.
7. Resolves a version for each selected feature (see [Versions](#versions)).
8. Writes `features`, `features_dev` and `features_prod` under `[tool.splent]`, by the `env` each feature's contract declares, after a `pyproject.toml.bak` backup.
9. Removes the old links in `<product>/features/`, so [`product:resolve`](/cli/product/resolve) creates them again.

Only the entries this command changes are edited. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended, and when the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any link is removed.

### Groups

| Group | Meaning | Prompt |
|-------|---------|--------|
| **mandatory** | Always selected | None |
| **optional** | Your choice | Yes or no |
| **alternative** | Exactly one of N | A numbered list |
| **or** | One or more of N | Yes or no for each, minimum enforced |
| **cardinality** | `[n..m]` of N | Yes or no for each, minimum and maximum enforced |

Feature cardinality is recognised and displayed, but clone semantics are not implemented.

### Constraint propagation

The rules run in a loop until nothing changes.

| Rule | Example |
|------|---------|
| A selected and `A => B` selects B | Selecting `confirmemail` selects `mail` |
| A selected child selects its parents | Selecting a leaf activates its ancestors |
| A selected parent selects its mandatory children | Selecting a group parent adds its mandatory children |
| A selected and `A excludes B` blocks B | With `session_filesystem excludes redis`, selecting `session_filesystem` blocks `redis` |
| B blocked and `A => B` blocks A | If `redis` is blocked, `session_redis`, which requires it, is blocked too |

`A <=> B` is supported as well. Mandatory features never show as requirements, a feature an earlier answer selected is not asked again, and a blocked feature is shown in red and cannot be selected.

```
    Include confirmemail?  (requires: + mail)  [y/N]: y
      ↳ mail  (auto-selected)
    ✓ redis  (auto-selected by dependency)
    ✗ session_filesystem  (blocked by constraint)
```

### Parameters
{: #parameters }

A node with a `param` or a `value` attribute stands for a parameter of a feature, or one of its values, not for a feature ([In the feature model](/foundations/feature-settings#in-the-feature-model)). It has no package and is never asked about: a group of the values of a parameter gets no prompt, and a constraint never selects one, since only a value does. After the walk, the nodes the product's values select are selected, as [`product:validate`](/cli/product/validate) selects them: the product's `[tool.splent.config]`, else each feature's default, read from the feature's working copy or its newest release in the cache. What they imply comes with them (a home ordered by rating selects `rating`), and the summary marks them with the value that selected them.

```
    ✓ dataset
      ✓ dataset_home_order
        ✓ home_newest  (DATASET_HOME_ORDER = newest)
```

The command asks for no value. Change one in `[tool.splent.config]` and run it again; [`product:params`](/cli/product/params) shows the values in force. When the solver finds the configuration unsatisfiable, a value may need a feature the configuration leaves out, or a feature a value the product does not set.

### Versions
{: #versions }

1. **Cache.** The greatest `<package>@<version>` directory in `.splent_cache/features/<org>/`, by name. It is a string comparison, so `v1.9.0` wins over `v1.10.0`.
2. **PyPI.** `pip index versions <package>` when the cache has none.
3. **None.** A warning, and the feature is written without a version, which `product:build` rejects. Cache or publish the feature and run the command again.

---

## Requirements

- A selected product (`SPLENT_APP`) with `[tool.splent].spl` set.
- The SPL model in a working copy `splent_spl_<name>/`, in the cache, or reachable by a DOI under `[tool.splent.spl_model]`.
- Flamapy (`pip install flamapy`).

## See also

- [`product:validate`](/cli/product/validate) validates an existing configuration.
- [`product:auto-require`](/cli/product/auto-require) completes a partial one.
- [`product:derive`](/cli/product/derive) runs the whole derivation.
