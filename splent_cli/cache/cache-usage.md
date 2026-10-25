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

Shows which products declare each feature in their `pyproject.toml`, the reverse of [`cache:orphans`](/cli/cache/orphans). Run it before removing an entry, or to see which products a new version of a feature would affect.

---

## Example

```
splent cache:usage
```

```
Feature usage across 3 feature(s):

  splent_feature_notes@v1.2.7
    └── sample_splent_app

  splent_feature_cache@v1.2.7
    ├── sample_splent_app
    └── another_product

  splent_feature_mailer@v1.2.7
    └── sample_splent_app
```

## Options

| Option | Description |
|--------|-------------|
| `--feature TEXT` | Only the features whose name contains this text, ignoring case, as in `--feature notes`. |
