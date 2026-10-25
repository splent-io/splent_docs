"""What the docs say about auth's login throttle and the pyproject editor agrees
with the code.

Three things drift without a check.

  * ``db-upgrade.md`` quotes the refusal of ``auth0002_role`` word for word.
    The migration's message changed (it now says how the value reaches the
    environment in development and in production) and the quote did not.
  * The login throttle's settings and defaults are written in a table. The
    defaults live in the ``[tool.splent.config]`` of auth and apikeys.
  * Every command that edits a product's ``pyproject.toml`` keeps its comments
    and layout, and the page of each one, plus the page about the file
    itself, says so.

A check whose feature checkout does not sit next to the docs is skipped.
"""

from __future__ import annotations

import ast
import re
import tomllib
from pathlib import Path

import pytest
import workspace


DOCS_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = workspace.WORKSPACE

AUTH = WORKSPACE / "splent_feature_auth"
APIKEYS = WORKSPACE / "splent_feature_apikeys"
AUTH0002 = (
    AUTH
    / "src"
    / "splent_io"
    / "splent_feature_auth"
    / "migrations"
    / "versions"
    / "auth0002_role.py"
)

DB_UPGRADE = DOCS_ROOT / "splent_cli" / "database" / "db-upgrade.md"
DEPLOY = DOCS_ROOT / "splent_cli" / "product" / "product-deploy.md"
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

FENCE_RE = re.compile(r"^```[^\n]*\n(.*?)^```", re.S | re.M)
SETTING_ROW_RE = re.compile(
    r"^\|\s*`(?P<name>[A-Z_]+)`\s*\|\s*(?P<default>\d+)\s*\|", re.M
)


# ── The auth0002_role refusal ────────────────────────────────────────────────


def _render(node: ast.AST, names: dict[str, str], functions: dict) -> str:
    """The text an f-string (or a concatenation of them) evaluates to."""
    if isinstance(node, ast.Constant):
        return str(node.value)
    if isinstance(node, ast.JoinedStr):
        return "".join(_render(value, names, functions) for value in node.values)
    if isinstance(node, ast.FormattedValue):
        return _render(node.value, names, functions)
    if isinstance(node, ast.Name):
        return names[node.id]
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        return _render(functions[node.func.id], names, functions)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return _render(node.left, names, functions) + _render(
            node.right, names, functions
        )
    raise AssertionError(f"cannot render {ast.dump(node)}")


def _refusal_for_several_accounts(count: int) -> str:
    """The message auth0002_role raises for ``count`` accounts and no role."""
    tree = ast.parse(AUTH0002.read_text(encoding="utf-8"))
    names: dict[str, str] = {"existing_users": str(count)}
    functions: dict[str, ast.AST] = {}
    raised = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    names[target.id] = str(node.value.value)
        if isinstance(node, ast.FunctionDef) and node.name == "_how_to_decide":
            returns = [n for n in ast.walk(node) if isinstance(n, ast.Return)]
            functions["_how_to_decide"] = returns[0].value
        if isinstance(node, ast.FunctionDef) and node.name == "legacy_role":
            # The raise for several accounts and no role, told apart from the
            # one for a role that does not exist by how its message starts.
            for found in ast.walk(node):
                if not isinstance(found, ast.Raise):
                    continue
                message = found.exc.args[0]
                first = (
                    message.values[0] if isinstance(message, ast.JoinedStr) else None
                )
                if isinstance(first, ast.Constant) and str(first.value).startswith(
                    "auth0002_role found"
                ):
                    raised = message
    assert raised is not None, "legacy_role raises nothing any more"
    return _render(raised, names, functions)


def _quoted_refusal() -> str:
    for block in FENCE_RE.findall(DB_UPGRADE.read_text(encoding="utf-8")):
        if block.startswith("auth0002_role found"):
            return block.strip()
    raise AssertionError("db-upgrade.md no longer quotes the auth0002_role refusal")


@pytest.mark.skipif(not AUTH0002.is_file(), reason="no splent_feature_auth checkout")
def test_the_auth0002_refusal_is_quoted_as_the_migration_prints_it():
    quoted = _quoted_refusal()
    count = int(re.match(r"auth0002_role found (\d+)", quoted).group(1))
    assert quoted == _refusal_for_several_accounts(count)


def test_the_page_no_longer_says_the_refusal_leaves_out_the_merge():
    text = DB_UPGRADE.read_text(encoding="utf-8")
    assert "leaves out the merge step" not in text


# ── The login throttle's settings ────────────────────────────────────────────


def _documented_defaults() -> dict[str, int]:
    text = DEPLOY.read_text(encoding="utf-8")
    return {m["name"]: int(m["default"]) for m in SETTING_ROW_RE.finditer(text)}


def _declared(feature: Path, prefixes: tuple[str, ...]) -> dict[str, int]:
    with open(feature / "pyproject.toml", "rb") as handle:
        config = tomllib.load(handle)["tool"]["splent"]["config"]
    return {
        key: value
        for key, value in config.items()
        if key.startswith(prefixes) and isinstance(value, int)
    }


@pytest.mark.skipif(not AUTH.is_dir(), reason="no splent_feature_auth checkout")
def test_every_login_budget_of_auth_is_documented_with_its_default():
    declared = _declared(AUTH, ("AUTH_LOGIN_",))
    assert set(declared) >= {
        "AUTH_LOGIN_MAX_ATTEMPTS",
        "AUTH_LOGIN_MAX_ACCOUNT_ATTEMPTS",
        "AUTH_LOGIN_MAX_ADDRESS_ATTEMPTS",
        "AUTH_LOGIN_WINDOW_SECONDS",
    }
    documented = _documented_defaults()
    assert {key: documented.get(key) for key in declared} == declared


@pytest.mark.skipif(not APIKEYS.is_dir(), reason="no splent_feature_apikeys checkout")
def test_every_token_budget_of_apikeys_is_documented_with_its_default():
    declared = {
        key: value
        for key, value in _declared(APIKEYS, ("APIKEYS_",)).items()
        if key.endswith("_ATTEMPTS") or key == "APIKEYS_LOGIN_WINDOW_SECONDS"
    }
    assert {
        "APIKEYS_MAX_LOGIN_ATTEMPTS",
        "APIKEYS_MAX_ACCOUNT_ATTEMPTS",
        "APIKEYS_LOGIN_WINDOW_SECONDS",
    } <= set(declared)
    documented = _documented_defaults()
    assert {key: documented.get(key) for key in declared} == declared


def test_the_deploy_page_names_the_throttle_migration_and_its_fallback():
    text = DEPLOY.read_text(encoding="utf-8")
    assert "auth0003_throttle" in text
    assert "auth_throttle_failure" in text
    assert "splent db:upgrade" in text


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
