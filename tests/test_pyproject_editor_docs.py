"""Every command that edits a product's ``pyproject.toml`` says it keeps the
file's comments and layout, and so does the page about the file.

The file used to check, too, what the docs said about one feature's login
throttle and one of its migrations, against that feature's code. The docs
name no feature of the catalog any more, so those pages teach the same
mechanisms with invented features and those checks went.
"""

from __future__ import annotations

from pathlib import Path

import pytest


DOCS_ROOT = Path(__file__).resolve().parent.parent

PYPROJECT_PAGE = DOCS_ROOT / "foundations" / "sources-of-truth" / "pyproject.md"

#: The pages of the commands that edit a product's pyproject.toml.
EDITING_COMMAND_PAGES = [
    "splent_cli/feature/feature-add.md",
    "splent_cli/feature/feature-attach.md",
    "splent_cli/feature/feature-detach.md",
    "splent_cli/feature/feature-remove.md",
    "splent_cli/feature/feature-pin.md",
    "splent_cli/feature/feature-unlock.md",
    "splent_cli/feature/feature-rename.md",
    "splent_cli/product/product-auto-require.md",
    "splent_cli/product/product-configure.md",
]


# ── The pyproject editor ─────────────────────────────────────────────────────


@pytest.mark.parametrize("page", EDITING_COMMAND_PAGES)
def test_each_command_that_edits_the_pyproject_says_it_keeps_the_layout(page):
    text = (DOCS_ROOT / page).read_text(encoding="utf-8")
    assert "Comments, blank lines, key order and quote style stay" in text


def test_the_pyproject_page_says_commands_keep_comments_and_layout():
    text = PYPROJECT_PAGE.read_text(encoding="utf-8")
    assert "Comments, blank lines, key order and quote style stay" in text
    for page in EDITING_COMMAND_PAGES:
        slug = "/cli/" + page.split("/", 1)[1].removesuffix(".md").replace(
            "feature/feature-", "feature/"
        ).replace("product/product-", "product/")
        assert f"({slug})" in text, f"{slug} is not linked"
