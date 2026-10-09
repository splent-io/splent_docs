#!/usr/bin/env python3
"""Walk Getting Started and the tutorials end to end, as a reader would.

Run it before releasing the CLI or the framework. See e2e/README.md.
"""

from __future__ import annotations

import argparse
import datetime as dt
import shlex
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import docker  # noqa: E402
import extract  # noqa: E402
import match  # noqa: E402
from hooks import HOOKS, SECTION_BEFORE  # noqa: E402
from shell import Shell  # noqa: E402

DOCS = Path(__file__).resolve().parent.parent
SECTIONS = [
    ("GS", "getting-started.md"),
    ("T1", "tutorials/first-product.md"),
    ("T2", "tutorials/exploring.md"),
    ("T3", "tutorials/create-feature.md"),
    ("T4", "tutorials/testing.md"),
    ("T5", "tutorials/release-deploy.md"),
    ("T6", "tutorials/refinement.md"),
    ("T7", "tutorials/frontend-refinement.md"),
    ("T8", "tutorials/feature-with-claude-code.md"),
]
NEEDS_CLAUDE = {"T8"}


@dataclass
class Ctx:
    root: Path
    shell: Shell
    sources: dict
    docs: Path
    with_claude: bool
    claude_plugin: Path | None = None
    notes: list = field(default_factory=list)
    log_file: Path | None = None

    def log(self, text: str) -> None:
        if self.log_file:
            with self.log_file.open("a", encoding="utf-8") as f:
                f.write(text if text.endswith("\n") else text + "\n")

    def note(self, text: str) -> None:
        self.notes.append(text)
        say(f"    note: {text}")
        self.log(f"# note: {text}")


def say(text: str) -> None:
    print(text, flush=True)


