---
layout: default
title: Architecture
parent: SPLENT Marketplace
permalink: /marketplace/architecture
nav_order: 5
---

# Architecture
{: .no_toc }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

The marketplace reads one static document, `index.json`, built from the features' contracts and the product lines' models. This page explains how the index is shaped, built and read, for contributors to the marketplace itself.

```bash
splent marketplace:index --registry registry.toml --output index.json
```

That one command builds it, in CI or on your machine.

---

## What the index holds
{: #the-index-document }

```json
{
  "schema": 1,
  "generated_at": "2026-10-06T18:01:58+00:00",
  "generator": "splent_cli/1.26.1",
  "sources": {"orgs": ["splent-io"], "repos": [], "workspace": false,
              "marketplace": "https://marketplace.splent.io"},
  "features": [ ... ],
  "spls": [ ... ],
  "collisions": [ ... ]
}
```

`sources` records what the build read. `workspace` is true for a `--local` build, and `marketplace` is `null` then.

### `features`

One entry per feature, keyed by `id` (`org/repo`). Each is the full contract at the latest released tag, plus what only the indexer can compute.

| Group | Fields |
|-------|--------|
| Identity | `id`, `org`, `repo`, `short`, `version` (latest tag), `project_version`, `source` (`"forge"` for a released tag, `"workspace"` with `--local`) |
| Origin | `host`, where the code lives, and `ref`, the reference to install it by |
| Presentation | `description`, `archetype`, `category`, `tags`, `env` |
| Contract | `provides`, `requires` (with `feature_versions`), `extensible`, `docker`, `refinement` |
| Settings | `config`, the keys under `[tool.splent.config]`, and `schema`, the declarations under `[tool.splent.config_schema]` |
| Tooling | `cli_version`, `requires_python`, `dependencies` |
| Computed | `used_by`, `pypi` (`published`, `latest`, `has_current`), `repository` (`url`, `description`, `pushed_at`, `stars`, `private`) |

`ref` leaves the host out only for SPLENT's own forge, the way Terraform writes `hashicorp/aws` for its public registry and the full address for any other. A feature on another host keeps it.

```json
{"id": "acme/splent_feature_notes", "host": "github.com",
 "ref": "github.com/acme/splent_feature_notes", "source": "forge"}
```

Indexes built before `host` existed called `source` `"github"` and the repository `github`. The marketplace still reads them.

`config` lists the feature's settings in declaration order.

```json
"config": [
  {"key": "NOTES_PAGE_SIZE", "default": "20", "required": false,
   "help": "Notes listed on each page."},
  {"key": "SHOP_PAYMENT_SECRET", "default": "", "required": true, "help": ""}
]
```

`default` is the value as an env file holds it. `required` is true for a `<SET>` value. `help` is the comment block above the key, or the comment after its value. `requires.env_vars` is something else, the variables the code reads.

### `spls`

One entry per product line, with `name`, `description`, the `uvl` pin (`mirror`, `doi`, `concept_doi`, `version`, `file`) and the parsed model, so consumers never need a UVL parser. `model.features` holds each feature's presence, org, package and group, `model.alternative_groups` the groups, and `model.constraints` the implications as `[a, b]` pairs.

A feature's `presence` is `mandatory` when every product of the line has it, as the solver reads the model, and `optional` otherwise. Each group says whether it is `required`, which is true when its owner is in every product. `model.uvl` carries the UVL text itself, for a configurator that solves the model with its own solver, and `model.parameters` the default of every parameter node. A model the solver cannot read keeps the structural reading and `marketplace:index` warns about it.

### `collisions`

Features that provide the same route, service or model. Two of them can coexist in a line only behind an `alternative` group, and the feature sheet and the configurator say so.

---

## How the index is built
{: #the-build-pipeline }

<figure class="splent-figure">
<svg viewBox="0 0 760 290" role="img" aria-labelledby="mka-fig-title">
  <title id="mka-fig-title">What triggers an index build, what it reads and what it writes</title>
  <defs>
    <marker id="mka-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">TRIGGERS</text>
  <rect x="20" y="36" width="180" height="40" rx="20" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="110" y="61" text-anchor="middle" font-size="12" fill="var(--fg)">A push to main</text>
  <rect x="20" y="86" width="180" height="40" rx="20" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="110" y="111" text-anchor="middle" font-size="12" fill="var(--fg)">Every 6 hours</text>
  <rect x="20" y="136" width="180" height="40" rx="20" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="110" y="152" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">workflow_dispatch</text>
  <text x="110" y="168" text-anchor="middle" font-size="10.5" fill="var(--fg-muted)">after a release or publish</text>

  <line x1="202" y1="56" x2="248" y2="56" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mka-arrow)"/>
  <line x1="202" y1="106" x2="248" y2="106" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mka-arrow)"/>
  <line x1="202" y1="156" x2="248" y2="156" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mka-arrow)"/>

  <rect x="250" y="36" width="240" height="140" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="370" y="66" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Build job</text>
  <text x="370" y="94" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">splent marketplace:index</text>
  <text x="370" y="112" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">--registry registry.toml</text>
  <text x="370" y="150" text-anchor="middle" font-size="11.5" fill="var(--fg-muted)">Forgejo Actions in splent_index</text>

  <text x="540" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">READS, ANONYMOUSLY</text>
  <rect x="540" y="36" width="200" height="140" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="556" y="62" font-size="11.5" fill="var(--fg)">registry.toml, the sources</text>
  <text x="556" y="90" font-size="11.5" fill="var(--fg)">contracts at their tags</text>
  <text x="556" y="118" font-size="11.5" fill="var(--fg)">lines from the marketplace</text>
  <text x="556" y="146" font-size="11.5" fill="var(--fg)">models by DOI from UVLHub</text>

  <line x1="538" y1="106" x2="492" y2="106" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mka-arrow)"/>

  <line x1="370" y1="178" x2="370" y2="216" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mka-arrow)"/>
  <text x="250" y="206" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">WRITES</text>
  <rect x="250" y="218" width="240" height="56" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="370" y="242" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">index.json</text>
  <text x="370" y="262" text-anchor="middle" font-size="11.5" fill="var(--fg-muted)">committed back, served raw</text>
