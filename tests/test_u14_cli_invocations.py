"""Every ``splent ...`` line the docs show is one the CLI accepts.

A page that shows a command with an option the CLI does not have, or without
an argument it requires, sends the reader into a usage error. Unit tests of
the CLI cannot see that, and the e2e runner only executes the blocks the
tutorials mark for it. These tests read every page, collect the invocations
and check each one against the real Click signatures.

Two sources are read.

- Lines in fenced code blocks that start with ``splent`` (or with
  ``docker exec splent_cli_container splent``). They are complete commands,
  so a missing required argument counts as an error too.
- Inline code spans in prose that start with ``splent``. Prose often names a
  command without its arguments ("run `splent feature:release`"), so only
  unknown commands and unknown options count there.

A line is skipped when it carries a placeholder or shell syntax the parser
cannot judge (``<name>``, ``[--flag]``, ``a|b``, ``...``, ``$VAR``, a pipe or a
redirect), or a character outside ASCII, which only diagrams use. Text after
a ``#`` or after a run of three spaces is a comment or the description
column of printed help, not an argument. The roadmap describes commands that
do not exist yet, so it is not read. Feature-contributed groups such as ``feature:mail`` only exist at
runtime, so ``feature:<short>`` is accepted when ``splent_feature_<short>``
exists in the workspace, or when a page names that package. A product's own commands (``product:<name>``) only
exist at runtime too, so one is accepted on a page whose code declares it
with ``click.command("<name>")``.

The check runs in a subprocess, because importing ``splent_cli`` loads the
workspace ``.env`` into the environment. Nothing is executed. Click only
parses the arguments, and the command callbacks, where the product and mode
guards live, never run.

A second test reads each reference page's Usage section and checks that every
``--flag`` it documents exists on the command the page documents, and a
third checks the reverse: every option of the command, but the hidden ones,
is named on its page.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

import workspace
from test_command_index import index_entries
from test_docs_links import PAGES

DOCS_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = workspace.WORKSPACE
CLI_SRC = WORKSPACE / "splent_cli" / "src"

needs_cli = pytest.mark.skipif(
    not (CLI_SRC / "splent_cli" / "cli.py").is_file(),
    reason="the splent_cli sources are not next to the docs",
)

FENCE_OPEN_RE = re.compile(r"^\s*(```|~~~)")
INLINE_RE = re.compile(r"(?<!`)`(splent [^`]+)`(?!`)")
DOCKER_EXEC_RE = re.compile(r"^docker exec (?:-\w+ )*splent_cli_container (splent .*)$")
PROMPT_RE = re.compile(r"^(?:\$|#|>|\(\w+\)\s*\$)\s+")
#: Anything that makes a line a template or a shell construct, not a command.
UNPARSABLE_RE = re.compile(r"[<>\[\]{}|$*`]|\.\.\.|[^\x00-\x7f]")
#: Sections of the site that describe commands still to be written.
SKIP_PREFIXES = ("roadmap/",)
FLAG_RE = re.compile(r"(?<![\w-])--[a-z][a-z0-9-]*")


def _clean(line: str) -> list[str]:
    """The ``splent`` commands in one shell line, each as a string."""
    line = line.strip()
    line = PROMPT_RE.sub("", line)
    match = DOCKER_EXEC_RE.match(line)
    if match:
        line = match.group(1)
    commands = []
    for part in re.split(r"&&|\|\||;", line):
        part = part.strip()
        # A trailing comment explains the line and is not an argument.
        part = re.split(r"\s+#\s|\s{3,}", part, maxsplit=1)[0].strip()
        if part.startswith("splent ") or part == "splent":
            commands.append(part)
    return commands


def _argv(command: str) -> list[str] | None:
    if UNPARSABLE_RE.search(command):
        return None
    try:
        argv = shlex.split(command)
    except ValueError:
        return None
    argv = argv[1:]  # drop "splent"
    if not argv or argv[0].startswith("-"):
        return None
    return argv


def _fenced_lines(body: str):
    """(line number, logical line) inside fenced blocks, continuations joined."""
    in_fence = False
    fence = ""
    pending = ""
    start = 0
    for number, raw in enumerate(body.splitlines(), 1):
        opener = FENCE_OPEN_RE.match(raw)
        if opener and (not in_fence or opener.group(1) == fence):
            in_fence = not in_fence
            fence = opener.group(1)
            pending = ""
            continue
        if not in_fence:
            continue
        if raw.rstrip().endswith("\\"):
            if not pending:
                start = number
            pending += raw.rstrip()[:-1] + " "
            continue
        if pending:
            yield start, pending + raw
            pending = ""
        else:
            yield number, raw


def _prose(body: str) -> str:
    """The page without its fenced blocks, line numbers kept."""
    out, in_fence, fence = [], False, ""
    for raw in body.splitlines():
        opener = FENCE_OPEN_RE.match(raw)
        if opener and (not in_fence or opener.group(1) == fence):
            in_fence = not in_fence
            fence = opener.group(1)
            out.append("")
            continue
        out.append("" if in_fence else raw)
    return "\n".join(out)


def _body_offset(page) -> int:
    """Lines of front matter above the body, so reports name file lines."""
    text = page.path.read_text(encoding="utf-8")
    index = text.find(page.body)
    return text.count("\n", 0, index) if index > 0 else 0


def collect_invocations() -> list[tuple[str, int, list[str], bool]]:
    """(page, line, argv, complete) for every checkable invocation."""
    found = []
    for page in PAGES:
        if page.rel.startswith(SKIP_PREFIXES):
            continue
        offset = _body_offset(page)
        for number, line in _fenced_lines(page.body):
            for command in _clean(line):
                argv = _argv(command)
                if argv:
                    found.append((page.rel, number + offset, argv, True))
        for number, line in enumerate(_prose(page.body).splitlines(), 1):
            for span in INLINE_RE.findall(line):
                for command in _clean(span):
                    argv = _argv(command)
                    if argv:
                        found.append((page.rel, number + offset, argv, False))
    return found


#: Runs in a subprocess: parse each argv against the CLI's Click commands.
_PARSER = r"""
import json, sys
import click
from splent_cli.cli import cli

