---
layout: default
title: marketplace:index
parent: Marketplace
grand_parent: SPLENT CLI
permalink: /cli/marketplace/index
nav_order: 1
---

# marketplace:index
{: .no_toc }

Build the marketplace index from feature contracts and the SPL models.

---

## Usage

```
splent marketplace:index [--org ORG]... [--repo ORG/REPO]... [--registry FILE] [--local] [--output PATH] [--no-pypi]
```

| Option | Description |
|--------|-------------|
| `--org` | Forge organisation to index. Repeatable. Defaults to `SPLENT_DEFAULT_ORG`, then `splent-io`. |
| `--repo` | Extra `org/repo` to index explicitly (third-party features outside the orgs). Repeatable. |
| `--registry` | Path to a `registry.toml` listing curated orgs/repos to index. |
| `--local` | Index the editable features and the SPL models in the workspace instead of the forge and the marketplace. No network needed for features. |
| `--output` | Write the index to this path. Defaults to `.splent_cache/marketplace/index.json`. |
| `--no-pypi` | Skip the PyPI publication check (faster). |

### Examples

Index the default org from the forge (git.splent.io unless `SPLENT_FORGE_HOST` says otherwise).

```
splent marketplace:index
```

Index the workspace offline (instant, great during development).

```
splent marketplace:index --local
```

Build the published index in CI from a curated source list.

```
splent marketplace:index --registry registry.toml --output ./public/index.json
```

## How it works

For every `splent_feature_*` repo reachable from the sources, the command
resolves the **latest semver tag**, downloads `pyproject.toml` at that tag,
and turns `[tool.splent.contract]` into an index entry. Repos without a
released tag are reported and skipped. Releasing (`feature:release`) is
what publishes a feature. The forge is the one the CLI is configured for
(git.splent.io by default, see [Tokens](/cli/tokens-setup)); set
`SPLENT_FORGE_TOKEN` (or the legacy `GITHUB_TOKEN`) to raise the API rate
limit and reach private repos. A rate limit or a refused request aborts the
build **before** anything is written, so a partial build never overwrites
a good index.

The product lines come from the marketplace, which is where an SPL is
published ([`spl:publish`](/cli/spl/publish)). The command reads every line
from the marketplace's public `GET /api/v1/spls`, at `SPLENT_MARKETPLACE_URL`
(`https://marketplace.splent.io` by default), and indexes each one at the
DOI it publishes now. The model is read by that DOI, from
`.splent_cache/spls/` or downloaded from UVLHub, so a working copy with
unpublished edits never leaks into the index. If the marketplace cannot be
read, the build stops before anything is written, as it does for the forge.

With `--local`, every SPL model the workspace knows is indexed instead.
That means the working copies at `splent_spl_*/`, the models in
`.splent_cache/spls/`, the ones the products pin by DOI and the one the CLI
ships a pin for (`sample_splent_spl`), which are downloaded on demand.

Either way each model is parsed (mandatory/optional, alternative groups,
constraints) so index consumers can reason about variability. A model that
cannot be fetched is indexed without one and warned about, never silently
dropped and never a build failure. Finally the command computes `used_by`
(reverse dependencies) and **collisions** (features providing the same
route/service/model).

The registry file passed to `--registry` is plain TOML.

```toml
[registry]
orgs  = ["splent-io"]
repos = ["some-org/splent_feature_billing"]
```

Third-party authors get listed by adding their line here through a
reviewed pull request; the marketplace never accepts pushed data.

## Consumers

`marketplace:search` (alias `feature:search`) and `feature:info` read the local index automatically.
The marketplace web app serves the same file, and the published build lives at
`https://git.splent.io/splent-io/splent_index/raw/branch/main/index.json`.
Set `SPLENT_INDEX_URL` to that URL to consume it without building locally.
The local copy in `.splent_cache/marketplace/index.json` wins whenever it
exists; the URL is fetched only when there is no copy or the consumer is run
with `--refresh`, and each fetch replaces the copy. See
[Marketplace](/cli/marketplace#the-model).
