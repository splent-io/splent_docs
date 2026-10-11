---
layout: default
title: "spl:add-feature"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/add-feature
nav_order: 5
---

# spl:add-feature
{: .no_toc }

Adds a feature to an SPL model, with the dependency constraints it detects in the feature's code. It runs in **detached mode** (no product selected).

---

## Example

```
$ splent spl:add-feature sample_splent_spl splent_feature_notes

  Adding notes to sample_splent_spl

  Scanning for dependencies...

  Detected dependencies:
    notes => auth

  Add 'notes' to sample_splent_spl? [Y/n]: y

  sample_splent_spl came from the cache (.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl), which is never edited.
  Created your working copy at splent_spl_sample_splent/ and changed it there. It now wins over the cache for every product that uses this line.

  ✅ Feature 'notes' added to sample_splent_spl.
     Model: splent_spl_sample_splent/sample_splent_spl.uvl
     Constraints: notes => auth
```

## Options

| Argument / Option | Default | Description |
|-------------------|---------|-------------|
| `<spl_name>` | | The SPL to change |
| `<feature_package>` | | The feature, such as `splent_feature_notes`. Its short name (without `splent_feature_`) becomes the feature's name in the model |
| `--org` | `splent-io` | The feature's organization |

---

## What it does
{: #how-it-works }

1. **Resolves the model** like every `spl:*` command, from the working copy `splent_spl_<name>/`, else the cache, else UVLHub into the cache.
2. **Finds the feature** at `<workspace>/<feature_package>/` and stops if it is not there. A feature already in the model is reported and left alone.
3. **Scans the feature** for dependencies on features already in the model.

   | Source | Example |
   |--------|---------|
   | Refinement | `[tool.splent.refinement].refines` in its `pyproject.toml` |
   | Foreign keys | `db.ForeignKey("user.id")`, matched to the feature that owns the `user` table |
   | Python imports | `from splent_io.splent_feature_auth import ...` |
   | Template references | `url_for('auth.login')` in `.html` files |

4. **Shows the constraints** and asks for confirmation. Answering **No** creates nothing.
5. **Writes the working copy.** The cache is never edited, since a later download would undo the change. When the model only exists in the cache, its `.uvl` and `metadata.toml` are first copied to `splent_spl_<name>/` (with a `.gitignore` for the backups), and from then on the working copy wins over the cache for every product of the line.
6. **Adds the declaration** with `{org, package}` attributes to the last `optional` group directly under the root, after its last child, and adds the constraints, creating a `constraints` section only when there is one to add.
7. **Checks the result.** It keeps the previous model as `<file>.uvl.bak`, writes atomically and re-reads the file, parsing it with flamapy when installed. If the feature is missing or the model does not parse, the `.bak` is restored and the command exits non-zero, asking you to add the feature by hand.

A feature never joins a `mandatory` group, so adding one never makes it compulsory for every product. In the sample line, whose last root group is the mandatory `session_type`, the new feature lands in the `optional` group before it.

```
		optional
			nginx {org 'splent-io', package 'splent_feature_nginx'}
			notes {org 'splent-io', package 'splent_feature_notes'}
		mandatory
			session_type
```

## Special cases

- **No `optional` group under the root.** A new one is opened at the end of the features block. The group is matched by the tab indentation `spl:create` writes (two tabs, children at three), so a model re-indented with spaces also gets a new `optional` group.
- **A short name that is not a UVL identifier** (`[A-Za-z_][A-Za-z0-9_]*`). It exits 1 before writing anything.
  ```
    'my-notes' is not a valid UVL feature name. Use letters, digits and underscores, starting with a letter or underscore, in the part of the package after splent_feature_.
  ```

## See also

- [`spl:add-constraints`](/cli/spl/add-constraints) adds missing constraints between features already in the SPL.
- [`spl:features`](/cli/spl/features) lists the features in the SPL.
- [`spl:deps`](/cli/spl/deps) shows feature dependencies.
