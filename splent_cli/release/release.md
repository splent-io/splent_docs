---
layout: default
title: Release
parent: SPLENT CLI
has_children: true
permalink: /cli/release
nav_order: 16
---

# Release

Commands for releasing SPLENT core packages (`splent_cli` and `splent_framework`) to GitHub and PyPI.

All release commands (`release:cli`, `release:framework`, `feature:release`, `product:release`) share the same pipeline from `services/release.py`: validate credentials, bump version, commit and push, tag, GitHub Release, clean build artifacts, build, and upload to PyPI. Each command adds its own specifics (contract inference for features, Docker for products).

When invoked without an explicit version, all commands run an interactive **semver wizard** that fetches the current version from GitHub and offers patch, minor, major, or cancel options.

---

## Pre-release gate (lint + tests)

Before **any** irreversible step (version bump, commit, tag push, PyPI upload), every release command runs a gate that **lints and tests the entity being released** and aborts if either fails:

- **Lint** — `ruff check` + `ruff format --check` on the entity directory (the same as [`splent lint`](/cli/testing/linter)).
- **Tests** — the entity's own test suite:

  | Command | Tests run |
  |---------|-----------|
  | `release:cli` / `release:framework` | `pytest` in the package directory |
  | `feature:release` | [`feature:test`](/cli/feature/test) |
  | `product:release` | [`product:test`](/cli/product/test) |

A failure aborts the release **with no changes made** — nothing is committed, tagged, or published. Fix the issues (try `splent lint --fix` for formatting) and re-run.

{: .warning }
> For emergencies only, every release command accepts `--skip-checks` to bypass the gate. A normal release must pass lint **and** tests.
