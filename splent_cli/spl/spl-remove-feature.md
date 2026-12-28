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

`spl:remove-feature` takes a feature out of your product line's model, together with the constraints it declares. [`spl:add-feature`](/cli/spl/add-feature) does the opposite.

```bash
splent spl:remove-feature my_spl followers
```

```
  Removed 'followers' from my_spl.
     dropped constraint: followers => mailer
```

It asks for no confirmation. The previous model is kept as `my_spl.uvl.bak`.

---

## When something still needs the feature

```
$ splent spl:remove-feature my_spl mailer
  mailer cannot be removed: digest, followers depend on it.
  Remove those first, or pass --force to drop their constraints along with it.
```

It refuses while another constraint needs the feature, a compound one such as `digest => mailer & notes` included. `--force` removes the feature and drops those constraints.

```bash
splent spl:remove-feature my_spl mailer --force
```

A feature with children is refused even with `--force`. Remove the children first.

```
  shop cannot be removed: it has child features (collections).
```

---

## Reference

| Argument / Option | Description |
|-------------------|-------------|
| `<spl_name>` | The product line to change |
| `<feature>` | The name in the model or the package |
| `--force` | Remove it even when other constraints need it, dropping them. Not for a feature with children |

Each error exits 1 and changes nothing.

| Message | What to do |
|---------|------------|
| `<feature> is not declared in <spl>.` | Use a name from the `Known:` line it prints |
| `<feature> cannot be removed: <a>, <b> depend on it.` | Remove those first, or pass `--force` |
| `<feature> cannot be removed: it is named in this constraint.` | Same. With dependents too, it reads `is also named in` |
| `<feature> cannot be removed: it has child features (...).` | Remove the children first |
| `UVL did not validate after editing ...` | Edit the model by hand |

A group, or a `constraints` section, left empty is removed too. The edit goes to the working copy, never to the cache, [as with `spl:add-feature`](/cli/spl/add-feature#how-it-works).

---

## Requirements

- Detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## See also

- [`spl:deps`](/cli/spl/deps) with `--reverse` shows what needs a feature.
- [`spl:features`](/cli/spl/features) lists the features of the model.
