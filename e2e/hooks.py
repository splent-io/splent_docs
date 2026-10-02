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

import web

DEV = "http://localhost:5591"  # my_first_app's port, per Tutorial 1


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


# -- Tutorial 1 --------------------------------------------------------------

def t1_browser(ctx, _res) -> str | None:
    """Step 7: the home page, the seeded user's login, /profile/edit."""
    if err := web.wait_up(DEV):
        return err
    b = web.Browser(DEV)
    status, _, _ = b.get("/")
    if status != 200:
        return f"home page: HTTP {status}"
    if err := b.login("user1@example.com", "1234"):
        return err
    status, _, loc = b.get("/profile/edit")
    if status != 200:
        return f"/profile/edit after login: HTTP {status} {loc}"
    return None


# -- Tutorial 3 --------------------------------------------------------------

def t3_browser(ctx, _res) -> str | None:
    """Step 10: /notes/ has the sidebar link; a note can be created and
    deleted, each with its flash message."""
    import re

    if err := web.wait_up(DEV):
        return err
    b = web.Browser(DEV)
    if err := b.login("user1@example.com", "1234"):
        return err
    status, html, _ = b.get("/notes/")
    if status != 200 or "My Notes" not in html:
        return f"/notes/: HTTP {status}, 'My Notes' {'missing' if 'My Notes' not in html else 'found'}"
    if 'href="/notes/"' not in html:
        return "/notes/ has no sidebar link to /notes/"
    status, _, loc = b.form("/notes/create", {"title": "e2e note", "content": "from the e2e run"})
    if status not in (302, 303):
        return f"creating a note: HTTP {status}"
    _, html, _ = b.get("/notes/")
    if "Note created." not in html or "e2e note" not in html:
        return "after creating a note, /notes/ shows neither 'Note created.' nor the note"
    m = re.search(r'action="(/notes/(\d+)/delete)"', html)
    if not m:
        return "/notes/ shows no delete form for the new note"
    token = web.CSRF.search(html)
    status, _, _ = b.request(m.group(1), {"csrf_token": token.group(1) or token.group(2)} if token else {})
    _, html, _ = b.get("/notes/")
    if "Note deleted." not in html:
        return "deleting the note did not show 'Note deleted.'"
    return None


# -- Tutorial 5 --------------------------------------------------------------

ADMIN_PASSWORD = "e2e-Admin-2026"  # typed twice at create-user's prompts


def t5_prod_login(ctx, _res) -> str | None:
    """Step 5: sign in to production as the user just created."""
    if err := web.wait_up(DEV):
        return err
    return web.Browser(DEV).login("admin@example.com", ADMIN_PASSWORD)


def t5_dev_again(ctx, _res) -> str | None:
    """Step 7: the development app again, with its seeded user."""
    if err := web.wait_up(DEV):
        return err
    return web.Browser(DEV).login("user1@example.com", "1234")


HOOKS: dict[str, dict] = {
    "gs-clone": {"after": gs_sources},
    "gs-setup": {
        "sub": ("make setup", "make docker-up"),
        "why": "make setup = make docker-up + an interactive shell (needs a TTY)",
        "after": gs_wait_cli,
    },
    "t1-derive": {"after": t1_browser},
    "t3-status-synced": {"after": t3_browser},
    "t5-create-user": {"stdin": f"{ADMIN_PASSWORD}\n{ADMIN_PASSWORD}\n", "after": t5_prod_login},
    "t5-back-to-dev": {"after": t5_dev_again},
}

SECTION_BEFORE = {
    "GS": gs_gitconfig,
}
