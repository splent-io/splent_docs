"""The hook slot tables in the framework pages match the real base templates.

Two pages list the ``layout.*`` slots a feature can fill. The product layout
table in ``splent_framework/template-system.md`` documents the slots of the
``base_template.html`` that ``product:create`` scaffolds, and the public shell
table in ``splent_framework/theme-system.md`` documents ``public_base.html`` in
``splent_feature_theme``. Both tables are written by hand, so a slot added to a
template stayed out of the docs (``layout.sidebar.top`` did) and a feature
author concluded the slot did not exist.

Sets of names are compared, not counts, plus the slot count the product
section states in prose. The templates are read from the sibling checkouts,
and each test is skipped when its checkout does not sit next to the docs.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import workspace


DOCS_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = workspace.WORKSPACE

PRODUCT_BASE = (
    WORKSPACE
    / "splent_cli"
    / "src"
    / "splent_cli"
    / "templates"
    / "product"
    / "product_base_template.html"
)
PUBLIC_BASE = (
    WORKSPACE
    / "splent_feature_theme"
    / "src"
    / "splent_io"
    / "splent_feature_theme"
    / "templates"
    / "public_base.html"
)

TEMPLATE_SYSTEM = DOCS_ROOT / "splent_framework" / "template-system.md"
THEME_SYSTEM = DOCS_ROOT / "splent_framework" / "theme-system.md"

# A shell may draw a slot through a macro of its own, slot("..."), as the
# scaffold's and uvlhub's do.
HOOK_CALL_RE = re.compile(
    r"""(?:get_template_hooks|render_template_hooks|\bslot)\(\s*["']([^"']+)["']\s*\)"""
)
ROW_SLOT_RE = re.compile(r"^\|\s*`(layout\.[A-Za-z0-9_.]+)`\s*\|", re.M)
WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
}


def _section(text: str, heading_re: str) -> str:
    """The body of the ``##`` section whose heading matches, up to the next one."""
    match = re.search(heading_re, text, re.M)
    assert match, f"no section matching {heading_re!r}"
    rest = text[match.end():]
    end = re.search(r"^## ", rest, re.M)
    return rest[: end.start()] if end else rest


def _template_slots(path: Path) -> set[str]:
    return {
        name
        for name in HOOK_CALL_RE.findall(path.read_text(encoding="utf-8"))
        if name.startswith("layout.")
    }


def _first_table_slots(section: str) -> set[str]:
    """``layout.*`` names in the first Markdown table of a section."""
    lines = section.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("|"))
    table = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        table.append(line)
    return set(ROW_SLOT_RE.findall("\n".join(table)))


def test_product_layout_slots_match_base_template():
    if not PRODUCT_BASE.is_file():
        pytest.skip("splent_cli checkout not next to the docs")
    real = _template_slots(PRODUCT_BASE)
    assert real, "the product base template calls no layout.* hook"

    section = _section(
        TEMPLATE_SYSTEM.read_text(encoding="utf-8"), r"^## Product layout hooks\s*$"
    )
    documented = _first_table_slots(section)
    assert documented == real, (
        "template-system.md product layout table drifted from "
        "product_base_template.html\n"
        f"  missing from the docs: {sorted(real - documented)}\n"
        f"  not in the template:   {sorted(documented - real)}"
    )

    count = re.search(r"defines (\d+|[a-z]+) standard hook slots", section)
    assert count, "the section no longer states how many slots the template has"
    stated = count.group(1)
    stated_n = int(stated) if stated.isdigit() else WORDS.get(stated)
    assert stated_n == len(real), (
        f"template-system.md says {stated} slots, the template has {len(real)}"
    )


def test_public_shell_slots_match_public_base():
    if not PUBLIC_BASE.is_file():
        pytest.skip("splent_feature_theme checkout not next to the docs")
    real = _template_slots(PUBLIC_BASE)
    assert real, "public_base.html calls no layout.* hook"

    section = _section(
        THEME_SYSTEM.read_text(encoding="utf-8"),
        r"^## \d+\. Hook slots in the public shell\s*$",
    )
    documented = _first_table_slots(section)
    assert documented == real, (
        "theme-system.md public shell table drifted from public_base.html\n"
        f"  missing from the docs: {sorted(real - documented)}\n"
        f"  not in the template:   {sorted(documented - real)}"
    )
