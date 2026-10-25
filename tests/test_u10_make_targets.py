"""The `make` pages under /cli/manage match the targets the CLI Makefiles offer.

``make help`` lists every target whose rule carries a ``## `` help comment, in
``splent_cli/Makefile`` and the files under ``splent_cli/makefiles/``. The
command index skips ``make ...`` titles when it compares pages with the Click
commands, so these tests close that gap in both directions.

* Every help target is documented. A target is covered by a page whose title
  (or ``command:`` list) is ``make <target>``, or by a heading of another make
  page that names it, as ``make cli-enter`` is covered by the ``make cli`` page.
* Every make page names a target that still exists, so a renamed target does
  not leave a dead page behind.

The Makefiles are parsed the way ``make help`` reads them; make is never run.
The tests are skipped when the CLI sources do not sit next to the docs.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import workspace


DOCS_ROOT = Path(__file__).resolve().parent.parent
MANAGE_PAGES = DOCS_ROOT / "splent_cli" / "manage"
CLI_REPO = workspace.WORKSPACE / "splent_cli"
MAKEFILES = [CLI_REPO / "Makefile", *sorted((CLI_REPO / "makefiles").glob("Makefile.*"))]

# The same pattern the help target greps for.
HELP_TARGET_RE = re.compile(r"^([a-zA-Z][a-zA-Z0-9_-]*):.*## ", re.M)
FRONT_MATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
MAKE_NAME_RE = re.compile(r"\Amake ([a-z][a-z0-9-]*)\Z")
HEADING_MAKE_RE = re.compile(r"`make ([a-z][a-z0-9-]*)`")

pytestmark = pytest.mark.skipif(
    not (CLI_REPO / "Makefile").is_file(),
    reason="splent_cli sources are not next to the docs",
)


def _front_matter(path: Path) -> dict[str, str]:
    match = FRONT_MATTER_RE.match(path.read_text(encoding="utf-8"))
    data = {}
    for line in (match.group(1) if match else "").splitlines():
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip()
    return data


def _unquote(value: str) -> str:
    return value.strip().strip("\"'")


def _page_names(front: dict[str, str]) -> list[str]:
    declared = front.get("command")
    if declared:
        if declared.startswith("["):
            return [_unquote(v) for v in declared.strip("[]").split(",")]
        return [_unquote(declared)]
    return [_unquote(front.get("title", ""))]


def help_targets() -> set[str]:
    targets = set()
    for makefile in MAKEFILES:
        targets.update(HELP_TARGET_RE.findall(makefile.read_text(encoding="utf-8")))
    return targets


def page_targets() -> dict[str, str]:
    """{target: page} for every make page under /cli/manage."""
    pages = {}
    for path in sorted(MANAGE_PAGES.glob("*.md")):
        front = _front_matter(path)
        if front.get("has_children"):
            continue
        for name in _page_names(front):
            match = MAKE_NAME_RE.match(name)
            if match:
                pages[match.group(1)] = path.name
    return pages


def heading_targets() -> set[str]:
    """Targets named in a heading of a make page (``## `make a` vs `make b```)."""
    targets = set()
    for path in sorted(MANAGE_PAGES.glob("make-*.md")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("#"):
                targets.update(HEADING_MAKE_RE.findall(line))
    return targets


def test_makefiles_declare_help_targets():
    # A broken parser would make the other tests pass vacuously.
    assert {"setup", "docker-up", "cli", "help"} <= help_targets()


def test_every_help_target_is_documented():
    covered = set(page_targets()) | heading_targets()
    missing = sorted(help_targets() - covered)
    assert not missing, (
        "make targets listed by `make help` with no page under splent_cli/manage/ "
        f"and no heading naming them: {missing}"
    )


def test_every_make_page_names_an_existing_target():
    targets = help_targets()
    dead = {t: page for t, page in page_targets().items() if t not in targets}
    assert not dead, f"make pages whose target `make help` no longer lists: {dead}"


def test_docker_up_page_lists_every_recipe_step():
    """The docker-up page walks through its recipe step by step, so a step the
    recipe gains (such as the legacy container cleanup) must appear there."""
    setup = (CLI_REPO / "makefiles" / "Makefile.setup").read_text(encoding="utf-8")
    rule = re.search(r"^docker-up:(.*)\n((?:\t.*\n)+)", setup, re.M)
    assert rule, "docker-up rule not found in Makefile.setup"
    prerequisites, recipe = rule.group(1), rule.group(2)
    page = (MANAGE_PAGES / "make-docker-up.md").read_text(encoding="utf-8")
    if "env-prepare" in prerequisites:
        assert "`env-prepare`" in page
    if "preflight_cli.sh" in recipe:
        assert "pre-flight" in page
    if "_drop-legacy-cli" in recipe:
        assert "legacy" in page.lower()
    if " up -d" in recipe:
        assert "up -d" in page
