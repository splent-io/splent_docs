---
layout: default
title: Testing the CLI
parent: Contributing
permalink: /contributing/testing-the-cli
nav_order: 1
---

# Testing the CLI
{: .no_toc }

How to write and run tests for `splent_cli` commands.

---

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## Overview

Testing a CLI is different from testing a library. The challenge is that commands do the following.

- read environment variables (`SPLENT_APP`, `WORKING_DIR`)
- touch the filesystem (pyproject.toml, cache, symlinks)
- call external processes (`docker`, `git`, `splent`)

The solution is **`click.testing.CliRunner`** (Click's built-in test runner) combined with `pytest`'s `tmp_path` fixture and `unittest.mock.patch`.

The key insight is that because all commands read context through the service layer (`context.workspace()`, `context.require_app()`), a single `monkeypatch.setenv("WORKING_DIR", ...)` redirects an entire command to a temporary directory. No Docker needed.

---

## Running the tests

The source lives at
[git.splent.io/splent-io/splent_cli](https://git.splent.io/splent-io/splent_cli).
From inside the Docker container, run the tests as follows.

```bash
cd /workspace/splent_cli

# Run all tests
pytest tests/ -v

# Run a specific file
pytest tests/unit/commands/product/test_product_status.py -v

# Run a specific test class or case
pytest tests/unit/commands/env/test_env_list.py::TestFilter -v
pytest tests/unit/commands/env/test_env_list.py::TestFilter::test_filter_by_prefix -v

# With coverage
pytest tests/ -v --cov=splent_cli --cov-report=term-missing
```

---

## Test structure

```
splent_cli/
  tests/
    conftest.py                          # shared fixtures (runner, workspace, product_workspace)
    integration/
      test_cli_smoke.py
    unit/
      services/
        test_context.py                  # context.workspace(), require_app(), resolve_env()
        test_compose.py                  # project_name(), resolve_file(), normalize_feature_ref()
        test_pypi_quota.py               # the PyPI new-project ledger and pacing
        ...
      utils/
        test_forge.py                    # forge host, SSH port, URL builders
        ...
      commands/
        cache/     check/     database/  env/
        feature/   marketplace/  product/  spl/  uvl/
          test_product_status.py         # product:containers
          test_product_up.py
          ...
```

---

## The three testing patterns

Every CLI command falls into one of three categories, each with its own testing approach.

### Pattern 1. Pure logic (no mocking)

Commands that are just functions with no side effects (service helpers, string transformations).

```python
from splent_cli.services.compose import project_name, normalize_feature_ref

def test_project_name_replaces_special_chars():
    assert project_name("splent_io/notes@v1.0", "prod") == "splent_io_notes_v1_0_prod"

def test_normalize_bare_name():
    assert normalize_feature_ref("splent_feature_notes") == "splent_io/splent_feature_notes"
```

### Pattern 2. Filesystem commands

Commands that read or write files (pyproject.toml, .env, cache directories).

Use `tmp_path` + `monkeypatch.setenv("WORKING_DIR", ...)`. No Docker needed.

```python
from click.testing import CliRunner
from splent_cli.commands.cache.cache_status import cache_status

def test_cache_shows_versioned_feature(tmp_path, monkeypatch):
    monkeypatch.setenv("WORKING_DIR", str(tmp_path))

    # Build a fake cache entry
    cache = tmp_path / ".splent_cache" / "features" / "splent_io" / "splent_feature_notes@v1.0.0"
    cache.mkdir(parents=True)

    result = CliRunner().invoke(cache_status, [])

    assert result.exit_code == 0
    assert "splent_feature_notes" in result.output
    assert "v1.0.0" in result.output
```

### Pattern 3. Subprocess commands

Commands that call `docker`, `git`, or other processes.

Mock `subprocess.run` to avoid needing Docker. Return a `MagicMock` with the right shape.

```python
import json
from unittest.mock import patch, MagicMock
from click.testing import CliRunner
from splent_cli.commands.product.product_containers import product_docker

def test_shows_running_containers(product_workspace):
    containers = [{"Service": "web", "State": "running", "Publishers": []}]
    mock_output = json.dumps(containers[0])

    with patch("subprocess.run", return_value=MagicMock(returncode=0, stdout=mock_output, stderr="")):
        result = CliRunner().invoke(product_docker, ["--dev"])

    assert result.exit_code == 0
    assert "web" in result.output
    assert "running" in result.output
```

---

## Shared fixtures

Defined in `tests/conftest.py`. Import them by name; pytest injects them automatically.

### `runner`

A `CliRunner` with stderr separated from stdout.

```python
def test_something(runner):
    result = runner.invoke(my_command, ["--flag"])
    assert result.exit_code == 0
```

### `workspace`

A `tmp_path` directory wired as the workspace root. Sets `WORKING_DIR`, clears `SPLENT_APP` and `SPLENT_ENV`.

```python
def test_something(workspace):
    # workspace == Path("/tmp/pytest-.../test_something0")
    # WORKING_DIR is set to str(workspace)
    (workspace / ".env").write_text("FOO=bar\n")
    ...
```

### `product_workspace`

A complete workspace with a `test_app` product. Sets `WORKING_DIR`, `SPLENT_APP=test_app`, `SPLENT_ENV=dev`. Creates pyproject.toml and docker-compose files.

```python
def test_something(product_workspace):
    # Ready to test any product:* command
    with patch("subprocess.run", ...):
        result = runner.invoke(product_up, ["--dev"])
    assert result.exit_code == 0
```

### Helper functions

```python
from tests.conftest import (
    make_cache_entry,
    make_env_file,
    make_spl_cache_entry,
    make_spl_working_copy,
    write_product_spl_pin,
)

# Write a .env file into a workspace
make_env_file(workspace, "SPLENT_APP=my_app\nSPLENT_FORGE_TOKEN=secret\n")

# Create a cache directory entry
make_cache_entry(workspace, "splent_io", "splent_feature_notes", "v1.0.0")  # versioned
make_cache_entry(workspace, "splent_io", "splent_feature_reports")         # editable

# SPL models: a working copy, a cache entry, and a product's DOI pin
make_spl_working_copy(workspace, "my_spl", uvl_text)          # splent_spl_my/
make_spl_cache_entry(workspace, "my_spl", uvl_text, version="v2")
write_product_spl_pin(workspace, "test_app", "my_spl", doi="10.5281/zenodo.1")
```

### Automatic isolation

Two `autouse` fixtures apply to every test without being named.

| Fixture | What it does |
|---------|-------------|
| `forge_env_is_clean` | Removes `SPLENT_FORGE_HOST`, `SPLENT_FORGE_SSH_HOST`, `SPLENT_FORGE_SSH_PORT`, `SPLENT_FORGE_API`, `SPLENT_FORGE_KIND` and `SPLENT_FORGE_TOKEN`, which the developer's shell or workspace `.env` might carry, then sets `SPLENT_FORGE_HOST=github.com`. The suite was written against github.com URL shapes. Tests of the `git.splent.io` default clear the variable themselves. `SPLENT_FORGE_USER` and the legacy `GITHUB_TOKEN` and `GITHUB_USER` are not removed, so unset them in your shell before running the suite. |
| `no_builtin_spl_pins` | Empties `spl_store.BUILTIN_PINS`, so the pin the CLI ships for `sample_splent_spl` does not show up in listings and resolutions a test asserts on. Tests of the built-in pin restore it themselves. |

---

## What to assert

`result` from `runner.invoke()` has three useful attributes.

| Attribute | What it contains |
|-----------|-----------------|
| `result.exit_code` | `0` = success, `1` = error, `0` with `raise SystemExit(0)` = cancelled |
| `result.output` | Everything printed to stdout (the shared `runner` fixture uses `mix_stderr=False`, so stderr is in `result.stderr`) |
| `result.exception` | The exception if the command crashed (not `SystemExit`) |

Always assert `exit_code` first. If a test fails unexpectedly, print `result.output` to debug.

```python
result = runner.invoke(my_command, ["--flag"])
print(result.output)          # see what was printed
print(result.exception)       # see if it crashed
assert result.exit_code == 0
```

---

## Testing error paths

Error paths are as important as the happy path. For every command, test the following.

```python
# Missing required env var
def test_requires_splent_app(runner, workspace):
    result = runner.invoke(product_up, ["--dev"])
    assert result.exit_code == 1
    assert "SPLENT_APP" in result.output

# Mutually exclusive flags
def test_rejects_both_dev_and_prod(runner, product_workspace):
    result = runner.invoke(product_docker, ["--dev", "--prod"])
    assert result.exit_code == 1
    assert "Cannot specify both" in result.output

# Missing file
def test_exits_when_no_env_file(runner, workspace):
    result = runner.invoke(env_list, [])
    assert result.exit_code == 1
    assert ".env" in result.output
```

---

## Adding tests for a new command

1. Create `tests/unit/commands/<group>/test_<command>.py`
2. Import the command function directly (not through the CLI entry point)
3. Use the appropriate fixture (`workspace`, `product_workspace`, or `tmp_path`)
4. Mock subprocess if the command calls external tools
5. Test, at minimum, flag validation, the happy path, and one error path

```python
from click.testing import CliRunner
from splent_cli.commands.mygroup.my_command import my_command

class TestFlagValidation:
    def test_requires_splent_app(self, runner, workspace):
        result = runner.invoke(my_command, [])
        assert result.exit_code == 1
        assert "SPLENT_APP" in result.output

class TestHappyPath:
    def test_success(self, runner, product_workspace):
        result = runner.invoke(my_command, ["--some-flag"])
        assert result.exit_code == 0
        assert "expected output" in result.output
```

---

## Documenting a new command

Every command has a reference page under `splent_cli/` in the docs repository. Title the page with the command itself (`title: feature:foo`) and it appears in the [Command index](/cli/commands) with no further step, described by the page's first paragraph. When the title is prose, as in `Doctor` or `Load (Locust)`, name the command in the front matter with `command: doctor`, or with a list such as `command: [locust, "locust:stop"]` when one page covers several.

The docs test `tests/test_command_index.py` reads the CLI sources next to the docs and fails when a command has no page, or when a page documents a command the CLI no longer has.

---

## Watch out for string substring traps

When asserting that a variable name does NOT appear in output, make sure your test variable names are not substrings of each other. For example, `"SET_VAR"` is a substring of `"UNSET_VAR"`, so `assert "SET_VAR" not in output` would fail even when `SET_VAR` itself is absent.

Use clearly distinct names like `LOADED_KEY` and `MISSING_KEY`.
