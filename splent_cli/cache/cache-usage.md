---
layout: default
title: cache:usage
parent: Cache
grand_parent: SPLENT CLI
permalink: /cli/cache/usage
nav_order: 4
---

# cache:usage
{: .no_toc }

## Introduction

`cache:usage` shows which products declare each feature, the reverse of [`cache:prune --dry-run`](/cli/cache/prune#dry-run). Run it before you remove an entry, or to see which products a new version of a feature would affect.

```bash
splent cache:usage
```

```
Feature usage across 3 feature(s):

  splent_feature_cache@v1.2.7
    ├── another_product
    └── my_first_app

  splent_feature_mailer@v1.2.7
    └── my_first_app

  splent_feature_notes@v1.2.7
    └── my_first_app
```

It reads `features`, `features_dev` and `features_prod` of every product. An editable declaration shows without a version.

---

## Looking at one feature

```bash
splent cache:usage --feature notes
```

`--feature` keeps the features whose name contains the text, ignoring case.

---

## Reference

| Option | Description |
|--------|-------------|
| `--feature TEXT` | Only the features whose name contains this text, ignoring case |
