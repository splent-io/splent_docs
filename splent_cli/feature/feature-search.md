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

Searches features in the marketplace index, or lists an organization live on the git forge. The index understands the feature contracts, so you can ask which features provide a `MediaService` or which depend on auth. It is an alias of `marketplace:search`.

---

## Example

```bash
splent feature:search
splent feature:search auth
splent feature:search --archetype service
splent feature:search --provides MediaService
splent feature:search --requires auth
splent feature:search --org my-company        # live listing on the forge
```

```
  Marketplace search — requires=auth
  ────────────────────────────────────────────────────────────────────────
  ● admin   1.1.0     full     Auto-generated CRUD admin panel for all product models
    notes   0.0.1     full     Notes with title and body owned by the user
    signup  0.0.1     light    Public self-registration for closed products

  3 feature(s) · index from cache · details: splent feature:info <name>
```

`●` marks the features already installed in the active product. [`feature:info <name>`](/cli/feature/info) shows a result's full contract, and `feature:install <org>/<repo>` installs it.

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `QUERY` | Substring over the name, the description, the tags and the provided services and models. |
| `--category` | Filter by contract `category`, such as `content` or `integration`. |
| `--archetype` | Filter by archetype, `full`, `light`, `service` or `config`. |
| `--tag` | Filter by contract tag. |
| `--provides` | Filter by a provided route, service, model, hook or signal, by exact name. |
| `--requires` | Filter by a required feature's short name, such as `auth`. |
| `--refresh` | Fetch the index again from `SPLENT_INDEX_URL`. |
| `--org` | Live mode. List this organization on the configured forge (`git.splent.io` by default) instead of the index. |
| `--all` | Live mode. Show every repository, not only those with `feature` in their name. Without `--org`, lists `splent-io`. |

---

## What it does

With an index, built with [`marketplace:index`](/cli/marketplace/index) or fetched from `SPLENT_INDEX_URL`, the search is instant and works offline. `splent marketplace:index --local` builds it offline, and `splent marketplace:index` builds it from the forge.

With `--org` or `--all`, or with no index at all, it lists the repositories of `splent-io` (or the `--org` organization) live on the forge, page by page, with each one's latest tag and description. `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) authenticates live mode and shows private repositories. Without a token, live mode ends with a hint naming the variable for the configured forge.
