---
layout: default
title: Doctor
parent: SPLENT CLI
permalink: /cli/doctor
nav_order: 3
---

# doctor
{: .no_toc }

`doctor` diagnoses workspace consistency and the feature cache state. It runs a series of checks to detect common problems before they become runtime errors.
{: .fs-4 .fw-300 }

Typical use cases:
{: .fs-4 .fw-300 }

- SPLENT fails to start after switching products
- Features are declared but not found at runtime
- Cache is corrupted or incomplete
- Symlinks between the product and `.splent_cache` are broken
- CLI and Framework versions are incompatible
- Editable features have uncommitted changes
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

# Usage

```bash
splent doctor
```

# Exit codes

- 0: all checks passed
- 2: one or more checks failed (workspace should be fixed)

# What it checks

The command runs eight phases.

## Phase 1: Environment

Validates the basic runtime and workspace context:

- Python version
- `WORKING_DIR` is explicitly set (warns if using the `/workspace` fallback)
- `.env` file exists in the workspace root
- Installed versions of `splent_cli` and `splent_framework` and major-version compatibility
- `SPLENT_APP` is set and the product folder exists
- Detects whether the product uses `src/` layout or flat layout
- `GITHUB_TOKEN` is set (warns if missing — required for releases and private repos)
- `PYPI_TOKEN` / `TWINE_PASSWORD` is set (warns if missing — required for PyPI publishing)

Common failures:

- `SPLENT_APP` not set
- App folder not found
- Version mismatch: CLI=... / Framework=...

## Phase 2: pyproject.toml

Validates that the active product has a valid `pyproject.toml`:

- Ensures the file exists
- Ensures it parses correctly

This phase is critical. If it fails, the command stops early.

{: .note }
If `SPLENT_APP` is not set or `pyproject.toml` is missing/invalid, `doctor` exits immediately with code 2.

## Phase 3: Dependencies

Checks whether the dependencies declared in `[project].dependencies` are installed in the current Python environment.

Reports missing packages (based on installed distribution metadata). Version specifiers (`==`, `>=`, etc.) are stripped before the lookup.

Common failure:

- `Missing: flask, redis, ...`

## Phase 4: Features & cache

Reads the list of features declared under `[project.optional-dependencies].features` and verifies their presence in `.splent_cache/features/`.

For every declared feature, it checks:

- the cache folder exists: `org/feature@version` (versioned) or `org/feature` (editable)
- the Python package structure exists: `src/<org>/<feature>`
- `pyproject.toml` exists inside the cached feature (warn if missing)

Results:

- OK: feature exists and looks well-formed in cache
- WARN: no features declared (valid — not all products use external features)
- WARN: cache exists but `pyproject.toml` is missing
- FAIL: cache entry missing or malformed

## Phase 5: Symlink validation

Validates that the product's `features/` directory contains correct symlinks pointing to the cache for versioned features.

Expected layout:

```
<product>/features/<namespace>/<feature>@<version>  →  <workspace>/.splent_cache/features/<namespace>/<feature>@<version>
```

Checks performed:

- the symlink exists inside the product
- the path is actually a symlink (not a folder/file)
- the symlink target exists in `.splent_cache`

Common failures:

- Missing symlink: `<product>/features/...`
- Expected symlink but found directory/file
- Broken symlink → target missing

## Phase 6: Feature pip install

For each editable feature (declared without `@version`), checks that the package is installed in the current Python environment using distribution metadata.

Common failure:

- `splent_feature_auth not installed — run: pip install -e .splent_cache/features/.../splent_feature_auth`

## Phase 7: Editable feature git status

For each editable feature found in cache, runs `git status --porcelain` in its directory to detect uncommitted changes.

Results:

- OK: working tree is clean
- WARN: feature has uncommitted changes
- WARN: not a git repo or git not available

{: .note }
Versioned snapshots (cloned with `--depth 1`) are skipped — only editable clones are checked.

## Phase 8: UVL

If the product's `pyproject.toml` declares a `[tool.splent.uvl]` section, verifies:

- the `.uvl` file referenced by `file` exists (checked in the product root and in `uvl/`)
- `mirror` is set
- `doi` is set

Common failure:

- `UVL file not found: sample_splent_app.uvl`

# Feature naming rules (as interpreted by `doctor`)

Declared feature strings can be expressed as:

- `feature_name@v1.2.3` (defaults to org `splent_io`)
- `org/feature_name@v1.2.3`
- `feature_name` (editable; checked against cache and pip)
- `org/feature_name` (editable; checked against cache and pip)

For cache and symlink paths, the org/namespace is normalized: `-` and `.` are converted to `_`.

# Output and summary

At the end, `doctor` prints a summary:

- number of OK checks
- number of warnings
- number of failures

If there is at least one failure, it exits with code 2. Warnings do not affect the exit code.

# Recommended workflow

When something feels "off" in your workspace (features not loading, import errors, broken cache), run:

```
splent doctor
```

Then fix issues in this order:

1. Ensure `WORKING_DIR` and `SPLENT_APP` point to the right locations
2. Fix `pyproject.toml` parsing errors
3. Install missing dependencies
4. Rebuild or restore the feature cache (`feature:clone`, `feature:attach`)
5. Regenerate symlinks (if applicable in your workflow)
6. Install editable features (`pip install -e .splent_cache/features/...`)
7. Commit or discard changes in dirty editable features
8. Ensure the `.uvl` file is present if UVL is configured
