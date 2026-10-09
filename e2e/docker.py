"""The Docker resources the tutorials create, and keeping runs apart.

The docs name things the same way for every reader: the CLI container is
splent_cli_container and the tutorials' product is my_first_app, so its
containers and volumes start with my_first_app. Two workspaces cannot run
side by side under those names, and a new run must not inherit an old
database. Only these names are ever touched.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

CONTAINER = re.compile(r"^(my_first_app|splent_cli_container$)")
VOLUME = re.compile(r"^my_first_app_")
MARKER = ".splent_e2e"  # file at the root of every e2e run directory


def _lines(*cmd: str) -> list[str]:
    p = subprocess.run(cmd, capture_output=True, text=True)
    return [x for x in p.stdout.splitlines() if x.strip()]


def containers() -> list[str]:
    return [n for n in _lines("docker", "ps", "-a", "--format", "{{.Names}}") if CONTAINER.match(n)]


def volumes() -> list[str]:
    return [n for n in _lines("docker", "volume", "ls", "--format", "{{.Name}}") if VOLUME.match(n)]


def cli_owner() -> Path | None:
    """The e2e run directory the current CLI container belongs to, if any."""
    out = _lines("docker", "inspect", "splent_cli_container")
    if not out:
        return None
    try:
        labels = json.loads("\n".join(out))[0]["Config"]["Labels"] or {}
    except (ValueError, KeyError, IndexError):
        return None
    wd = labels.get("com.docker.compose.project.working_dir")
    if not wd:
        return None
    for parent in Path(wd).parents:
        if (parent / MARKER).exists():
            return parent
    return None


def conflicts() -> tuple[list[str], list[str], Path | None]:
    """(containers, volumes, e2e run they belong to or None if foreign)."""
    c, v = containers(), volumes()
    owner = cli_owner() if "splent_cli_container" in c else None
    if c and "splent_cli_container" not in c:
        owner = None  # product containers without our CLI: cannot tell
    return c, v, owner


def plan_cleanup(c: list[str], v: list[str], owner, clean_conflicts: bool):
    """What to do with the resources that use the tutorials' names.

    Returns ``(containers, volumes, refused)``: what to remove, and the names
    that block the run and must be dealt with by hand. A kept e2e run's
    resources are removed. Anything else is foreign: without --clean-conflicts
    nothing is touched, and with it only the containers go. A foreign volume
    may hold someone's data, since the workspace's own my_first_app uses the
    tutorials' names, and a run cannot start next to it either, because
    Compose would reuse it and the tutorials would write into that database.
    So the run stops and names it.
    """
    if owner:
        return c, v, []
    if not clean_conflicts:
        return [], [], c + v
    if v:
        return [], [], v
    return c, [], []


def remove(c: list[str], v: list[str], log=print, anonymous_volumes: bool = True) -> None:
    if c:
        log(f"removing containers: {', '.join(c)}")
        flags = ["-f", "-v"] if anonymous_volumes else ["-f"]
        subprocess.run(["docker", "rm", *flags, *c], capture_output=True)
    if v:
        log(f"removing volumes: {', '.join(v)}")
        subprocess.run(["docker", "volume", "rm", *v], capture_output=True)


def teardown(log=print) -> None:
    remove(containers(), volumes(), log)
