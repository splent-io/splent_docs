"""Read the e2e steps out of a docs page.

A fenced code block (top level or inside a > quote) becomes a step when the line right after its closing
fence is a kramdown IAL carrying one of the e2e classes:

    ```
    splent product:derive --dev
    ```
    {: .e2e-cli data-e2e="t1-derive"}

Classes:
  .e2e-host    run the block with bash on the host
  .e2e-cli     run the block inside the CLI container, as `make cli` does
  .e2e-expect  output the previous run step must show (ordered, see match.py)
  .e2e-file    write the block to data-path (relative to the workspace,
               /workspace in the CLI container)
  .e2e-claude  a prompt for Claude Code, run headless (claude -p) from the
               workspace with the SPLENT plugin loaded (--with-claude only)
  .e2e-snippet part of a file the docs ask to edit; the hook with its
               data-e2e id applies it (e.g. to a migration with a random name)

Attributes (all optional):
  data-e2e      step id, used in reports and by the runner's hooks
  data-exit     exit code the step must end with (default 0)
  data-timeout  seconds before the step is killed (default 1800)
  data-path     .e2e-file only: where the file goes

kramdown renders the IAL as a class and data attributes on the <pre>, so
the published page looks the same with or without them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

FENCE = re.compile(r"^(```+|~~~+)\s*([\w+-]*)\s*$")
IAL = re.compile(r"^\{:\s*(.*?)\s*\}\s*$")
ATTR = re.compile(r'([\w-]+)="([^"]*)"')
QUOTE = re.compile(r"^(>\s?)+")
LIQUID_RAW = re.compile(r"\{%-?\s*(raw|endraw)\s*-?%\}")
KINDS = ("host", "cli", "expect", "file", "snippet", "claude")


@dataclass
class Block:
    kind: str  # host | cli | expect | file
    text: str
    line: int  # 1-based line of the opening fence
    attrs: dict = field(default_factory=dict)

    @property
    def id(self) -> str:
        return self.attrs.get("data-e2e", f"line{self.line}")


@dataclass
class Step:
    page: str
    block: Block
    expects: list[Block] = field(default_factory=list)

    @property
    def id(self) -> str:
        return self.block.id

    @property
    def where(self) -> str:
        return f"{self.page}:{self.block.line}"


def _parse_ial(line: str) -> tuple[str | None, dict]:
    m = IAL.match(line)
    if not m:
        return None, {}
    body = m.group(1)
    attrs = dict(ATTR.findall(body))
    classes = [c[1:] for c in ATTR.sub("", body).split() if c.startswith(".")]
    kinds = [c[len("e2e-"):] for c in classes if c.startswith("e2e-")]
    kinds = [k for k in kinds if k in KINDS]
    if len(kinds) > 1:
        raise ValueError(f"more than one e2e class in {line!r}")
    return (kinds[0] if kinds else None), attrs


def blocks(path: Path) -> list[Block]:
    """Every e2e-marked fenced block of a page, in order."""
    # Blocks inside a blockquote (a note or warning box) count too: kramdown
    # reads the quote's content as markdown, IALs included.
    lines = [QUOTE.sub("", x) for x in path.read_text(encoding="utf-8").splitlines()]
    out: list[Block] = []
    i = 0
    while i < len(lines):
        m = FENCE.match(lines[i])
        if not m:
            i += 1
            continue
        fence, start = m.group(1), i
        j = i + 1
        while j < len(lines) and not lines[j].startswith(fence):
            j += 1
        body = "\n".join(lines[start + 1 : j])
        body = LIQUID_RAW.sub("", body)
        nxt = lines[j + 1] if j + 1 < len(lines) else ""
        kind, attrs = _parse_ial(nxt)
        if kind:
            out.append(Block(kind, body + "\n", start + 1, attrs))
        i = j + 1
    return out


def steps(path: Path, page: str | None = None) -> list[Step]:
    """Group a page's blocks into steps: a run or file block plus the
    expect blocks that follow it."""
    page = page or path.name
    out: list[Step] = []
    for b in blocks(path):
        if b.kind == "expect":
            if not out or out[-1].block.kind in ("file", "snippet", "claude"):
                raise ValueError(
                    f"{page}:{b.line}: .e2e-expect with no run block before it"
                )
            out[-1].expects.append(b)
        else:
            if b.kind == "file" and "data-path" not in b.attrs:
                raise ValueError(f"{page}:{b.line}: .e2e-file needs data-path")
            out.append(Step(page, b))
    return out
