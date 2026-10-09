"""Each reference page says when its command refuses to run.

Many commands only run in one mode. ``@context.requires_product`` and a call
to ``context.require_app()`` in the command body stop it when no product is
selected, ``@context.requires_detached`` stops it while one is, and
``@context.refuses_production`` stops it in a production deployment. A reader
who does not know this hits the refusal first and reads the page second.

These tests read the guards from the CLI sources with ``ast`` and check that
the page documenting each guarded command states the guard. The wording is
free, so each guard accepts the phrasings the pages already use.

- product: ``SPLENT_APP``, "active product", "product must be selected",
  "selected product", "a product selected" and close variants.
- detached: "detached".
- production: "production".

Pages that do not state a guard yet are listed in ``KNOWN_GAPS``. A second
test fails once such a page is fixed, so the list only ever shrinks.
"""

from __future__ import annotations

import ast
import re

import pytest

from test_command_index import (
    CLI_COMMANDS_DIR,
    DOCS_ROOT,
    _command_name,
    index_entries,
    needs_cli,
)

DECORATORS = {
    "requires_product": "product",
    "requires_detached": "detached",
    "refuses_production": "production",
}

PHRASES = {
    "product": re.compile(
        r"SPLENT_APP|active product|product (?:must be |is |to be )?selected"
        r"|selected product|a product selected|requires a product",
        re.I,
    ),
    "detached": re.compile(r"detached", re.I),
    "production": re.compile(r"production", re.I),
}

#: (command, guard) pairs whose page does not state the guard yet.
KNOWN_GAPS = {
    ("feature:git", "product"),
    ("feature:impact", "product"),
    ("feature:upgrade", "product"),
    ("product:auto-require", "product"),
    ("product:missing", "product"),
    ("product:validate", "product"),
    ("selenium", "product"),
}


def _decorator_name(node: ast.expr) -> str | None:
    if isinstance(node, ast.Attribute):
        return node.attr
    if isinstance(node, ast.Name):
        return node.id
    return None


def _calls_require_app(function: ast.FunctionDef) -> bool:
    """A call to require_app() in the command's own body, not in a helper."""
    for statement in function.body:
        for node in ast.walk(statement):
            if (
                isinstance(node, ast.Call)
                and _decorator_name(node.func) == "require_app"
            ):
                return True
    return False


def command_guards() -> dict[str, set[str]]:
    """{command: guards} for every command the CLI declares with a decorator."""
    guards: dict[str, set[str]] = {}
    for path in CLI_COMMANDS_DIR.rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            names, found = [], set()
            for decorator in node.decorator_list:
                if isinstance(decorator, ast.Call):
                    name = _command_name(decorator)
                    if name:
                        names.append(name)
                guard = DECORATORS.get(_decorator_name(decorator) or "")
                if guard:
                    found.add(guard)
            if not names:
                continue
            if _calls_require_app(node):
                found.add("product")
            for name in names:
                guards[name] = found
    return guards


def _pages() -> dict[str, str]:
    return {name: page for name, page in index_entries()}


def _missing() -> set[tuple[str, str]]:
    pages = _pages()
    missing = set()
    for name, guards in command_guards().items():
        page = pages.get(name)
        if not page or not guards:
            continue
        body = (DOCS_ROOT / page).read_text(encoding="utf-8")
        for guard in guards:
            if not PHRASES[guard].search(body):
                missing.add((name, guard))
    return missing


@needs_cli
def test_guards_were_found():
    guards = command_guards()
    for kind in ("product", "detached", "production"):
        assert any(kind in g for g in guards.values()), f"no {kind} guard found"


@needs_cli
def test_pages_state_command_guards():
    pages = _pages()
    new = sorted(_missing() - KNOWN_GAPS)
    assert not new, (
        "pages that do not say when their command refuses to run\n"
        + "\n".join(f"{pages[name]}  {name} needs: {guard}" for name, guard in new)
    )


@needs_cli
def test_known_gaps_are_still_gaps():
    fixed = sorted(KNOWN_GAPS - _missing())
    assert not fixed, (
        "these pages now state the guard, so remove them from KNOWN_GAPS\n"
        + "\n".join(f"{name}: {guard}" for name, guard in fixed)
    )


@pytest.mark.parametrize(
    "text,guard,expected",
    [
        ("An active product (`SPLENT_APP`)", "product", True),
        ("A product must be selected.", "product", True),
        ("Requires **detached mode**.", "detached", True),
        ("Refused in production.", "production", True),
        ("Builds the image.", "product", False),
    ],
)
def test_phrases(text, guard, expected):
    assert bool(PHRASES[guard].search(text)) is expected
