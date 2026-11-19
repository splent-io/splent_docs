"""The pages that explain SPLENT name no feature of the catalog.

The docs describe SPLENT, its CLI, its framework and the mechanisms they
offer, not the features that happen to be in the catalog, a product line or
a product built with it. Their examples use invented features (``notes``,
``shop``, ``reports``, ``cache``...), and a page that quoted a shipped
feature's code had to follow every release of that feature. That check,
``test_u12_real_file_snippets``, compared those quotes with the real files;
with no quote left, this one keeps the catalog out instead.

A page fails when it names ``splent_feature_<name>`` and the catalog has a
feature of that name: in the workspace's cache, in its copy of the
marketplace index, or cloned at its root from a repository. A feature the
developer made in the workspace and never published, such as the tutorial's
``notes``, is not the catalog. The tutorials build runnable products from
real features, so ``tutorials/`` is left out. Without any feature in the
workspace (the CI checks out only the CLI and the framework) the test is
skipped.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import pytest
import workspace


DOCS_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = workspace.WORKSPACE

#: Where the tutorials and the site's machinery live, and nothing to check.
SKIP_DIRS = {
    "tutorials",
    "_site",
    "vendor",
    ".jekyll-cache",
    "node_modules",
    ".git",
    "tests",
    "e2e",
    "fixtures",
}

FEATURE_RE = re.compile(r"\bsplent_feature_([a-z0-9]+(?:_[a-z0-9]+)*)\b")


def _cloned(path: Path) -> bool:
    """Whether ``path`` is a clone of a repository, not a folder made here."""
    if not (path / ".git").exists():
        return False
    found = subprocess.run(
        ["git", "-C", str(path), "remote"],
        capture_output=True,
        text=True,
        timeout=30,
    )
    return found.returncode == 0 and bool(found.stdout.strip())


def _indexed() -> set[str]:
    """The repositories of the workspace's copy of the marketplace index."""
    index = WORKSPACE / ".splent_cache" / "marketplace" / "index.json"
    try:
        features = json.loads(index.read_text(encoding="utf-8")).get("features")
    except (OSError, ValueError, AttributeError):
        return set()
    return {
        entry["repo"]
        for entry in features or []
        if isinstance(entry, dict) and isinstance(entry.get("repo"), str)
    }


def _catalog() -> set[str]:
    """The names of the catalog's features this workspace knows."""
    repos = _indexed()
    repos |= {
        path.name
        for path in WORKSPACE.glob("splent_feature_*")
        if path.is_dir() and _cloned(path)
    }
    for path in (WORKSPACE / ".splent_cache" / "features").glob("*/splent_feature_*@*"):
        repos.add(path.name.split("@", 1)[0])
    return {
        repo.removeprefix("splent_feature_")
        for repo in repos
        if repo.startswith("splent_feature_")
    }


def _pages() -> list[Path]:
    pages = []
    for path in sorted(DOCS_ROOT.rglob("*.md")):
        parts = set(path.relative_to(DOCS_ROOT).parts)
        if parts & SKIP_DIRS:
            continue
        pages.append(path)
    return pages


def test_no_page_outside_the_tutorials_names_a_catalog_feature():
    catalog = _catalog()
    if not catalog:
        pytest.skip("no feature of the catalog in the workspace")
    problems = []
    for page in _pages():
        text = page.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), 1):
            for match in FEATURE_RE.finditer(line):
                if match.group(1) in catalog:
                    problems.append(
                        f"{page.relative_to(DOCS_ROOT)}:{number}  {match.group(0)}"
                    )
    assert not problems, (
        "pages that name a feature of the catalog; use an invented one\n"
        + "\n".join(problems)
    )
