---
layout: default
title: Marketplace
parent: SPLENT CLI
has_children: true
permalink: /cli/marketplace
nav_order: 12
---

# Marketplace

This page covers the CLI side of the marketplace. For the full concepts
(the web catalog, the UVL configurator, publishing as a third party and
the index architecture) see the [Marketplace](/marketplace) section.

The SPLENT marketplace is built on one rule. **The index is a regenerable
cache, never a second source of truth**. Everything the marketplace knows
about a feature derives from the feature's own `pyproject.toml` (the
auto-generated `[tool.splent.contract]`), read at its latest released tag,
plus every SPL line the marketplace publishes, read at the DOI it publishes,
for variability. With `--local` the index is built from the workspace
instead, its editable features and every SPL model it knows.

## The model

- **Publishing a feature is releasing it.** `splent feature:release` bumps
  the version, regenerates the contract, tags the repo and uploads to
  the forge and PyPI. The tag IS the publication. There is no upload to the
  marketplace, no account, and no publish API for features.
- **Publishing an SPL model is the one thing that does go through the
  marketplace.** [`spl:publish`](/cli/spl/publish) sends the `.uvl` to the
  marketplace, which relays it to UVLHub **on its own key** and reports
  back the DOI. That is what [`login`](/cli/marketplace/login),
  [`whoami`](/cli/marketplace/whoami) and
  [`logout`](/cli/marketplace/logout) exist for, and it is the only thing
  they are needed for. You never hold a UVLHub key.
- **The index is derived.** `splent marketplace:index` scans the configured
  forge organisations (and any explicitly registered third-party repos),
  reads each feature's contract at its latest tag, and emits a single
  `index.json`. If the index is ever stale, wrong or lost, rebuild it.
  Nothing is edited in place.
- **Third parties are curated, not uploaded.** External authors release
  their feature on their own forge organisation, then get listed by adding their
  org/repo to the registry file consumed by `marketplace:index --registry`
  (a reviewed pull request, the Homebrew-tap model). The indexer validates
  contracts at build time; authors never push data into the marketplace.
- **CLI and web share the same index.** `marketplace:search` and `feature:info`
  read the same `index.json` the marketplace web app serves. Both use the
  local copy in `.splent_cache/marketplace/index.json` whenever it exists,
  whether `marketplace:index` built it or an earlier fetch saved it.
  `SPLENT_INDEX_URL` is consulted only when that copy is missing or
  `--refresh` is passed, and a successful fetch is saved as the new copy.
  The published build lives at
  `https://git.splent.io/splent-io/splent_index/raw/branch/main/index.json`.
  A workspace that never builds its own index sets `SPLENT_INDEX_URL` to
  that URL and runs `marketplace:search --refresh` to pick up a newer build.

## What the index contains

Per feature, the full contract (provides / requires / extensible / docker),
the derived `archetype`, presentation metadata (`description`, `category`,
`tags`), distribution state (latest Git tag, PyPI presence), reverse
dependencies (`used_by`) and the source repo. Per SPL, the DOI pointer and
the parsed UVL structure (mandatory/optional features, alternative groups,
and constraints). Plus computed **collisions**, features that provide the
same route/service/model and therefore can only coexist behind an
`alternative` group.

## Commands

| Command | Purpose |
|---------|---------|
| [`marketplace:index`](/cli/marketplace/index) | Build `index.json` from forge orgs, a registry file, or the workspace (`--local`). |
| [`marketplace:search`](/cli/marketplace/search) | Search the index (query + filters by category/archetype/tag/provides/requires), or list a forge org live. |
| [`login`](/cli/marketplace/login) | Authenticate against a marketplace and store the token per registry. |
| [`whoami`](/cli/marketplace/whoami) | Identity, scopes, expiry, and which credential is in use. |
| [`logout`](/cli/marketplace/logout) | Revoke the token on the server and remove it locally. |
| [`feature:search`](/cli/feature/search) | Older name of `marketplace:search`. |
| [`feature:info`](/cli/feature/info) | Full contract card of a feature without cloning it. |
| [`check:contracts`](/cli/check/contracts) | Verify contracts and SPL UVL constraints tell the same dependency story. |

`login`, `whoami` and `logout` are bare command names on purpose, the same
ergonomics as `docker login`. The CLI help lists them next to the
namespaced `marketplace:` commands they belong with.

## Which marketplace

| Variable | Effect |
|----------|--------|
| `SPLENT_MARKETPLACE_URL` | The registry to talk to. Defaults to `https://marketplace.splent.io`. `login`, `whoami` and `logout` also take `--registry URL`. The `--registry` option of `marketplace:index` is a different thing, the path of a `registry.toml`. |
| `SPLENT_MARKETPLACE_TOKEN` | A token from the environment. Wins over the stored one, which is what CI expects. |
| `SPLENT_CREDENTIALS` | Path of the credential store. Defaults to `<WORKING_DIR>/.splent/credentials.json`. A relative path is resolved against the current directory. |

Credentials are stored per registry, so a production marketplace and a
local one coexist. From inside `splent_cli_container` a local one answers
at `http://splent_marketplace_app_web:5000`, from the host at
`http://localhost:5818`.

The store file is always written with mode 0600. The CLI tightens its
directory to 0700 and adds a `.gitignore` holding `*` only when it is the
default `.splent` store or a directory the CLI created. An existing
directory named by `SPLENT_CREDENTIALS` is left as it is.
