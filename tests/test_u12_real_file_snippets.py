"""Code blocks headed with a real feature file agree with that file.

A Python block in the framework reference whose first line is a comment such
as ``# splent_feature_auth/hooks.py`` or
``# src/splent_io/splent_feature_auth/models.py (excerpt)`` tells the reader
"this is the code that ships". Nothing checked it, so the samples drifted: the
auth model declared ``__tablename__ = "users"`` while the real table is
``user``, and the auth ``hooks.py`` sample rendered a template the feature
does not have.

The check is a loose subset test, so an abridged excerpt still passes.

  * every ``def`` and ``class`` name in the block exists in the real file
  * every hook slot or signal name passed to ``register_template_hook``,
    ``replace_template_hook``, ``define_signal`` or ``connect_signal`` in the
    block is also passed in the real file
  * a ``__tablename__`` the block assigns is assigned in the real file

A block whose header says ``illustrative`` is not compared, and neither is a
block for a feature whose checkout does not sit next to the docs. The notes
samples (``splent_feature_notes``, ``splent_feature_notes_tags``) follow the
feature built in ``tutorials/create-feature.md``, not the shipped notes
feature, so they are left out on purpose. A header that names a file the
checkout does not have fails, because it points the reader at nothing.

Only the pages under ``splent_framework/`` are checked.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest
import workspace


DOCS_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = workspace.WORKSPACE
PAGES_DIR = DOCS_ROOT / "splent_framework"

#: Samples that mirror the tutorial's feature rather than the shipped one.
TUTORIAL_BACKED = {"notes", "notes_tags"}

PY_BLOCK_RE = re.compile(r"^```python[^\n]*\n(.*?)^```", re.S | re.M)
HEADER_RE = re.compile(
    r"^#\s+(?:src/(?P<org>[a-z_]+)/)?splent_feature_(?P<feat>[a-z0-9_]+)/"
    r"(?P<rest>[A-Za-z0-9_/]+\.py)(?P<tail>.*)$"
)
NAMED_CALL_RE = re.compile(
    r"""(?:register_template_hook|replace_template_hook|define_signal|connect_signal)"""
    r"""\(\s*["']([^"']+)["']"""
)
TABLENAME_RE = re.compile(r"""__tablename__\s*=\s*["']([^"']+)["']""")
DEF_RE = re.compile(r"^\s*(?:async\s+)?(?:def|class)\s+(\w+)", re.M)


def _defined_names(source: str) -> set[str]:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        # An excerpt with "..." in odd places; fall back to the text.
        return set(DEF_RE.findall(source))
    return {
        node.name
        for node in ast.walk(tree)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
    }


def _named_literals(source: str) -> set[str]:
    found = {f"call {name}" for name in NAMED_CALL_RE.findall(source)}
    found |= {f"__tablename__ = {name!r}" for name in TABLENAME_RE.findall(source)}
    return found


def _headed_blocks():
    """(page, header, feature, path in the feature, block) for every headed block."""
    for page in sorted(PAGES_DIR.rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        for block in PY_BLOCK_RE.finditer(text):
            body = block.group(1)
            first = body.splitlines()[0] if body.strip() else ""
            match = HEADER_RE.match(first)
            if not match or "illustrative" in match.group("tail"):
                continue
            yield (
                page.relative_to(DOCS_ROOT).as_posix(),
                first,
                match.group("feat"),
                match.group("org") or "splent_io",
                match.group("rest"),
                body,
            )


def _real_file(feature: str, org: str, rest: str) -> Path | None:
    root = WORKSPACE / f"splent_feature_{feature}"
    for candidate in (root / "src" / org / f"splent_feature_{feature}" / rest, root / rest):
        if candidate.is_file():
            return candidate
    return None


def test_real_file_snippets_match_sources():
    checked = 0
    problems = []
    for page, header, feature, org, rest, body in _headed_blocks():
        if feature in TUTORIAL_BACKED:
            continue
        if not (WORKSPACE / f"splent_feature_{feature}").is_dir():
            continue
        real = _real_file(feature, org, rest)
        if real is None:
            problems.append(f"{page}: {header!r} names a file the checkout does not have")
            continue
        source = real.read_text(encoding="utf-8")
        checked += 1
        missing = sorted(_defined_names(body) - _defined_names(source))
        if missing:
            problems.append(f"{page}: {header!r} defines {missing}, not in {real.name}")
        extra = sorted(_named_literals(body) - _named_literals(source))
        if extra:
            problems.append(f"{page}: {header!r} uses {extra}, not in {real.name}")

    if checked == 0:
        pytest.skip("no feature checkout next to the docs")
    assert not problems, "samples headed with a real file drifted\n" + "\n".join(problems)
