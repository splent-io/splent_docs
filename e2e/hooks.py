"""What the runner does that a page cannot say for it.

Each hook is keyed by a step's data-e2e id and is kept small and labelled:
the commands themselves come from the docs. A hook can

  sub      (old, new): run the block with `old` replaced by `new`, when the
           reader's command needs a TTY the runner does not have
  stdin    feed these answers to the block's prompts
  before   callable(ctx) run before the block; returns an error or None
  after    callable(ctx, result) run after it; returns an error or None
  expect_fix  callable(ctx, text) -> text: adjust a docs output block
           before comparing (only for values that differ by design)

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

def _create_and_delete_note(b, title: str) -> str | None:
    """Create a note through /notes/create, then delete it, checking each
    flash message. Shared by Tutorials 3 and 6."""
    import re

    status, _, _ = b.form("/notes/create", {"title": title, "content": "from the e2e run"})
    if status not in (302, 303):
        return f"creating a note: HTTP {status}"
    _, html, _ = b.get("/notes/")
    if "Note created." not in html or title not in html:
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


def t3_browser(ctx, _res) -> str | None:
    """Step 10: /notes/ has the sidebar link; a note can be created and
    deleted, each with its flash message."""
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
    return _create_and_delete_note(b, "e2e note")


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


# -- Tutorial 6 --------------------------------------------------------------

# Step 2 describes the wizard's answers in prose: notes (8), model 1,
# service 1, Enter for templates, hooks and routes, then Y to write.
T6_REFINE_ANSWERS = "8\n1\n1\n\n\n\nY\n"


def _migration_ops(text: str, fn: str) -> list[str]:
    """The op calls in one function of a migration file, without the
    batch_alter_table context that some renderings wrap them in."""
    import re

    m = re.search(rf"^def {fn}\(\).*?(?=^def |\Z)", text, re.S | re.M)
    body = m.group(0) if m else ""
    return [op for op in re.findall(r"\b(?:op|batch_op)\.(\w+)\(", body)
            if op != "batch_alter_table"]


def check_refiner_migration(text: str, name: str) -> str | None:
    """The refiner's migration adds tags to notes and drops it, nothing else.

    Framework 1.16.1 scopes a refiner's autogenerate to the columns its
    mixins inject. Anything more here (create_table, another column of
    notes) means the scope regressed."""
    import re

    up, down = _migration_ops(text, "upgrade"), _migration_ops(text, "downgrade")
    if up != ["add_column"] or down != ["drop_column"]:
        return (f"{name}: upgrade() should only add a column and downgrade() only "
                f"drop it, found upgrade {up} and downgrade {down}")
    for word in ("notes", "tags"):
        if not re.search(rf"[\'\"]{word}[\'\"]", text):
            return f"{name}: no {word!r} in the migration"
    return None


def t6_migration_check(ctx, _res) -> str | None:
    """Step 6: the migration a plain db:migrate generated for the refiner
    holds only the injected tags column (its revision id is random)."""
    versions = (ctx.shell.workspace / "splent_feature_notes_tags/src/splent_io"
                / "splent_feature_notes_tags/migrations/versions")
    files = sorted(versions.glob("*_add_tags_column_to_notes.py"))
    if len(files) != 1:
        return f"expected one *_add_tags_column_to_notes.py in {versions}, found {len(files)}"
    if err := check_refiner_migration(files[0].read_text(), files[0].name):
        return err
    ctx.log(f"# runner: {files[0].name} only adds and drops notes.tags")
    return None


def t6_browser(ctx, _res) -> str | None:
    """Step 9: /notes/ still works, a note can still be created and deleted
    with the tags column in place, and /tag/work answers with no notes.

    The notes routes still hold the NotesService they built at import (Step 9
    says so), so this guards that the refinement does not break the base
    create/delete; it cannot tell which service class handled the request."""
    if err := web.wait_up(DEV):
        return err
    b = web.Browser(DEV)
    if err := b.login("user1@example.com", "1234"):
        return err
    status, _, _ = b.get("/notes/")
    if status != 200:
        return f"/notes/ with notes_tags: HTTP {status}"
    if err := _create_and_delete_note(b, "e2e note with notes_tags"):
        return f"with notes_tags: {err}"
    status, html, _ = b.get("/tag/work")
    if status != 200 or "No notes with this tag." not in html:
        return f"/tag/work: HTTP {status}, 'No notes with this tag.' not shown"
    return None


# -- Tutorial 7 --------------------------------------------------------------

NOTES_TPL = "splent_feature_notes/src/splent_io/splent_feature_notes/templates/notes"


def _insert(ctx, rel: str, snippet: str, anchor: str, after: bool):
    """Put a slot snippet next to the line holding anchor, at its indent,
    where Step 2 says to put it."""
    path = ctx.shell.workspace / rel
    lines = path.read_text().split("\n")
    hits = [i for i, x in enumerate(lines) if anchor in x]
    if len(hits) != 1:
        return f"{rel}: expected one line with {anchor!r}, found {len(hits)}"
    i = hits[0]
    indent = lines[i][: len(lines[i]) - len(lines[i].lstrip())]
    block = [indent + x if x.strip() else x for x in snippet.rstrip("\n").split("\n")]
    at = i + 1 if after else i
    lines[at:at] = block
    path.write_text("\n".join(lines))
    ctx.log(f"# runner: slot put {'after' if after else 'above'} {anchor!r} in {rel}")
    return None


def t7_before_list(ctx, snippet):  # "right above {% if notes %}"
    return _insert(ctx, f"{NOTES_TPL}/index.html", snippet, "{% if notes %}", after=False)


def t7_note_extra(ctx, snippet):  # "right after the <p> that shows note.content"
    return _insert(ctx, f"{NOTES_TPL}/index.html", snippet, "note.content", after=True)


def t7_form_extra(ctx, snippet):  # "inside the <form>, right above the Cancel link"
    return _insert(ctx, f"{NOTES_TPL}/create.html", snippet, ">Cancel</a>", after=False)


# Step 3, Option A: overwrite y, then Tutorial 6's answers (6, 1, 1, Enter
# for templates), the hook slots 1 2 3 the docs show, Enter for hooks to
# override and for routes, Y to write.
T7_REFINE_ANSWERS = "y\n6\n1\n1\n\n1 2 3\n\n\nY\n"


def _tags_ui(ctx, present: bool) -> str | None:
    if err := web.wait_up(DEV):
        return err
    b = web.Browser(DEV)
    if err := b.login("user1@example.com", "1234"):
        return err
    _, html, _ = b.get("/notes/create")
    if ('name="tags"' in html) != present:
        return f"/notes/create {'lacks' if present else 'still has'} the Tags field"
    if not present:
        return None
    status, _, _ = b.form("/notes/create", {"title": "tagged", "content": "e2e", "tags": "work, important"})
    if status not in (302, 303):
        return f"creating a tagged note: HTTP {status}"
    _, html, _ = b.get("/notes/")
    if "Filter by tag:" not in html or 'badge bg-info text-dark">work<' not in html:
        return "/notes/ shows no filter bar or no 'work' badge for the tagged note"
    return None


# -- Tutorial 8 --------------------------------------------------------------

def t8_built(ctx, res) -> str | None:
    """Step 3: routes under /bookmarks/, and the page behind the login with
    a Bookmarks link next to Notes in the sidebar. Claude writes the code
    afresh each time, so only what the docs promise is checked."""
    if "/bookmarks/" not in res.output:
        return "product:routes | grep bookmarks shows no /bookmarks/ route"
    if err := web.wait_up(DEV):
        return err
    b = web.Browser(DEV)
    status, _, loc = b.get("/bookmarks/")
    if status not in (301, 302, 303) or "login" not in loc:
        return f"/bookmarks/ without login: HTTP {status} {loc} (expected a redirect to the login)"
    if err := b.login("user1@example.com", "1234"):
        return err
    status, html, _ = b.get("/bookmarks/")
    if status != 200:
        return f"/bookmarks/ after login: HTTP {status}"
    if 'href="/bookmarks/"' not in html or 'href="/notes/"' not in html:
        return "/bookmarks/ sidebar lacks the Bookmarks or the Notes link"
    return None


def gs_versions_under_test(ctx, expected: str) -> str:
    """`splent version` prints the versions being tested. Before a release
    those are newer than the released ones the page shows, so the CLI and
    Framework lines are compared against the clones' versions, and the
    difference is noted (update the page after the release)."""
    import re

    for name, label in (("cli", "CLI"), ("framework", "Framework")):
        pyproject = ctx.shell.workspace / f"splent_{name}" / "pyproject.toml"
        m = re.search(r'^version\s*=\s*"([^"]+)"', pyproject.read_text(), re.M)
        if not m:
            continue
        rx = re.compile(rf"^(\s*{label}\s+)(\S+)", re.M)
        shown = rx.search(expected)
        if shown and shown.group(2) != m.group(1):
            ctx.note(f"Getting Started shows {label} {shown.group(2)}, testing {m.group(1)}: "
                     f"update the page after the release")
            expected = rx.sub(lambda x: x.group(1) + m.group(1), expected, count=1)
    return expected


HOOKS: dict[str, dict] = {
    "gs-clone": {"after": gs_sources},
    "gs-setup": {
        "sub": ("make setup", "make docker-up"),
        "why": "make setup = make docker-up + an interactive shell (needs a TTY)",
        "after": gs_wait_cli,
    },
    "gs-version": {"expect_fix": gs_versions_under_test},
    "t1-derive": {"after": t1_browser},
    "t3-status-synced": {"after": t3_browser},
    # getpass without a TTY: the two prompts and its warning share a line
    "t5-create-user": {"stdin": f"{ADMIN_PASSWORD}\n{ADMIN_PASSWORD}\n", "after": t5_prod_login,
                       "prompts": ["Password:", "Repeat for confirmation:"]},
    "t5-back-to-dev": {"after": t5_dev_again},
    "t6-refine": {"stdin": T6_REFINE_ANSWERS, "prompts": ["Select:"]},
    "t6-migrate": {"after": t6_migration_check},
    "t6-xray": {"after": t6_browser},
    # Step 10's warning: answer No (Enter) when asked to delete the migration
    "t6-rollback": {"stdin": "\n"},
    "t7-slot-before-list": {"apply": t7_before_list},
    "t7-slot-note-extra": {"apply": t7_note_extra},
    "t7-slot-form-extra": {"apply": t7_form_extra},
    "t7-refine": {"stdin": T7_REFINE_ANSWERS, "prompts": ["Select:"]},
    "t7-restart": {"after": lambda ctx, _r: _tags_ui(ctx, True)},
    "t7-xray": {"stdin": "Y\n"},  # Step 6: press Y to refresh the contract
    "t7-remove": {"stdin": "\n", "after": lambda ctx, _r: _tags_ui(ctx, False)},
    "t7-readd": {"after": lambda ctx, _r: _tags_ui(ctx, True)},
    "t8-verify": {"stdin": "Y\n", "after": t8_built},  # Y: xray's contract refresh, if offered
}

SECTION_BEFORE = {
    "GS": gs_gitconfig,
}
