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

`spl:add-feature` adds a feature to your product line's model. It reads the feature's code, finds the features it depends on, and writes the matching constraints with it, so you never edit the UVL by hand.

```bash
splent spl:add-feature my_spl splent_feature_reports
```

```
  Adding reports to my_spl

  Scanning for dependencies...

  Detected dependencies:
    reports => notes

  Add 'reports' to my_spl? [Y/n]: y

  ✅ Feature 'reports' added to my_spl.
     Model: splent_spl_my/my_spl.uvl
     Constraints: reports => notes
```

The feature must be at the workspace root, as `splent_feature_reports/`. Its name in the model is the package without `splent_feature_`.

---

## What it detects

It looks for dependencies on features already in the model.

| Source | Example |
|--------|---------|
| Refinement | `refines` under `[tool.splent.refinement]` in its `pyproject.toml` |
| Python imports | `from splent_io.splent_feature_notes import ...` |
| Foreign keys | `db.ForeignKey("notes.id")`, matched to the feature whose model owns the `notes` table |
| Templates | `url_for('notes.index')` in an `.html` file |

Each one becomes a constraint such as `reports => notes`. Answer **n** at the prompt and nothing is written.

---

## Editing a model that only exists in the cache

```
  my_spl came from the cache (.splent_cache/spls/my_spl@v3/my_spl.uvl), which is never edited.
  Created your working copy at splent_spl_my/ and changed it there. It now wins over the cache for every product that uses this line.
```

A later download would undo an edit made in the cache, so the model and its `metadata.toml` are copied to a working copy first, and the edit goes there. From then on that copy wins for every product of the line. Publish it with [`spl:publish`](/cli/spl/publish).

---

## How it edits the model
{: #how-it-works }

The feature joins the last `optional` group directly under the root, after its last child. A feature never joins a `mandatory` group, so adding one never makes it compulsory for every product.

```
		optional
			cache {org 'splent-io', package 'splent_feature_cache'}
			reports {org 'splent-io', package 'splent_feature_reports'}
		mandatory
			session_type
```

With no `optional` group under the root, a new one opens at the end of the features. The constraints go under `constraints`, which is created only when there is one to add.

The previous model is kept as `my_spl.uvl.bak`. The new one is written atomically and parsed again. If it does not parse, or the feature is missing, the backup is restored and the command exits 1.

{: .note }
> Groups are found by the tab indentation `spl:create` writes, two tabs for a group and three for its children. A model indented with spaces gets a new `optional` group.

---

## Reference

### Arguments and options

| Argument / Option | Default | Description |
|-------------------|---------|-------------|
| `<spl_name>` | | The product line to change |
| `<feature_package>` | | The feature's package, such as `splent_feature_reports` |
| `--org` | `splent-io` | The organisation written in the declaration |

### Results

| Message | Exit | What to do |
|---------|------|------------|
| `<feature> is already declared in <spl>.` | 0 | Nothing. The model is left alone |
| `'<name>' is not a valid UVL feature name. ...` | 1 | The part after `splent_feature_` must use letters, digits and underscores, starting with a letter or underscore |
| `Feature not found at workspace root: <path>` | 1 | Clone or create the feature at the workspace root |
| `Cancelled.` | 0 | You answered no. Nothing was written |
| `UVL did not validate after editing (...)` | 1 | The model's layout is not what the command expects. Add the feature by hand |

---

## Requirements

- Detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## See also

- [`spl:add-constraints`](/cli/spl/add-constraints) adds missing constraints between features already in the model.
- [`spl:remove-feature`](/cli/spl/remove-feature) undoes this command.
- [`spl:deps`](/cli/spl/deps) shows what a feature requires.