def run_step(ctx: Ctx, step: extract.Step) -> str | None:
    """Run one step. None when it passed, else what went wrong."""
    b, hook = step.block, HOOKS.get(step.id, {})
    ctx.log(f"\n## {step.id} ({step.where}, {b.kind})\n{b.text}")
    if hook.get("before") and (err := hook["before"](ctx)):
        return err
    if b.kind == "file":
        dest = ctx.shell.workspace / b.attrs["data-path"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(b.text, encoding="utf-8")
        ctx.log(f"# wrote {dest}")
        return None
    if b.kind == "snippet":
        if "apply" not in hook:
            return f"no runner hook applies snippet {step.id!r}"
        return hook["apply"](ctx, b.text)

    if b.kind == "claude":
        return run_claude(ctx, step)

    body = b.text
    if "sub" in hook:
        old, new = hook["sub"]
        if old not in body:
            return f"runner hook expects {old!r} in this block; the docs changed"
        body = body.replace(old, new)
        ctx.log(f"# runner: {old!r} -> {new!r} ({hook.get('why', '')})")
    want = int(b.attrs.get("data-exit", "0"))
    # Prompts are answered with what the docs show the reader typing.
    stdin = hook.get("stdin")
    if stdin is None:
        typed = [a for e in step.expects for a in match.answers(e.text)]
        stdin = "".join(f"{a}\n" for a in typed)
    kw = dict(stdin=stdin, timeout=int(b.attrs.get("data-timeout", "1800")),
              strict=want == 0)
    res = ctx.shell.host(body, **kw) if b.kind == "host" else ctx.shell.cli(body, **kw)
    tail = "\n".join(f"      | {x}" for x in res.output.rstrip().splitlines()[-15:])
    if res.timed_out:
        return f"timed out after {kw['timeout']}s\n{tail}"
    if res.code != want:
        return f"exit {res.code}, the docs expect {want}\n{tail}"
    for e in step.expects:
        want = hook["expect_fix"](ctx, e.text) if "expect_fix" in hook else e.text
        if miss := match.check(want, res.output, hook.get("prompts", ())):
            return f"output differs from the docs block at {step.page}:{e.line}\n{miss}"
    if hook.get("after") and (err := hook["after"](ctx, res)):
        return err
    return None


# Claude Code may drive the CLI and edit the workspace, nothing else.
CLAUDE_TOOLS = [
    "Skill", "Read", "Edit", "Write", "Glob", "Grep",
    "Bash(docker exec splent_cli_container:*)", "Bash(docker exec -i splent_cli_container:*)",
    "Bash(ls:*)", "Bash(cat:*)", "Bash(curl:*)", "Bash(grep:*)", "Bash(find:*)", "Bash(test:*)",
]


def run_claude(ctx: Ctx, step: extract.Step) -> str | None:
    """Give the docs' prompt to Claude Code with the SPLENT plugin, from the
    workspace, as a reader would type it. Its answer is free text, so the
    steps after it check what it built."""
    plugin = ctx.claude_plugin
    if not plugin:
        return "no SPLENT plugin to load (--claude-plugin, or let the runner clone it)"
    prompt = step.block.text.strip()
    cmd = ["claude", "-p", prompt, "--plugin-dir", str(plugin), "--allowedTools", *CLAUDE_TOOLS]
    body = " ".join(shlex.quote(c) for c in cmd) + "\n"
    timeout = int(step.block.attrs.get("data-timeout", "3600"))
    saved = ctx.shell.host_cwd
    ctx.shell.host_cwd = ctx.shell.workspace
    res = ctx.shell.host(body, timeout=timeout)
    ctx.shell.host_cwd = saved
    if res.timed_out or res.code:
        return f"claude -p ended with exit {res.code}{' (timed out)' if res.timed_out else ''}"
    # its summary opens the answer; the whole answer is in the section log
    first = res.output.strip().splitlines()[0] if res.output.strip() else "(nothing)"
    ctx.note(f"Claude: {first[:200]}")
    return None


def run_section(ctx: Ctx, key: str, page: str, from_step: str | None = None) -> tuple[str, str]:
    ctx.log_file = ctx.root / "logs" / f"{key}.log"
    ctx.log_file.parent.mkdir(exist_ok=True)
    steps = extract.steps(ctx.docs / page, page)
    if not steps:
        return "fail", f"{page} has no e2e-marked blocks"
    if (before := SECTION_BEFORE.get(key)) and (err := before(ctx)):
        return "fail", err
    if from_step:
        ids = [st.id for st in steps]
        if from_step not in ids:
            return "fail", f"--from-step {from_step!r} is not a step of {page}: {', '.join(ids)}"
        steps = steps[ids.index(from_step):]
    t0 = time.monotonic()
    for i, step in enumerate(steps, 1):
        say(f"  [{key} {i}/{len(steps)}] {step.id}")
        if err := run_step(ctx, step):
            ctx.log(f"\n# FAILED: {err}")
            return "fail", f"{step.id} ({step.where}): {err}"
    return "pass", f"{len(steps)} steps in {(time.monotonic() - t0) / 60:.1f} min"


PLUGIN_REPO = "https://git.splent.io/splent-io/splent_claude.git"


def clone_plugin(root: Path) -> Path | None:
    """The plugin from the forge, outside the workspace, as --plugin-dir
    loads it (the user's Claude Code settings are not touched)."""
    dest = root / ".e2e" / "splent_claude"
    if not dest.exists():
        r = subprocess.run(["git", "clone", "-q", PLUGIN_REPO, str(dest)], capture_output=True, text=True)
        if r.returncode:
            say(f"  could not clone {PLUGIN_REPO}: {r.stderr.strip()}")
            return None
    return dest


def pick(frm: str, to: str, with_claude: bool) -> list[tuple[str, str, bool]]:
    keys = [k for k, _ in SECTIONS]
    lo, hi = keys.index(frm), keys.index(to)
    return [(k, p, lo <= keys.index(k) <= hi and (with_claude or k not in NEEDS_CLAUDE))
            for k, p in SECTIONS if lo <= keys.index(k) <= hi]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    stamp = dt.datetime.now().strftime("%Y%m%d_%H%M")
    ap.add_argument("--root", type=Path,
                    default=Path.home() / "Escritorio" / f"splent_e2e_{stamp}",
                    help="new directory for the run (the workspace goes inside)")
    ap.add_argument("--cli", help="splent_cli to test: a local clone (its HEAD) or a forge ref")
    ap.add_argument("--framework", help="splent_framework to test, same forms as --cli")
    ap.add_argument("--from", dest="frm", default="GS", choices=[k for k, _ in SECTIONS])
    ap.add_argument("--from-step", help="with --from: start that section at this step id")
    ap.add_argument("--to", default="T8", choices=[k for k, _ in SECTIONS])
    ap.add_argument("--with-claude", action="store_true", help="also run T8 (calls Claude, costs tokens)")
    ap.add_argument("--claude-plugin", type=Path,
                    help="splent_claude to load for T8 (default: clone main from the forge)")
    ap.add_argument("--keep", action="store_true", help="leave the environment up at the end")
    ap.add_argument("--keep-going", action="store_true", help="carry on after a failed section")
    ap.add_argument("--clean-conflicts", action="store_true",
                    help="remove an existing my_first_app / splent_cli_container first")
    a = ap.parse_args(argv)

    resume = a.frm != "GS"
    if resume and not (a.root / docker.MARKER).exists():
        ap.error("--from needs --root pointing at an earlier e2e run (kept with --keep)")
    if not resume:
        if a.root.exists() and any(a.root.iterdir()):
            ap.error(f"{a.root} exists and is not empty; every run needs a new directory")
        c, v, owner = docker.conflicts()
        if c or v:
            rm_c, rm_v, refused = docker.plan_cleanup(c, v, owner, a.clean_conflicts)
            if refused and a.clean_conflicts:
                say("These volumes do not belong to an e2e run and may hold data")
                say("(the workspace's own my_first_app uses the tutorials' names):")
                for n in refused:
                    say(f"  {n}")
                say("The run will not remove them. If you are sure, remove them")
                say("yourself (docker volume rm <name>) and run again.")
                return 2
            if refused:
                say("Another SPLENT workspace is using the tutorials' names:")
                for n in refused:
                    say(f"  {n}")
                say("Stop it, or pass --clean-conflicts to remove its containers.")
                return 2
            docker.remove(rm_c, rm_v, log=lambda s: say(f"  {s}"), anonymous_volumes=bool(owner))
        a.root.mkdir(parents=True, exist_ok=True)
        (a.root / docker.MARKER).write_text(f"e2e run started {dt.datetime.now():%F %T}\n")

    shell = Shell(a.root, log=lambda s: ctx.log(s))
    sources = {k: v for k, v in (("cli", a.cli), ("framework", a.framework)) if v}
    ctx = Ctx(a.root, shell, sources, DOCS, a.with_claude)
    if resume:
        shell.host_cwd = shell.workspace
    if a.with_claude:
        ctx.claude_plugin = a.claude_plugin or clone_plugin(a.root)

    say(f"SPLENT docs e2e — {a.root}")
    results, failed = [], False
    for key, page, enabled in pick(a.frm, a.to, a.with_claude):
        if not enabled:
            results.append((key, "skip", "needs --with-claude"))
            continue
        if failed and not a.keep_going:
            results.append((key, "skip", "an earlier section failed"))
            continue
        say(f"{key}  {page}")
        status, detail = run_section(ctx, key, page, a.from_step if key == a.frm else None)
        results.append((key, status, detail))
        failed |= status == "fail"
        say(f"{key}  {status.upper()}  {detail.splitlines()[0]}")

    say("\nSummary")
    for key, status, detail in results:
        say(f"  {key:3} {status.upper():4}  {detail}")
    if ctx.notes:
        say("Notes")
        for n in ctx.notes:
            say(f"  {n}")
    say(f"Logs: {a.root / 'logs'}")
    if a.keep:
        say("Environment kept (--keep). Resume with --root and --from.")
    else:
        docker.teardown(log=lambda s: say(f"  {s}"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
