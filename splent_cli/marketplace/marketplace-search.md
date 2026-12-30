---
layout: default
title: marketplace:search
parent: Marketplace
grand_parent: SPLENT CLI
permalink: /cli/marketplace/search
nav_order: 1.5
---

# marketplace:search
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`marketplace:search` finds features in the marketplace index by text or by what their contract provides and requires.

```bash
splent marketplace:search notes
```

```
  Marketplace search · 'notes'
  ────────────────────────────────────────────────────────────────────────
  ● notes       1.4.0     full     Notes owned by their author
    notes_tags  0.0.1     full     Tags on notes, and the notes of a tag

  2 feature(s) · index from cache · details: splent feature:info <name>
```

The query matches the name, description, tags and provided services and models. `●` marks the features your selected product already has. [`feature:info`](/cli/feature/info) shows one feature's contract.

---

## Options

Filters combine with AND.

| Argument or option | Description |
|--------------------|-------------|
| `QUERY` | Text to look for. Optional |
| `--provides NAME` | Provides this route, service, model, hook or signal. The exact name, as `--provides GalleryService` |
| `--requires SHORT` | Requires this feature, by its short name, as `--requires notes` |
| `--archetype` | `full`, `light`, `service` or `config` |
| `--category TEXT` | Filter by contract `category` |
| `--tag TEXT` | Filter by contract tag |
| `--refresh` | Fetch the index again from `SPLENT_INDEX_URL` |
| `--org ORG` | List this forge organisation live instead of searching the index |
| `--all` | Live mode. Show every repository of the organisation, `splent-io` without `--org` |

---

## Where the results come from

The local index, `.splent_cache/marketplace/index.json`, is used whenever it exists. `SPLENT_INDEX_URL` is fetched only when there is no copy, or with `--refresh`. [`marketplace:index`](/cli/marketplace/index) builds an index yourself.

With `--org` or `--all`, it lists the repositories on the forge with their latest release. The query then matches the repository name, and the other filters do not apply. With no index at all, it lists `splent-io` this way. Set [the token of its host](/cli/env/tokens#other-hosts) to raise the rate limit and see private repositories.

`feature:search` is another command. It belongs to a feature called `search`, in the products that have it.
