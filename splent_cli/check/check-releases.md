---
layout: default
title: check:releases
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/releases
nav_order: 11
---

# check:releases
{: .no_toc }

Reports where the forge and PyPI disagree for every releasable package in the workspace, features, `splent_cli`, `splent_framework` and products alike. It only reads, and [`release:resume`](/cli/release/resume) repairs what it finds.

---

## Example

```
splent check:releases

  Release channels for 24 package(s)
  ------------------------------------------------------------------
  [OK] splent_feature_shop: 12 version(s) on both channels
  [X] splent_feature_recipes
      1 tag(s) not on PyPI: v0.2.1
  [!] splent_feature_gallery: the forge is rate limiting this token
  [.] splent_feature_notes: never released

  ------------------------------------------------------------------
  1 package(s) tagged but not on PyPI
    splent_feature_recipes  v0.2.1

  Finish the newest one of each without bumping the version with
    splent release:resume splent_feature_recipes

  1 package(s) could NOT be checked, so this report does not cover them
    splent_feature_gallery  the forge is rate limiting this token
  Not knowing is not the same as being in sync. Fix the access and run this again.
```

It exits non zero when anything diverged or could not be checked.

## Options

| Option | Description |
|--------|-------------|
| `--feature NAME` | Check one package. A bare name becomes `splent_feature_<name>`. A name that matches nothing exits 1 with `No package named <name> (looked for splent_feature_<name> too).`, or `No package named <name> in the workspace.` for a full name starting with `splent_`. |
| `--no-core` | Skip `splent_cli` and `splent_framework`. |
| `--no-products` | Skip products. |
| `--divergent-only` | Print only the packages with a problem. |

---

## What it reports

Every directory with a `pyproject.toml` is a package. Each lands in one bucket.

| Bucket | Meaning |
|--------|---------|
| Tagged but not on PyPI | A git tag whose version never reached PyPI |
| On PyPI with no tag | A published version whose source nobody can find |
| Tagged with no release on the forge | The tag exists, the forge release was never created |
| Could not be checked | The forge or PyPI did not answer. Listed by name with the reason |
| Nothing to compare | The package has no `origin` remote |

- The third bucket is checked for every tag, from one listing of the releases, so a broken version stays visible behind a good one released after it.
- Versions compare on the number, so `v1.2.3` and `1.2.3` are the same release. Each channel keeps its own spelling in the output.
- A package that declares `channels = ["forge"]` in `[tool.splent.release]` (`["github"]` means the same) is checked against the forge only and reported as `forge only by declaration`.
- A failed lookup is never read as "no tags" or "nothing published". It goes to its own bucket and makes the run exit non zero.

Tags and releases come from the configured forge, [git.splent.io](https://git.splent.io) by default, which the output calls "the forge" whatever the host.

## Requirements

- A token is optional, but without one the forge rate limits the listing quickly and private repositories are invisible. The token resolves as in [`check:forge`](/cli/check/github), `SPLENT_FORGE_TOKEN` first and `GITHUB_TOKEN` as a fallback. Without one every run ends with the line below, naming `GITHUB_TOKEN` when `SPLENT_FORGE_HOST=github.com`.
  ```
    Set SPLENT_FORGE_TOKEN to avoid rate limits on this command.
  ```

## See also

- [`release:resume`](/cli/release/resume). Finishes what this reports
- [`check:pypi`](/cli/check/pypi). Whether the PyPI credentials work at all