</svg>
<figcaption>Any of three triggers runs one command. It reads its sources without a token, and committing <code>index.json</code> is its only write.</figcaption>
</figure>

The published index lives in [`splent-io/splent_index`](https://git.splent.io/splent-io/splent_index), with `registry.toml` (the sources), a Forgejo workflow and the `index.json` it commits back. Only the recipe is written by hand.

| Step | What happens |
|------|--------------|
| When | On a push to `main` (not its own commit), every 6 hours, and on `workflow_dispatch` |
| After a release | `feature:release`, `release:resume` and `spl:publish` send that `workflow_dispatch` last, so a new version is listed within minutes. It needs `SPLENT_FORGE_TOKEN` with write access to `splent_index`, and is best effort |
| Build | Installs the framework and the CLI, runs `marketplace:index` and commits the result |
| Auth | Contracts are read anonymously. The job blanks the tokens Forgejo injects, which would hide every other repository |
| Product lines | Read from the marketplace's public `GET /api/v1/spls`, each at the DOI it publishes. If the marketplace cannot be read, the build stops and the previous index stays |

The options are at [`marketplace:index`](/cli/marketplace/index).

---

## Which copy each reader uses
{: #local-first-resolution }

| Reader | Order |
|--------|-------|
| CLI (`feature:search`, `feature:info`) | The workspace cache `.splent_cache/marketplace/index.json`, then `SPLENT_INDEX_URL` when there is no cache or with `--refresh`, then a live query of the forge |
| Marketplace web feature | A 60 second memory cache (`SPLENT_INDEX_TTL_SECONDS`), then the newer of the workspace cache and `SPLENT_INDEX_URL` by `generated_at`, then the last stale copy |
| Configurator feature | The marketplace feature when installed, else the workspace cache, else `SPLENT_INDEX_URL` |

The CLI is local-first, so a fresh `--local` build shows features not published yet. The web catalog serves whichever copy is newer, so a developer sees their own build and a server follows the published one. Production containers have no workspace cache.

---

## Dependency kinds
{: #dependency-kinds }

The contract tells three kinds of dependency apart, inferred from how the code is written.

| Kind | Field | Inferred from | Enforced |
|------|-------|---------------|----------|
| Hard | `requires.features` | Imports of other features, bare `service_proxy("XService")` calls and foreign keys to another feature's table | Yes. `feature:install` resolves them and `feature:remove` refuses |
| Soft | `requires.features_optional` | A `service_proxy` or `import_module` inside a tolerant `try`, a signal or slot of another feature | No. The marketplace shows "works better with" |
| Manual | `requires.features_manual` | Written by the author for what analysis cannot see | Yes, like hard |

Call `service_proxy` bare when your feature needs the service, and wrap it in `try` when it only improves with it. The generator turns that choice into the dependency graph.

{: .note }
> [`check:contracts`](/cli/check/contracts) checks that the contracts and the line's UVL constraints agree. Run it in CI next to `product:validate`.
