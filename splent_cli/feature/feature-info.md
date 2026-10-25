---
layout: default
title: feature:info
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/info
nav_order: 5
---

# feature:info
{: .no_toc }

Shows a feature's contract card without cloning it. The data is always the feature's real `[tool.splent.contract]`, read from the marketplace index or, failing that, from the forge.

---

## Example

```bash
splent feature:info reports
splent feature:info splent-io/splent_feature_shop
splent feature:info gallery --json
```

## Options

| Argument or option | Description |
|-------------------|-------------|
| `FEATURE` | A short name (`notes`), the package (`splent_feature_notes`) or `org/repo`. |
| `--refresh` | Fetch the index from `SPLENT_INDEX_URL` again before answering. |
| `--json` | Print the raw index entry as JSON. |

---

## What it shows

- The description, archetype, category and tags.
- What the feature **provides** (models, services, routes, hooks, signals, commands, translations, Docker services).
- What it **requires** (features, each marked present or missing in the selected product, env vars, signals), and its transitive dependency closure.
- Which features **use it**, its refinements, its PyPI publication state and the repository URL.

With a product selected, the card says whether the feature is installed, and prints the `feature:install` command when it is not.

## Where the data comes from

1. The marketplace index, `.splent_cache/marketplace/index.json` or `SPLENT_INDEX_URL`.
2. When there is no index, or it does not list the feature, the feature's `pyproject.toml` on the forge (`git.splent.io` by default) at its latest released tag. A bare name is looked up under `splent-io`, or under `SPLENT_DEFAULT_ORG` when set. The card then shows `source: <forge host> (live)`.
