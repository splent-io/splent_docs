"""The pages that explain SPLENT name no feature of the catalog.

The docs describe SPLENT, its CLI, its framework and the mechanisms they
offer, not the features that happen to be in the catalog, a product line or
a product built with it. Their examples use invented features (``notes``,
``shop``, ``reports``, ``cache``...), and a page that quoted a shipped
feature's code had to follow every release of that feature. That check,
``test_u12_real_file_snippets``, compared those quotes with the real files;
with no quote left, this one keeps the catalog out instead.

A page fails when it names ``splent_feature_<name>`` and a feature of that
name sits in the workspace, at its root or in its cache, which is where the
catalog's features are cloned. The tutorials build runnable products from
real features, so ``tutorials/`` is left out. Without any feature in the
workspace (the CI checks out only the CLI and the framework) the test is
skipped.
"""

from __future__ import annotations

import re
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


def _catalog() -> set[str]:
    """The names of the features cloned in the workspace."""
    names = {
        path.name.removeprefix("splent_feature_")
        for path in WORKSPACE.glob("splent_feature_*")
        if path.is_dir()
    }
    for path in (WORKSPACE / ".splent_cache" / "features").glob("*/splent_feature_*@*"):
        names.add(path.name.split("@", 1)[0].removeprefix("splent_feature_"))
    return names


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
