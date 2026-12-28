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

`workspace:sync` brings the whole workspace up to date. It fast-forwards every checkout at the workspace root, the framework and the CLI included, and clones every feature, product line and product of the marketplace the workspace lacks.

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
  cloned   feature   splent_feature_reports    ssh://git@git.splent.io:443/splent-io/splent_feature_reports.git
  cloned   spl       splent_spl_cms            ssh://git@git.splent.io:443/splent-io/splent_spl_cms.git
  cloned   product   lab_app                   ssh://git@git.splent.io:443/splent-io/lab_app.git

  Summary
  3 updated, 3 cloned, 5 current, 1 skipped, 0 failed
```

It is safe to run at any time. What it cannot fast-forward, it leaves alone and reports. Nothing is merged, rebased, reset or stashed.

---

## Options
{: #options }

| Option | What it does |
|--------|--------------|
| `--dry-run` | Fetches and reports what is behind and what is missing. Your files do not change |
| `--no-clone` | Only updates the checkouts that are here |
| `--no-pull` | Only clones what is missing. Refused together with `--no-clone` |
| `--only KIND` | Only `toolchain`, `feature`, `spl` or `product`. Repeatable, as `--only product --only spl` |
| `--org ORG` | Reads product lines and products from this organisation instead of `SPLENT_DEFAULT_ORG` (`splent-io`). Repeatable. Write `github.com/acme` for one on another host |
| `--jobs N`, `-j N` | Repositories handled at once, 8 by default and 32 at most |
| `--verbose`, `-v` | Lists the checkouts that were already up to date too |

It exits 1 when a fetch, a fast-forward or a clone failed. A skipped or [gone](#gone) checkout is not a failure.

---

## Updating the checkouts
{: #updating }

It updates every git repository at the workspace root, those of no SPLENT kind included. `splent_cli` goes last, and the next `splent` command runs the new version.

| Shown as | Because |
|----------|---------|
| `skipped`, uncommitted changes | A tracked file has changes. Untracked files do not count |
| `skipped`, diverged | It has commits of its own and the upstream has others |
| `skipped`, HEAD is not on a branch | The checkout is on a tag or a commit |
| `skipped`, tracks no remote branch | The branch has no upstream |
| `ahead` | It has commits that are not pushed, and nothing to pull |

### A repository the forge no longer has
{: #gone }

A checkout is `gone` when its forge answers that the repository does not exist. It was deleted, or the token in the workspace `.env` cannot see it. A renamed repository is not gone, because the forge redirects to the new name.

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

{: .warning }
> That folder may be the only copy of the history left. To keep it, move it to a folder outside the root, such as `_archive/`. Otherwise delete it.

Without a token, the forge gives the same answer for a private repository. The checkout then stays `failed`, and the error says to set the host's token.

### When the toolchain changes its dependencies
{: #reinstall }

If the update changes the `pyproject.toml` of `splent_cli` or `splent_framework`, the command prints how to install the new dependencies inside the container.

```bash
cd /workspace/splent_cli && uv pip install --system -e ../splent_framework -e ".[dev,uvl]"
```

[`make setup-rebuild`](/cli/manage/setup-rebuild), from the host, does the same from scratch.

---

## Cloning what is missing
{: #cloning }

Each repository is cloned into the workspace root with its whole history.

| Kind | Where the list comes from |
|------|---------------------------|
| Features | Every feature of the [marketplace index](/marketplace/installing#where-the-index-comes-from), from the host each entry names |
| Product lines | The `splent_spl_<name>` repositories of the organisation whose `<name>`, or `<name>_spl`, is a product line of the index |
| Products | The repositories of the organisation whose `pyproject.toml` declares `[tool.splent] features` |

- The index is read from `SPLENT_INDEX_URL`, or from SPLENT's published one, and refreshes the workspace copy, `.splent_cache/marketplace/index.json`. When it cannot be reached, the copy is used. With neither, features and product lines are not looked for and the summary says so.
- Archived repositories are left out, and so is a feature or a product line that is not in the index yet.
- A private repository needs the token of its host in the workspace `.env`. See [Tokens setup](/cli/env/tokens).
- It tries SSH first and HTTPS after it, as [`feature:clone`](/cli/feature/clone#how-it-connects) does.

---

## See also

- [`feature:pull`](/cli/feature/pull) updates the editable features only.
- [Installing features](/marketplace/installing) explains how to install a feature into a product.
