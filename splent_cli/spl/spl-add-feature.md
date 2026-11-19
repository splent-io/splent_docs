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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`spl:add-feature` adds a feature to your product line's model, with the constraints its code implies, so you never edit the UVL by hand.

```bash
splent spl:add-feature my_spl reports
```

```
  Detected dependencies:
    reports => notes

  Add 'reports' to my_spl? [Y/n]: y

  ✅ Feature 'reports' added to my_spl.
     Model: splent_spl_my/my_spl.uvl
     Constraints: reports => notes
```

The feature is named like in a product. `reports`, `splent_feature_reports` and `acme/splent_feature_reports@v1.2.0` all work, and its name in the model is the package without `splent_feature_`. The model has no versions, so a version is left out.

`--yes` skips the question, for scripts and CI.

---

## Where the code comes from

The command reads the code of the feature to find what it needs. It takes the first of these.

1. The working copy in the workspace, whatever its folder is called.
2. A folder at the workspace root named after the package.
3. The newest version in `.splent_cache/features/<org>/`.

With none of them, it stops and suggests [`feature:clone`](/cli/feature/clone).

---

## What it detects

| Source | Example |
|--------|---------|
| Refinement | `refines` under `[tool.splent.refinement]` in its `pyproject.toml` |
| Python imports | `from splent_io.splent_feature_notes import ...` |
| Foreign keys | `db.ForeignKey("notes.id")`, matched to the feature owning `notes` |
| Templates | `url_for('notes.index')` in an `.html` file |

Only features already in the model count. Answer **n** at the prompt and nothing is written.

---

## Editing a model that only exists in the cache

```
  my_spl came from the cache (.splent_cache/spls/my_spl@v3/my_spl.uvl), which is never edited.
  Created your working copy at splent_spl_my/ and changed it there. It now wins over the cache for every product that uses this line.
```

A later download would undo an edit in the cache, so the model and its `metadata.toml` are copied to a working copy first. Publish it with [`spl:publish`](/cli/spl/publish).

---

## How it edits the model
{: #how-it-works }

The feature joins the last `optional` group directly under the root, never a `mandatory` one, so it is never compulsory.

```
		optional
			cache {org 'splent-io', package 'splent_feature_cache'}
			reports {org 'splent-io', package 'splent_feature_reports'}
		mandatory
			session_type
```

With no such group, a new one opens at the end of the features. A `constraints` section is created only when there is one to add.

The previous model is kept as `my_spl.uvl.bak`. If the new one does not parse, or lacks the feature, the backup is restored and the command exits 1.

{: .note }
> Groups are found by the tab indentation `spl:create` writes. A model indented with spaces gets a new `optional` group.

---

## Reference

### Arguments and options

| Argument / Option | Default | Description |
|-------------------|---------|-------------|
| `<spl_name>` | | The product line to change |
| `<feature>` | | The feature, as `reports`, `splent_feature_reports` or `acme/splent_feature_reports` |
| `--org` | `splent-io` | The organisation written in the declaration, when `<feature>` names none |
| `-y`, `--yes` | | Add it without asking |

### Results

| Message | Exit | What to do |
|---------|------|------------|
| `<feature> is already declared in <spl>.` | 0 | Nothing |
| `'<name>' is not a valid UVL feature name. ...` | 1 | Use letters, digits and underscores after `splent_feature_`, not starting with a digit |
| `<package> not found in the workspace or the cache. ...` | 1 | Run `feature:clone` for it |
| `<feature> names the organization <a>, but --org says <b>.` | 2 | Drop one of them |
| `Cancelled.` | 0 | You answered no |
| `UVL did not validate after editing (...)` | 1 | Add the feature by hand |

---

## Requirements

- Detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## See also

- [`spl:add-constraints`](/cli/spl/add-constraints) adds missing constraints between features already in the model.
- [`spl:remove-feature`](/cli/spl/remove-feature) undoes this command.
- [`spl:deps`](/cli/spl/deps) shows what a feature requires.