def params(cmd):
    names = set()
    for p in cmd.params:
        names.update(getattr(p, "opts", []))
        names.update(getattr(p, "secondary_opts", []))
    return sorted(names)

# The CLI loads its commands on demand, so ask the group, not cli.commands.
root = click.Context(cli, info_name="splent")
commands = {name: cli.get_command(root, name) for name in cli.list_commands(root)}
commands = {name: cmd for name, cmd in commands.items() if cmd is not None}

request = json.load(open(sys.argv[1]))
answers = {"invocations": [], "commands": {}}
for argv in request["invocations"]:
    name, args = argv[0], argv[1:]
    cmd = commands.get(name) or cli.get_command(root, name)
    if cmd is None:
        answers["invocations"].append(["unknown", "no such command"])
        continue
    try:
        parent = click.Context(cli, info_name="splent")
        cmd.make_context(name, list(args), parent=parent, resilient_parsing=False)
    except click.exceptions.Exit:
        answers["invocations"].append(["ok", ""])
    except click.exceptions.MissingParameter as e:
        answers["invocations"].append(["missing", e.format_message()])
    except click.exceptions.NoSuchOption as e:
        answers["invocations"].append(["option", e.format_message()])
    except click.UsageError as e:
        answers["invocations"].append(["usage", e.format_message()])
    except Exception as e:
        answers["invocations"].append(["error", repr(e)])
    else:
        answers["invocations"].append(["ok", ""])
answers["visible"] = {}
for name, cmd in commands.items():
    answers["commands"][name] = params(cmd)
    answers["visible"][name] = sorted(
        opt
        for p in cmd.params
        if isinstance(p, click.Option) and not p.hidden
        for opt in [*p.opts, *p.secondary_opts]
        if opt.startswith("--")
    )
json.dump(answers, open(sys.argv[2], "w"))
"""


@pytest.fixture(scope="module")
def parsed(tmp_path_factory):
    invocations = collect_invocations()
    tmp = tmp_path_factory.mktemp("cli_parse")
    request, answer = tmp / "request.json", tmp / "answer.json"
    request.write_text(json.dumps({"invocations": [argv for _, _, argv, _ in invocations]}))
    env = {k: v for k, v in os.environ.items() if not k.startswith("SPLENT_")}
    env["WORKING_DIR"] = str(tmp)
    env["PYTHONPATH"] = str(CLI_SRC) + os.pathsep + env.get("PYTHONPATH", "")
    result = subprocess.run(
        [sys.executable, "-c", _PARSER, str(request), str(answer)],
        cwd=tmp,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
    )
    if result.returncode != 0 or not answer.exists():
        pytest.fail(f"could not load the CLI\n{result.stderr[-3000:]}")
    data = json.loads(answer.read_text())
    return invocations, data["invocations"], data["commands"], data["visible"]


#: The feature packages the pages name, splent_feature_<short>: features the
#: docs know of, whose groups count where the features themselves are not
#: in reach (the CI checks out the CLI and the framework, not the features).
NAMED_PACKAGES = {
    match
    for page in PAGES
    for match in re.findall(r"splent_feature_[a-z0-9_]+", page.body)
} | {str(page.front.get("feature", "")) for page in PAGES}


def _feature_group_exists(name: str) -> bool:
    """feature:<short> is a group the feature contributes at runtime: one
    the workspace has, or one the docs name the package of."""
    if not name.startswith("feature:"):
        return False
    short = name.split(":", 1)[1]
    package = f"splent_feature_{short}"
    if (WORKSPACE / package).is_dir() or package in NAMED_PACKAGES:
        return True
    cache = WORKSPACE / ".splent_cache" / "features"
    return cache.is_dir() and any(cache.glob(f"*/{package}*"))


def _product_command_on_page(name: str, page: str) -> bool:
    """product:<name> is a command a product's commands.py contributes at
    runtime. A page that runs one shows its definition, so the name counts
    where the page's own code declares it."""
    if not name.startswith("product:"):
        return False
    short = re.escape(name.split(":", 1)[1])
    body = BODIES.get(page, "")
    return re.search(r"click\.command\(\s*[\"']" + short + r"[\"']", body) is not None


