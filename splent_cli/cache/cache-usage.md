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

`cache:usage` shows which products declare each feature. Run it before you remove a cache entry, or to see which products a new version would affect.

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

It reads `features`, `features_dev` and `features_prod` of every product. An editable feature shows without a version. For the entries no product uses, see [`cache:prune --dry-run`](/cli/cache/prune#dry-run).

---

## Reference

| Option | Description |
|--------|-------------|
| `--feature TEXT` | Only the features whose name contains this text, ignoring case, as in `splent cache:usage --feature notes` |
