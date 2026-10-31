---
layout: default
title: "spl:remove-feature"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/remove-feature
nav_order: 5.5
---

# spl:remove-feature
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`spl:remove-feature` takes a feature out of your product line's model, together with every constraint that names it. It is the counterpart of [`spl:add-feature`](/cli/spl/add-feature), and it saves you hunting for constraints three screens below the declaration.

```bash
splent spl:remove-feature my_spl followers
```

```
  Removed 'followers' from my_spl.
     dropped constraint: followers => mailer
```

It asks nothing. Once the checks pass, the feature is gone. Name it by its name in the model (`followers`) or by its package (`splent_feature_followers`).

---

## When something still needs the feature

```
$ splent spl:remove-feature my_spl mailer
  mailer cannot be removed: digest, followers depend on it.
  Remove those first, or pass --force to drop their constraints along with it.
```

The command refuses while another constraint needs the feature, since the model would then allow products it should not. A compound constraint counts too.

```
$ splent spl:remove-feature my_spl notes
  notes cannot be removed: it is named in this constraint.
     digest => mailer & notes
  Remove those first, or pass --force to drop their constraints along with it.
```

The feature's own requirements, such as `followers => mailer`, never block it. They go with it.

---

## Removing it anyway

```bash
splent spl:remove-feature my_spl mailer --force
```

`--force` removes the feature and drops every constraint that names it. Check the result with [`spl:deps`](/cli/spl/deps) afterwards.

---

## Removing a feature with children

```
$ splent spl:remove-feature my_spl shop
  shop cannot be removed: it has child features (collections).
  Remove those first.
```

Removing only its line would hang the children from the sibling above, so this is refused even with `--force`. Remove the children first.

---

## How it edits the model

A `constraints` section left with only blank lines and comments goes too, and so does any group left empty. UVL rejects both.

The edit goes to the working copy, never to the cache. A model that only exists in the cache is copied to a working copy first, [as `spl:add-feature` does](/cli/spl/add-feature#how-it-works).

The previous model is kept as `my_spl.uvl.bak`. The new one is written atomically and parsed again. If the feature is still there or the model does not parse, the backup is restored and the command exits 1.

---

## Reference

### Arguments and options

| Argument / Option | Description |
|-------------------|-------------|
| `<spl_name>` | The product line to change |
| `<feature>` | The name in the model or the package |
| `--force` | Remove it even when other constraints need it, dropping those constraints. Never removes a feature with children |

### Errors

Each one exits 1 and changes nothing.

| Message | What to do |
|---------|------------|
| `<feature> is not declared in <spl>.` | Use a name from the `Known:` line it prints |
| `<feature> cannot be removed: <a>, <b> depend on it.` | Remove those first, or pass `--force` |
| `<feature> cannot be removed: it is named in this constraint.` | Same. With dependents too, the line reads `<feature> is also named in ...` |
| `<feature> cannot be removed: it has child features (...).` | Remove the children first |
| `UVL did not validate after editing ...` | The original is restored. Edit the model by hand |

---

## Requirements

- Detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## See also

- [`spl:deps`](/cli/spl/deps) with `--reverse` shows what needs a feature before you remove it.
- [`spl:features`](/cli/spl/features) lists the features of the model.
