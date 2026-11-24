---
layout: default
title: workspace:sync
parent: Workspace
grand_parent: SPLENT CLI
permalink: /cli/workspace/sync
nav_order: 2
---

# workspace:sync
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`workspace:sync` brings the whole workspace up to date in one command. It fast-forwards every checkout at the workspace root, the framework and the CLI included, and clones every feature, product line and product of the marketplace that the workspace does not hold yet.

```bash
splent workspace:sync
```

```
  workspace:sync
  ────────────────────────────────────────────────────────────
  workspace  /workspace

  Updating 9 checkout(s)
  updated  toolchain splent_framework          8c3783b → 2aeed48  (175 commit(s))
  updated  feature   splent_feature_accounts   ef88c6e → fdac4b6  (67 commit(s))
  skipped  feature   splent_feature_notes      uncommitted changes; 3 upstream commit(s) waiting
  updated  toolchain splent_cli                c47f51b → ed665ad  (371 commit(s))

  Looking for what the workspace lacks
  index      https://git.splent.io/splent-io/splent_index/raw/branch/main/index.json
  org        splent-io

  Cloning 3 repository(ies)
  cloned   feature   splent_feature_reports    ssh://git@git.splent.io:2223/splent-io/splent_feature_reports.git
  cloned   spl       splent_spl_cms            ssh://git@git.splent.io:2223/splent-io/splent_spl_cms.git
  cloned   product   diversolab_app            ssh://git@git.splent.io:2223/splent-io/diversolab_app.git

  Summary
  3 updated, 3 cloned, 5 current, 1 skipped, 0 failed
```

Run it whenever you come back to a workspace after a while. It is safe to run at any time: what it cannot update without risk, it leaves alone and tells you.

---

## Updating the checkouts
{: #updating }

Every git repository at the workspace root is fetched and, when it is behind its upstream, fast-forwarded. That covers the toolchain (`splent_framework`, `splent_cli`, `splent_docs`, `splent_claude`), the editable features, the product line working copies, the products, and any other repository you cloned there.

A checkout is left exactly as it was, and reported, when

| Shown as | Because |
|----------|---------|
| `skipped`, uncommitted changes | A tracked file has changes. Untracked files do not count |
| `skipped`, diverged | It has commits of its own and the upstream has others |
| `skipped`, HEAD is not on a branch | The checkout is on a tag or a commit, not a branch |
| `skipped`, tracks no remote branch | The branch has no upstream |
| `ahead` | It has commits of its own that are not pushed, and nothing to pull |

Nothing is merged, rebased, reset or stashed. A checkout that cannot fast-forward is yours to sort out, with `git` as usual.

### A repository the forge no longer has
{: #gone }

When a fetch fails, the command asks the checkout's forge about the repository. If the forge answers that it does not exist, the checkout is shown as `gone` instead of `failed`: the repository was deleted, or the token in the workspace `.env` cannot see it. A renamed repository is not gone, because the forge redirects to the new name and git follows.

```
  gone     feature   splent_feature_old       the forge has no git.splent.io/acme/splent_feature_old (deleted, or out of your token's reach)
  ...
  Summary
  4 updated, 0 cloned, 5 current, 0 skipped, 1 gone, 0 failed

  1 checkout(s) point at a repository the forge no longer has:
    splent_feature_old
  Each folder may be the last copy of its history. To keep it, move it out of the workspace root,
  which is the only place sync and pull look; otherwise delete it.
```

Nothing is deleted for you, because that folder may be the only copy of the history left. Move it to a folder of its own outside the root, such as `_archive/`, to keep it out of every later sync, or delete it.

Without a token, the forge gives the same answer for a private repository, so the checkout stays `failed` and the error says to set the host's token to tell the two apart.

`splent_cli` goes last, on its own, so a failure anywhere else never leaves a half-updated CLI behind. The CLI is installed in editable mode from the workspace, so the next `splent` command already runs the new version.

### When the toolchain changes its dependencies
{: #reinstall }

If the fast-forward of `splent_cli` or `splent_framework` changes its `pyproject.toml`, the command says so and prints how to install the new dependencies inside the container.

```bash
cd /workspace/splent_cli && uv pip install --system -e ../splent_framework -e ".[dev,uvl]"
```

Rebuilding the container from the host, with [`make setup-rebuild`](/cli/manage/setup-rebuild), does the same from scratch.

---

## Cloning what is missing
{: #cloning }

Each repository the workspace lacks is cloned into the workspace root with its whole history, so it is ready to work in.

| Kind | Where the list comes from |
|------|---------------------------|
| Features | Every feature of the [marketplace index](/marketplace/installing#where-the-index-comes-from), from the host each entry names |
| Product lines | The `splent_spl_<name>` repositories of the organisation whose `<name>`, or `<name>_spl`, is a product line of the index |
| Products | The repositories of the organisation whose `pyproject.toml` declares `[tool.splent] features` |

The index is read from `SPLENT_INDEX_URL`, or from SPLENT's published index when that is unset, and refreshes the workspace copy, `.splent_cache/marketplace/index.json`. When it cannot be reached, the workspace copy is used. With neither, features and product lines are not looked for and the summary says so.

The index does not list products, so they are found by reading the organisation: one request per repository that is not a feature, a product line or part of the toolchain. Archived repositories are left out, and so is a feature or a product line that is on the forge but not in the index yet.

A private repository needs the token of its host in the workspace `.env`. See [Tokens setup](/cli/tokens-setup).

Each clone tries SSH first and HTTPS after it, as [`feature:clone`](/cli/feature/clone#how-it-connects) does. When a host refuses this machine's SSH key, or cannot be connected to, the command says so once and the rest of the run clones over HTTPS.

---

## Doing less
{: #options }

```bash
splent workspace:sync --dry-run          # fetch and report, change nothing
splent workspace:sync --no-clone         # only update what is here
splent workspace:sync --no-pull          # only clone what is missing
splent workspace:sync --only feature     # features only
splent workspace:sync --only product --only spl
```

| Option | What it does |
|--------|--------------|
| `--dry-run` | Fetches every checkout and reports what is behind and what is missing, without fast-forwarding or cloning. Fetching updates the remote-tracking branches, never your files |
| `--no-clone` | Updates the checkouts that are here and clones nothing |
| `--no-pull` | Clones what is missing and leaves the checkouts as they are |
| `--only KIND` | Limits both halves to `toolchain`, `feature`, `spl` or `product`. Repeatable. Without it, repositories of no kind are updated too |
| `--org ORG` | Reads product lines and products from this organisation instead of `SPLENT_DEFAULT_ORG` (`splent-io`). Repeatable. Write `github.com/acme` for one on another host |
| `--jobs N`, `-j N` | Repositories handled at once, 8 by default |
| `--verbose`, `-v` | Lists the checkouts that were already up to date too |

`--no-clone` and `--no-pull` together leave nothing to do, so the command refuses them.

---

## Exit status

The command exits with 1 when a fetch, a fast-forward or a clone failed, for example because a host was unreachable. A skipped checkout is not a failure, and neither is a [gone](#gone) one: it exits with 0.

---

## See also

- [`feature:pull`](/cli/feature/pull), the same update for the editable features only.
- [`feature:clone`](/cli/feature/clone), to put one released version of a feature in the cache.
- [Installing features](/marketplace/installing), for installing a feature into a product.
