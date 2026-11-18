"""Every ``splent_framework`` import the docs show resolves in the framework.

Code samples teach readers where things live. When the framework moves or
renames a module or a symbol, a sample that still imports the old path fails
the moment someone copies it. These tests collect every
``from splent_framework... import ...`` and ``import splent_framework...`` in
the pages, code blocks and prose alike, and resolve each one against the
framework sources next to the docs.

The check is static. Nothing is imported, so packages the framework only
needs for some helpers (selenium, locust) do not have to be installed. A name
resolves when the module defines it at top level (a function, a class, an
assignment or an import, also inside a top-level ``if`` or ``try``) or when
it is a submodule of the package.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

from test_docs_links import PAGES
import workspace

DOCS_ROOT = Path(__file__).resolve().parent.parent
FW_SRC = workspace.WORKSPACE / "splent_framework" / "src"

needs_framework = pytest.mark.skipif(
    not (FW_SRC / "splent_framework" / "__init__.py").is_file(),
    reason="the splent_framework sources are not next to the docs",
)

FROM_RE = re.compile(
    r"from\s+(splent_framework(?:\.\w+)*)\s+import\s+(\([^)]*\)|[^\n`]*)"
)
IMPORT_RE = re.compile(r"(?m)^\s*import\s+(splent_framework(?:\.\w+)*)")


def _names(clause: str) -> list[str]:
    clause = clause.strip()
    if clause.startswith("("):
        clause = clause.strip("()")
    names = []
    for line in clause.splitlines():
        line = line.split("#", 1)[0]
        for part in line.split(","):
            part = part.strip()
            if not part:
                continue
            name = part.split(" as ")[0].strip()
            if re.fullmatch(r"\w+", name):
                names.append(name)
            elif name == "*":
                continue
            else:
                # Prose after the import, as in "import X, so ...": stop here.
                return names
    return names


def collect_imports() -> list[tuple[str, str, str | None]]:
    """(page, module, name) for every documented import; name None for a module."""
    found = []
    for page in PAGES:
        for module, clause in FROM_RE.findall(page.body):
            for name in _names(clause):
                found.append((page.rel, module, name))
            if not _names(clause):
                found.append((page.rel, module, None))
        for module in IMPORT_RE.findall(page.body):
            found.append((page.rel, module, None))
    return found


def _module_file(module: str) -> Path | None:
    base = FW_SRC.joinpath(*module.split("."))
    if base.with_suffix(".py").is_file():
        return base.with_suffix(".py")
    if (base / "__init__.py").is_file():
        return base / "__init__.py"
    return None


def _top_level_names(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names: set[str] = set()

    def visit(body):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(node.name)
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    for sub in ast.walk(target):
                        if isinstance(sub, ast.Name):
                            names.add(sub.id)
                    # A name in __all__ is one the module hands out, also
                    # when a module __getattr__ loads it on first use.
                    if (
                        isinstance(target, ast.Name)
                        and target.id == "__all__"
                        and isinstance(node.value, (ast.List, ast.Tuple))
                    ):
                        names.update(
                            item.value
                            for item in node.value.elts
                            if isinstance(item, ast.Constant)
                            and isinstance(item.value, str)
                        )
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                names.add(node.target.id)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                for alias in node.names:
                    names.add((alias.asname or alias.name).split(".")[0])
            elif isinstance(node, ast.If):
                visit(node.body)
                visit(node.orelse)
            elif isinstance(node, ast.Try):
                visit(node.body)
                for handler in node.handlers:
                    visit(handler.body)
                visit(node.orelse)
                visit(node.finalbody)

    visit(tree.body)
    return names


def resolves(module: str, name: str | None) -> bool:
    path = _module_file(module)
    if path is None:
        return False
    if name is None:
        return True
    if name in _top_level_names(path):
        return True
    return path.name == "__init__.py" and _module_file(f"{module}.{name}") is not None


def test_imports_were_found():
    found = collect_imports()
    assert len(found) > 50, f"only {len(found)} framework imports found"


@needs_framework
def test_documented_framework_imports_resolve():
    problems = sorted(
        {
            f"{page}  from {module} import {name}" if name else f"{page}  import {module}"
            for page, module, name in collect_imports()
            if not resolves(module, name)
        }
    )
    assert not problems, (
        "documented imports the framework does not provide\n" + "\n".join(problems)
    )


@needs_framework
@pytest.mark.parametrize(
    "module,name,expected",
    [
        ("splent_framework.db", "db", True),
        ("splent_framework.services.service_locator", "service_proxy", True),
        ("splent_framework.services.service_locator", "no_such_symbol", False),
        ("splent_framework.no_such_module", None, False),
        ("splent_framework", "create_splent_app", True),
    ],
)
def test_resolves(module, name, expected):
    assert resolves(module, name) is expected


@pytest.mark.parametrize(
    "clause,expected",
    [
        ("db", ["db"]),
        ("login, logout", ["login", "logout"]),
        ("(\n    a,\n    b as c,  # why\n)", ["a", "b"]),
        ("*  # noqa: F401,F403", []),
        ("create_splent_app", ["create_splent_app"]),
    ],
)
def test_names(clause, expected):
    assert _names(clause) == expected
