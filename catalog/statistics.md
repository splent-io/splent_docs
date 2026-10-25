---
layout: default
title: statistics
parent: Feature catalog
permalink: /catalog/statistics
feature: splent_feature_statistics
---

# statistics
{: .no_toc }

The hub's statistics, derived from the records: the `/statistics` dashboard and the "Hub statistics" card of the home page, with a register of use that counts a visitor a day without cookies. What a hub of a kind adds to the dashboard comes from the features that know it, through slots.

- **Package** [`splent-io/splent_feature_statistics`](https://git.splent.io/splent-io/splent_feature_statistics)
- **Requires** dataset 0.4.0 or later
- **Works with** hubfile, public
- **In the OpenHubs line** optional, in `repositorio`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## What it counts

Every figure comes from one snapshot the dashboard and the home card share, cached for five minutes in redis's cache database (`REDIS_CACHE_URL`) and built by one process at a time. It counts what anyone may read now, so no draft and nothing withdrawn. A dataset counts once per lineage, at the version it shows; the authors are counted once, by ORCID or by name. The series are twelve months, the current one last.

## The register of use

dataset and hubfile announce each visit and download with a signal, and statistics records a visitor a day: the account, or the address and agent of the browser hashed with a salt of that day only. Drafts, their owners' own visits and robots are not counted, and no cookie is set. The first visit of a day rolls the days before into `usage_daily` and deletes their events and salts.

`usage_daily` holds the hub's own days (`live`) and, in uvlhub, the daily aggregates carried over from uvlhub 2.12 (`legacy_v2`). The dashboard shows each source apart, with the note `usage-note` sets.

```bash
splent feature:statistics usage-note legacy_v2 "Use before 1 December 2026 comes from uvlhub.io 2.12" --until 2026-11-30
```

## Slots
{: #slots }

The features that know a kind of hub fill the dashboard from their `init_feature`, so statistics names none of them.

| Slot | What it is | In uvlhub |
|------|------------|-----------|
| `register_kpi` | A number in the top row, and on the home card with `home=True` | uvl's feature models |
| `register_top` | A table of datasets, best first | uvl's most models, rating's best and worst rated |
| `register_section` | A block of its own, with a template | factlabel's characterisation of the corpus |
| `register_export` | A CSV and JSON download | factlabel's metrics of the corpus |

Each is computed once per snapshot, with a `DashboardContext` that names the public versions; a slot that fails is left out and logged. Charts are plain data, which the dashboard's script draws. `/statistics/export.csv` and `/statistics/export.json` serve the first export, `?export=<key>` another. See [Compose](/foundations/extensibility/refine-extend-or-compose#compose) for how a feature fills a registry without depending on it.

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:statistics usage-note SOURCE [NOTE] [OPTIONS]` | Set what the dashboard says next to the figures of SOURCE (legacy_v2, the use carried over from uvlhub 2.12), and until which day they go. |
| `splent feature:statistics usage-rollup` | Roll the days of use that are over up into their daily figures, and delete their raw events and salts. The first visit of a day does it too, so this is for a hub nobody visited today. |

## See also

- [explore](/catalog/explore), whose facets are the same idea.
