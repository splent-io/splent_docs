---
layout: default
title: workspace:status
parent: Workspace
grand_parent: SPLENT CLI
permalink: /cli/workspace/status
nav_order: 1
---

# workspace:status
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`workspace:status` shows what the workspace holds: its products, its features, its product lines and the toolchain, and which products use each feature, editable or pinned.

```bash
splent workspace:status
```

```
  workspace:status  /workspace
  ────────────────────────────────────────────────────────────

  Products (2)   selected: uvlhub
      Folder          Name           Version  Features         SPL           Git
    ▶ uvlhub          uvlhub_splent  3.0.11   48 (0 editable)  openhubs_spl  main ✓
      diversolab_app  =              0.1.1    27 (1 editable)  cms_spl       master modified

  Features checked out at the root (3)
    Feature  Namespace  Version  Folder  Git     Used by
    auth     splent_io  1.28.1   =       main ✓  diversolab_app v1.19.4 · uvlhub v1.28.0
    team     splent_io  0.10.1   =       main ✓  diversolab_app editable · uvlhub v0.10.1
    ofelia   acme       0.3.0    OFELIA  main ✓  no product

  Product lines (2)
    Name          Folder
    cms_spl       splent_spl_cms
    openhubs_spl  splent_spl_openhubs

  Toolchain
    Name              Folder
    splent_cli        splent_cli
    splent_framework  splent_framework

  2 products · 3 features checked out · 0 pinned only · 1 editable declarations
```

Every folder is what its content says it is, never what its name suggests. See [What each folder is](/cli/workspace#what-each-folder-is). `=` in a Name or Folder column means it is the same as the other.

---

## Editable or pinned
{: #editable-or-pinned }

The Used by column lists each product that declares the feature and how.

| Shown as | The product declares | It runs |
|----------|----------------------|---------|
| `editable` | The feature without a version | The checkout at the workspace root |
| A version, such as `v1.28.0` | The feature at that release | The snapshot in `.splent_cache` |

A feature a product pins and the workspace does not hold at its root is listed under *Features the products pin, not checked out*. With `-v`, a declaration in `features_dev` or `features_prod` names its list.

---

## Reference

| Option | What it does |
|--------|--------------|
| `--only SECTION` | Shows only `products`, `features`, `spls`, `toolchain` or `other`. Repeatable |
| `--no-git` | Leaves out the branch and the changes of each checkout, which reads every repository |
| `--json` | Prints the whole status as JSON, for a script |
| `--verbose`, `-v` | Names the list of each declaration that is not `features` |

The Git column shows the branch and whether tracked files changed, from what the checkout already knows. It fetches nothing. To update the checkouts, run [`workspace:sync`](/cli/workspace/sync).

---

## See also

- [`product:list`](/cli/product/list) lists the products only.
- [`feature:status`](/cli/feature/status) shows the lifecycle of the selected product's features.
- [`cache:status`](/cli/cache/status) shows the feature cache.
