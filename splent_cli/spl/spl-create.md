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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:create` starts a new product line. It creates a working copy at the workspace root with a minimal UVL model, which you grow with [`spl:add-feature`](/cli/spl/add-feature).

```bash
splent spl:create my_spl
```

```
  SPL 'my_spl' created at /workspace/splent_spl_my
  Model  /workspace/splent_spl_my/my_spl.uvl
  Publish it with: splent spl:publish my_spl
```

The trailing `_spl` is dropped from the directory, so `my_spl` lives in `splent_spl_my/`. It can be its own git repository.

It runs in detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## What it creates

| File | Contents |
|------|----------|
| `my_spl.uvl` | The root feature alone, the smallest model UVL accepts |
| `metadata.toml` | The name, an empty description, and the mirror and file with an empty DOI, concept DOI and version |
| `.gitignore` | `*.uvl.bak`, the backups the editing commands leave |

```
features
	my_spl
```

The model works without a DOI. [`spl:publish`](/cli/spl/publish) records it the first time you publish.

---

## Changing a line that is already published

`spl:create` refuses a name that already has a DOI, because an empty working copy would win over the published model for every product of the line. Fetch the model and edit it. The first edit makes the working copy for you. See [Where a model lives](/cli/spl#where-a-model-lives).

```
  SPL 'sample_splent_spl' is already published (DOI 10.5281/zenodo.23076870).
  To change it, download it and edit it in a working copy with splent spl:fetch sample_splent_spl and then splent spl:add-feature sample_splent_spl <feature>.
```

---

## Naming

The name is the directory, the model's root feature and its file name. It must match `[a-z_][a-z0-9_]*` and must not be a UVL keyword (`namespace`, `features`, `imports`, `include`, `constraints`, `as`, `mandatory`, `optional`, `alternative`, `or`, `cardinality`, `true`, `false`).

---

## Errors

Each one exits 1 and creates nothing.

| Message | What to do |
|---------|------------|
| `'<name>' is not a valid SPL name. ...` | Use lowercase letters, digits and underscores |
| `SPL '<name>' already exists at <path>` | The working copy is there already. Edit it |
| `SPL '<name>' is already published (DOI ...)` | Fetch it and edit it, as shown above |
