"""Maintainer helper: add e2e IALs to a page (python3 e2e/mark.py PAGE SPEC).

SPEC is a Python file holding MARKS = [(snippet, ial), ...]: the IAL goes
right after the first fenced block whose text contains snippet, searching
on from the previous mark, so marks are given in page order.
"""
import re
import runpy
import sys

page, spec = sys.argv[1], sys.argv[2]
lines = open(page, encoding="utf-8").read().split("\n")
QUOTE = re.compile(r"^(>\s?)+")
bare = lambda k: QUOTE.sub("", lines[k])  # noqa: E731
pos = 0
for snippet, ial in runpy.run_path(spec)["MARKS"]:
    i = pos
    while True:
        while i < len(lines) and not re.match(r"^(```+|~~~+)", bare(i)):
            i += 1
        if i >= len(lines):
            sys.exit(f"no block with {snippet!r} after line {pos + 1}")
        fence = re.match(r"^(```+|~~~+)", bare(i)).group(1)
        j = i + 1
        while j < len(lines) and not bare(j).startswith(fence):
            j += 1
        if snippet in "\n".join(bare(k) for k in range(i + 1, j)):
            break
        i = j + 1
    if j + 1 < len(lines) and bare(j + 1).startswith("{:"):
        sys.exit(f"block at line {i + 1} already has an IAL: {lines[j + 1]}")
    prefix = QUOTE.match(lines[j]).group(0) if QUOTE.match(lines[j]) else ""
    lines.insert(j + 1, prefix + ial)
    pos = j + 2
open(page, "w", encoding="utf-8").write("\n".join(lines))
