"""A catalog page lists what its feature declares, no more and no less.

Each page under ``catalog/`` that documents one feature names it in its front
matter (``feature: splent_feature_dataset``). Its Parameters table and its
Commands table are written from the feature's ``pyproject.toml``: the keys of
``[tool.splent.config_schema]`` and the commands of
``[tool.splent.contract.provides]``. A parameter or a command added to the
feature, or taken out of it, leaves the page behind without anything failing,
so these tests compare the two when the feature's checkout sits next to the
docs, as in a SPLENT workspace.

A command whose help starts with "Example command" is the scaffold's
placeholder, which a page does not list.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

from test_docs_links import PAGES
import workspace

DOCS_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = workspace.WORKSPACE

CATALOG = [p for p in PAGES if p.rel.startswith("catalog/") and p.front.get("feature")]
PARAM_ROW_RE = re.compile(r"^\|\s*`([A-Z][A-Z0-9_]*)`\s*\|", re.M)


def _section(body: str, heading: str) -> str | None:
    match = re.search(rf"^## {heading}\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
    return match.group(1) if match else None


def _declared(feature: str) -> tuple[set[str], set[str]] | None:
    pyproject = WORKSPACE / feature / "pyproject.toml"
    if not pyproject.is_file():
        return None
    splent = tomllib.loads(pyproject.read_text(encoding="utf-8"))["tool"]["splent"]
    provides = splent.get("contract", {}).get("provides", {})
    helps = provides.get("commands_help", {})
    commands = {
        name
        for name in provides.get("commands", [])
        if not helps.get(name, {}).get("help", "").startswith("Example command")
    }
    return set(splent.get("config_schema", {})), commands


def test_the_catalog_has_feature_pages():
    assert len(CATALOG) >= 10, f"only {len(CATALOG)} catalog pages name their feature"


@pytest.mark.parametrize("page", CATALOG, ids=lambda p: p.rel)
def test_the_page_lists_the_features_parameters(page):
    declared = _declared(page.front["feature"])
    if declared is None:
        pytest.skip(f"no {page.front['feature']} checkout next to the docs")
    params, _ = declared
    section = _section(page.body, "Parameters")
    documented = set(PARAM_ROW_RE.findall(section or ""))
    assert documented == params, (
        f"{page.rel}: the Parameters table and [tool.splent.config_schema] differ\n"
        f"  not on the page: {sorted(params - documented)}\n"
        f"  not in the schema: {sorted(documented - params)}"
    )


@pytest.mark.parametrize("page", CATALOG, ids=lambda p: p.rel)
def test_the_page_lists_the_features_commands(page):
    declared = _declared(page.front["feature"])
    if declared is None:
        pytest.skip(f"no {page.front['feature']} checkout next to the docs")
    _, commands = declared
    short = page.front["feature"].removeprefix("splent_feature_")
    section = _section(page.body, "Commands") or ""
    row = re.compile(rf"^\|\s*`splent feature:{re.escape(short)} ([a-z][a-z0-9-]*)", re.M)
    documented = set(row.findall(section))
    assert documented == commands, (
        f"{page.rel}: the Commands table and the contract's commands differ\n"
        f"  not on the page: {sorted(commands - documented)}\n"
        f"  not in the contract: {sorted(documented - commands)}"
    )
