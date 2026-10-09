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

Add a feature to an SPL with auto-detected dependency constraints.

---

## Usage

```
splent spl:add-feature <spl_name> <feature_package> [--org ORG]
```

Requires **detached mode** (no product selected).

The short name, which is the package without `splent_feature_`, becomes
the feature's name in the model. It must be a UVL identifier
(`[A-Za-z_][A-Za-z0-9_]*`). Otherwise the command exits with code 1
before writing anything.

```
  'my-notes' is not a valid UVL feature name. Use letters, digits and underscores, starting with a letter or underscore, in the part of the package after splent_feature_.
```

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--org` | `splent-io` | Feature organization |

---

## How it works

1. Resolves the model like every `spl:*` command. The working copy
   `splent_spl_<name>/` if you have one, otherwise the cache, otherwise it
   is downloaded from UVLHub into the cache first.

2. Looks for the feature at the workspace root, `<workspace>/<feature_package>/`,
   and stops if it is not there. A feature already declared in the model is
   reported and left alone.

3. Scans the feature's source code for dependencies on features already in
   the model.
   - **Refinement**. `[tool.splent.refinement].refines` in the feature's `pyproject.toml`
   - **Foreign keys**. `db.ForeignKey("user.id")` → looks up which feature owns the `user` table
   - **Python imports**. `from splent_io.splent_feature_auth import ...`
   - **Template references**. `url_for('auth.login')` in `.html` files

4. Shows detected constraints and asks for confirmation.

5. Writes to the UVL file of the **working copy**. The cache is never
   edited, since it is derived data and a later download or a cleared cache
   would silently undo the change. When the model so far only exists in the
   cache, its `.uvl` and `metadata.toml` are first copied to
   `splent_spl_<name>/` (with a `.gitignore` for the backups), the command
   says so, and the edit goes to the copy. From then on the working copy
   wins over the cache for every product of the line. Answering **No** at
   the confirmation creates nothing.
   - Adds the feature declaration with `{org, package}` attributes to the
     **last `optional` group directly under the root**, after its last
     child. It never joins a `mandatory` group, so adding a feature never
     makes it compulsory for every product of the line. When the root has
     no `optional` group, a new one is opened at the end of the features
     block. The group is matched by the exact tab indentation `spl:create`
     writes (two tabs, children at three), so a model re-indented with
     spaces gets a new `optional` group appended instead.
   - Adds detected constraints (e.g., `notes => auth`), creating the
     `constraints` section only when there is at least one to add
   - Keeps the previous model as `<file>.uvl.bak`, writes atomically, and
     re-reads the result. When flamapy is installed the model is also
     parsed with it. If the feature is not there after the write, or the
     model does not parse, the `.bak` is restored and the command exits
     non zero, asking you to add the feature by hand

In the sample line, whose last root group is the mandatory `session_type`,
the new feature lands in the `optional` group before it.

```
		optional
			nginx {org 'splent-io', package 'splent_feature_nginx'}
			notes {org 'splent-io', package 'splent_feature_notes'}
		mandatory
			session_type
```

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

---

## See also

- [spl:add-constraints](/cli/spl/add-constraints). Add missing constraints between features already in the SPL
- [spl:features](/cli/spl/features). List all features in the SPL
- [spl:deps](/cli/spl/deps). Show feature dependencies