BODIES = {page.rel: page.body for page in PAGES}


def test_invocations_were_found():
    found = collect_invocations()
    assert len(found) > 300, f"only {len(found)} splent invocations found"


@needs_cli
def test_documented_invocations_parse(parsed):
    invocations, answers, _, _ = parsed
    problems = []
    for (page, line, argv, complete), (kind, message) in zip(invocations, answers):
        if kind == "ok":
            continue
        if kind == "unknown" and _feature_group_exists(argv[0]):
            continue
        if kind == "unknown" and _product_command_on_page(argv[0], page):
            continue
        if kind == "missing" and not complete:
            continue
        problems.append(f"{page}:{line}  splent {' '.join(argv)}\n    {message}")
    assert not problems, (
        "documented commands the CLI rejects\n" + "\n".join(problems)
    )


def _usage_flags(body: str) -> set[tuple[str | None, str]]:
    """(command, --flag) in the Usage section's code blocks and option tables.

    A flag in a code block belongs to the command its line, or the line it
    continues, names. A flag in an options table belongs to the page's own
    command, given as None.
    """
    match = re.search(r"^## Usage\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
    if not match:
        return set()
    flags: set[tuple[str | None, str]] = set()
    in_fence = False
    current: str | None = None
    for raw in match.group(1).splitlines():
        if FENCE_OPEN_RE.match(raw):
            in_fence = not in_fence
            current = None
            continue
        if in_fence:
            named = re.search(r"\bsplent ([a-z][\w:-]*)", raw)
            if named:
                current = named.group(1)
            flags.update((current, flag) for flag in FLAG_RE.findall(raw))
        elif raw.lstrip().startswith("|"):
            first_cell = raw.strip().strip("|").split("|")[0]
            flags.update((None, flag) for flag in FLAG_RE.findall(first_cell))
    return flags


def _accepted(flag: str, known: set[str]) -> bool:
    if flag in known or flag == "--help":
        return True
    # A table row may name the negative form of an `--x/--no-x` option.
    return flag.startswith("--no-") and f"--{flag[5:]}" in known


@needs_cli
def test_usage_flags_exist_on_the_command(parsed):
    _, _, commands, _ = parsed
    by_page: dict[str, set[str]] = {}
    for name, page in index_entries():
        if name.startswith("make "):
            continue
        by_page.setdefault(page, set()).add(name)
    bodies = {page.rel: page.body for page in PAGES}
    problems = []
    for page, names in sorted(by_page.items()):
        if page not in bodies or not all(n in commands for n in names):
            continue
        own = {opt for n in names for opt in commands[n]}
        for command, flag in sorted(_usage_flags(bodies[page]), key=str):
            if command in commands and command not in names:
                known, owner = set(commands[command]), command
            else:
                known, owner = own, ", ".join(sorted(names))
            if not _accepted(flag, known):
                problems.append(f"{page}  {flag}  (not an option of {owner})")
    assert not problems, (
        "Usage sections that document options the command lacks\n"
        + "\n".join(problems)
    )


@needs_cli
def test_every_option_of_a_command_is_on_its_page(parsed):
    """The other way round: an option the command has and its page never
    names is one a reader cannot find. Hidden options (kept for old scripts)
    and --help are not asked for."""
    _, _, _, visible = parsed
    problems = []
    for name, page in index_entries():
        if name.startswith("make ") or name not in visible or page not in BODIES:
            continue
        body = BODIES[page]
        named = set(FLAG_RE.findall(body))
        for option in visible[name]:
            if option == "--help" or option in named:
                continue
            # --x/--no-x is one option, named by either of its spellings.
            positive = f"--{option[5:]}" if option.startswith("--no-") else None
            if positive and positive in named:
                continue
            problems.append(f"{page}  {option}  (an option of {name})")
    assert not problems, (
        "options the CLI has that their command's page never names\n"
        + "\n".join(problems)
    )


@pytest.mark.parametrize(
    "line,expected",
    [
        ("splent product:up --dev", ["splent product:up --dev"]),
        ("$ splent db:seed  # seed it", ["splent db:seed"]),
        ("docker exec splent_cli_container splent doctor", ["splent doctor"]),
        ("splent product:select a && splent product:up", ["splent product:select a", "splent product:up"]),
        ("cd x && make setup", []),
        ("splent_feature_auth", []),
        ("  splent cache:prune             clean old versions", ["splent cache:prune"]),
    ],
)
def test_clean_finds_the_splent_commands(line, expected):
    assert _clean(line) == expected


@pytest.mark.parametrize(
    "command,expected",
    [
        ("splent feature:release splent_feature_auth --dry-run",
         ["feature:release", "splent_feature_auth", "--dry-run"]),
        ("splent feature:add <name>", None),
        ("splent feature:release [--dry-run]", None),
        ("splent product:create ...", None),
        ("splent --help", None),
        ("splent commands ──▶ your product", None),
    ],
)
def test_argv_skips_placeholders(command, expected):
    assert _argv(command) == expected
