---
layout: default
title: feature:search
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/search
nav_order: 4
---

# feature:search
{: .no_toc }

## Introduction

`feature:search` is another name for [`marketplace:search`](/cli/marketplace/search). It finds features in the marketplace index by name, by what they provide or by what they need.

```bash
splent feature:search --requires notes
```

```
  Marketplace search · requires=notes
  ────────────────────────────────────────────────────────────────────────
  ● reports     1.1.0     full     Counts and charts of the product's notes
    notes_tags  0.0.1     full     Tags on notes, and the notes of a tag

  2 feature(s) · index from cache · details: splent feature:info <name>
```

`●` marks the features your selected product already has. [`feature:info`](/cli/feature/info) shows a result's contract, and [`feature:install`](/cli/feature/install) installs it.

{: .note }
> In a product with a feature called `search`, `feature:search` belongs to that feature. Use `marketplace:search` there.

---

## Reference

The options are the same as `marketplace:search`, explained on [its page](/cli/marketplace/search).

| Argument or option | Description |
|--------------------|-------------|
| `QUERY` | Text to look for in the name, description, tags and provided services and models |
| `--category TEXT` | Filter by contract `category` |
| `--archetype` | Filter by archetype, `full`, `light`, `service` or `config` |
| `--tag TEXT` | Filter by contract tag |
| `--provides NAME` | Filter by a provided route, service, model, hook or signal |
| `--requires SHORT` | Filter by a required feature's short name |
| `--refresh` | Fetch the index again from `SPLENT_INDEX_URL` |
| `--org ORG` | List this forge organisation live instead of searching the index |
| `--all` | Live mode. Show every repository of the organisation, `splent-io` without `--org` |
