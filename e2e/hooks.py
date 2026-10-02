"""What the runner does that a page cannot say for it.

Each hook is keyed by a step's data-e2e id and is kept small and labelled:
the commands themselves come from the docs. A hook can

  sub      (old, new): run the block with `old` replaced by `new`, when the
           reader's command needs a TTY the runner does not have
  stdin    feed these answers to the block's prompts
  before   callable(ctx) run before the block; returns an error or None
  after    callable(ctx, result) run after it; returns an error or None

Section hooks (SECTION_BEFORE) run before a section's first step.
"""

from __future__ import annotations

import subprocess
from pathlib import Path


def _git_head(path: Path) -> str:
    return subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()


# -- Getting Started -------------------------------------------------------

def gs_gitconfig(ctx) -> str | None:
    """GS asks the reader to make ~/.gitconfig a file. The runner does not
    touch the user's git config; it only checks the result."""
    p = Path.home() / ".gitconfig"
    if not p.is_file():
        return "~/.gitconfig is not a file: follow 'Configure Git' in Getting Started first"
    return None


def gs_sources(ctx, _res) -> str | None:
    """--cli/--framework: put the clones Getting Started made at another
    commit (a local clone's HEAD, or a ref of the forge repo)."""
    for name, src in ctx.sources.items():
        repo = ctx.shell.host_cwd / f"splent_{name}"
        if Path(src).is_dir():
            fetch, ref = str(Path(src).resolve()), _git_head(Path(src))
        else:
            fetch, ref = "origin", src
        cmd = f"git -C {repo} fetch -q {fetch} {ref} && git -C {repo} checkout -q FETCH_HEAD"
        r = ctx.shell.host(cmd, timeout=300)
        if r.code:
            return f"could not put splent_{name} at {src}: {r.output.strip()[-300:]}"
        ctx.note(f"splent_{name} at {src} ({_git_head(repo)[:7]})")
    return None


def gs_wait_cli(ctx, _res) -> str | None:
    """`make setup` ends in the container's shell once it is ready; without
    a TTY the runner starts it with `make docker-up` and waits instead."""
    if not ctx.shell.wait_cli("splent --help >/dev/null 2>&1", timeout=1200):
        return "the CLI container did not answer `splent --help` within 20 minutes"
    return None


HOOKS: dict[str, dict] = {
    "gs-clone": {"after": gs_sources},
    "gs-setup": {
        "sub": ("make setup", "make docker-up"),
        "why": "make setup = make docker-up + an interactive shell (needs a TTY)",
        "after": gs_wait_cli,
    },
}

SECTION_BEFORE = {
    "GS": gs_gitconfig,
}
