"""The command index (/cli/commands) lists every command the CLI has.

The index is built on every site build by ``_plugins/command_index.rb`` from
the reference pages under ``splent_cli/``. A page documents a command when its
front matter declares ``command:`` (a name or a list of names), or else when
its title is the command itself (``feature:add``, ``make setup``). These tests
apply the same rule, so they see exactly what the index will show.

What can still go wrong is the CLI and the reference drifting apart: a new
command with no page never reaches the index, and a page for a command that
was renamed or removed keeps listing it. When the CLI sources sit next to the
docs, as in a SPLENT workspace, both directions are checked against them.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest
import workspace


DOCS_ROOT = Path(__file__).resolve().parent.parent
CLI_PAGES = DOCS_ROOT / "splent_cli"
CLI_COMMANDS_DIR = workspace.WORKSPACE / "splent_cli" / "src" / "splent_cli" / "commands"

FRONT_MATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
COMMAND_TITLE_RE = re.compile(r"\A[a-z][a-z-]*(?::[a-z-]+)+\Z")
MAKE_TITLE_RE = re.compile(r"\Amake [a-z-]+\Z")
CLICK_FACTORIES = {"command", "group", "Command", "Group"}


def _front_matter(path: Path) -> dict[str, str]:
    match = FRONT_MATTER_RE.match(path.read_text(encoding="utf-8"))
    data = {}
    for line in (match.group(1) if match else "").splitlines():
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip()
    return data


def _unquote(value: str) -> str:
    return value.strip().strip("\"'")


def _names(front: dict[str, str]) -> list[str]:
    declared = front.get("command")
    if declared:
        if declared.startswith("["):
            return [_unquote(v) for v in declared.strip("[]").split(",")]
        return [_unquote(declared)]
    title = _unquote(front.get("title", ""))
    if COMMAND_TITLE_RE.match(title) or MAKE_TITLE_RE.match(title):
        return [title]
    return []


def index_entries() -> list[tuple[str, str]]:
    """(command, page) for every entry the index will show."""
    entries = []
    for path in sorted(CLI_PAGES.rglob("*.md")):
        front = _front_matter(path)
        if front.get("has_children"):
            continue
        rel = str(path.relative_to(DOCS_ROOT))
        entries.extend((name, rel) for name in _names(front))
    return entries


def _command_name(call: ast.Call) -> str | None:
    """The name a ``click.command(...)``, ``click.group(...)`` or
    ``click.Command(...)`` call gives its command, unless it is hidden."""
    func = call.func
    if not (
        isinstance(func, ast.Attribute)
        and isinstance(func.value, ast.Name)
        and func.value.id == "click"
        and func.attr in CLICK_FACTORIES
    ):
        return None
    kwargs = {k.arg: k.value for k in call.keywords if k.arg}
    hidden = kwargs.get("hidden")
    if isinstance(hidden, ast.Constant) and hidden.value is True:
        return None
    name = call.args[0] if call.args else kwargs.get("name")
    if isinstance(name, ast.Constant) and isinstance(name.value, str):
        return name.value
    return None


def cli_commands() -> set[str]:
    """Every command the CLI registers, minus the hidden ones."""
    names = set()
    for path in CLI_COMMANDS_DIR.rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            name = _command_name(node) if isinstance(node, ast.Call) else None
            # command:create writes new commands from a template; its
            # placeholder is not a command.
            if name and "{" not in name:
                names.add(name)
    return names


ENTRIES = index_entries()
INDEXED = {name for name, _ in ENTRIES if not name.startswith("make ")}

needs_cli = pytest.mark.skipif(
    not CLI_COMMANDS_DIR.is_dir(),
    reason="the splent_cli sources are not next to the docs",
)


def test_the_index_is_not_empty():
    assert len(INDEXED) > 100, f"only {len(INDEXED)} commands found under {CLI_PAGES}"


def test_no_command_is_claimed_by_two_pages():
    seen: dict[str, str] = {}
    clashes = []
    for name, page in ENTRIES:
        if name in seen:
            clashes.append(f"{name}: {seen[name]} and {page}")
        seen[name] = page
    assert not clashes, "one command, two pages\n" + "\n".join(clashes)


@needs_cli
def test_every_cli_command_is_in_the_index():
    missing = sorted(cli_commands() - INDEXED)
    assert not missing, (
        "commands with no reference page, so missing from /cli/commands. "
        "Write a page titled with the command, or add `command:` to the page "
        "that documents it\n" + "\n".join(missing)
    )


@needs_cli
def test_the_index_lists_no_command_the_cli_lacks():
    unknown = sorted(INDEXED - cli_commands())
    assert not unknown, (
        "pages for commands the CLI does not have (renamed or removed?)\n"
        + "\n".join(unknown)
    )
