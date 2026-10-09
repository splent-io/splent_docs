---
layout: default
title: "spl:create"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/create
nav_order: 1
---

# spl:create
{: .no_toc }

Start a new SPL model in its own workspace directory.

---

## Usage

```
splent spl:create <name>
```

Requires **detached mode**. The model belongs to the workspace, not to a
product.

---

## Name

The name must match `[a-z_][a-z0-9_]*`. That is lowercase letters, digits
and underscores, starting with a letter or underscore. It must not be a
UVL keyword either (`namespace`, `features`, `imports`, `include`,
`constraints`, `as`, `mandatory`, `optional`, `alternative`, `or`,
`cardinality`, `true`, `false`). Otherwise the command creates nothing and
exits with code 1.

```
  'CMS-spl' is not a valid SPL name. Use lowercase letters, digits and underscores, starting with a letter or underscore, for example cms_spl.
```

A line that already has a DOI is refused too. The DOI may come from a
product pin, the cache, a working copy or the sample line the CLI ships.
An empty working copy would win over the cache for every product of the
line, leaving all of them with nothing but the root.

```
  SPL 'sample_splent_spl' is already published (DOI 10.5281/zenodo.23076870).
  To change it, download it and edit it in a working copy with splent spl:fetch sample_splent_spl and then splent spl:add-feature sample_splent_spl <feature>.
```

A working copy that already exists is refused with
`SPL '<name>' already exists at <path>`.

---

## Description

Scaffolds the model at `splent_spl_<name>/`, at the workspace root next to
the `splent_feature_<name>/` directories, because it is authored the same
way they are. It is yours, it can be its own git repository, and it is the
source of truth until you publish it.

The `_spl` suffix is dropped from the directory name, since
`splent_spl_cms_spl` reads like a stutter. The SPL `cms_spl` is edited in
`splent_spl_cms/`. A repository cloned under the un-stripped name is still
found, so nothing is orphaned.

A brand new model has **no DOI**, and everything keeps working without
one. [`spl:publish`](/cli/spl/publish) fills it in the first time you push
the model out.

---

## What it creates

| File | Contents |
|------|----------|
| `metadata.toml` | `[spl]` name and description, and an `[spl.uvl]` block with the mirror, empty DOI, concept DOI and version fields, and the file name |
| `<name>.uvl` | A minimal **valid** model, the root feature and nothing else. No empty `mandatory` or `optional` group, which UVL rejects. Tabs, consistent with [`spl:add-feature`](/cli/spl/add-feature) |
| `.gitignore` | Ignores `*.uvl.bak` only |

The model itself is **tracked** here. Only the
backups [`spl:add-feature`](/cli/spl/add-feature) leaves behind are noise.

---

## See also

- [`spl:add-feature`](/cli/spl/add-feature). Grow the model
- [`spl:publish`](/cli/spl/publish). Push it out and get a DOI
