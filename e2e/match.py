"""Compare what a command printed with what the docs show.

Both sides are normalised the same way, then every non-empty line of the
docs block must appear in the output, in the same order, though other lines
may come in between (an ordered subsequence). A docs line can hold
placeholders such as <hash> or <path>, which match any text.

Normalising removes what changes from run to run and says nothing about
the docs being right: colour codes, progress redraws, spacing, the width of
rules, timestamps, durations, hashes and container ids. Version numbers,
ports, counts and names are kept, because those are the drift this test
exists to catch.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

ANSI = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07]*\x07|\x1b[()][A-Z0-9]")
VOLATILE = [
    # 2026-10-02 10:22:28, 2026-10-02T10:22:28.123Z
    (re.compile(r"\d{4}-\d\d-\d\d[ T_]\d\d:\d\d(:\d\d)?(\.\d+)?Z?"), "<time>"),
    (re.compile(r"\b\d{8}_\d{6}\b"), "<time>"),  # backup stamps
    (re.compile(r"\b\d{4}-\d\d-\d\d\b"), "<date>"),
    (re.compile(r"\b\d\d:\d\d:\d\d\b"), "<time>"),
    # 1.2s, 340ms, 12 seconds, 0:01:02
    (re.compile(r"\b\d+(\.\d+)?\s?(ms|s|sec|secs|seconds?|minutes?|min)\b"), "<dur>"),
    # 7.9 KiB, 11.3 KiB, 2 MB: a built artifact's size moves with every
    # template change and proves nothing about the step
    (re.compile(r"\b\d+(\.\d+)?\s?(KiB|MiB|GiB|kB|KB|MB|GB|bytes?)\b"), "<size>"),
    # Python 3.13.15: the patch level comes from whichever python:3.13 image
    # the host has cached, so the docs and the run may legitimately differ
    (re.compile(r"(\bPython\s+\d+\.\d+)\.\d+\b"), r"\1.<patch>"),
    # A feature's release, splent_feature_auth@v1.27.0 or "auth v1.27.0
    # cloned": the catalog's latest, which moves with every release and is
    # not what a tutorial teaches. CLI and framework versions carry no "v"
    # and stay exact.
    (re.compile(r"(?<![0-9A-Za-z.])v\d+\.\d+\.\d+\b"), "v<version>"),
    # git shas, image ids, fingerprints: hex with at least one digit and letter
    (re.compile(r"(?<![0-9A-Za-z])(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,64}(?![0-9A-Za-z])"), "<hex>"),
]
RULE = re.compile(r"([─━═\-=_]){4,}")
PLACEHOLDER = re.compile(r"<[a-z][a-z0-9 _./-]*>")
ELISION = {"...", "…", "[...]", "(...)"}
# A prompt ends in "]:" ("Select [1-2] [1]:", "Include mail? [y/N]:"). The
# docs show what the reader typed after it; piped output has no echo, so the
# next line runs on after the prompt instead.
PROMPT = re.compile(r"^(.*?\]:)\s*(.*)$")


def answers(block: str) -> list[str]:
    """What the docs show being typed at each prompt, in order."""
    out = []
    for raw in block.splitlines():
        m = PROMPT.match(raw.strip())
        if m:
            out.append(m.group(2).strip())
    return out


def normalise(line: str) -> str:
    line = ANSI.sub("", line)
    # a progress bar redraws itself with \r; keep what is left on screen
    line = line.rsplit("\r", 1)[-1]
    for rx, repl in VOLATILE:
        line = rx.sub(repl, line)
    line = RULE.sub(lambda m: m.group(1) * 3, line)
    return " ".join(line.split())


def _pattern(expected: str) -> re.Pattern:
    """A docs line as a regex: literal text, placeholders match anything."""
    parts, pos = [], 0
    for m in PLACEHOLDER.finditer(expected):
        parts.append(re.escape(expected[pos : m.start()]))
        parts.append(
            r"(<dur>|\S+)"
            if m.group(0) == "<dur>"
            else r"(<size>|\S+)"
            if m.group(0) == "<size>"
            else ".+?"
        )
        pos = m.end()
    parts.append(re.escape(expected[pos:]))
    return re.compile("^" + "".join(parts) + "$")


@dataclass
class Mismatch:
    expected: str  # the docs line that was not found
    index: int  # its position in the docs block (0-based, non-empty lines)
    after: str | None  # the last docs line that was found before it
    near: list[str]  # output lines where it should have been

    def __str__(self) -> str:
        where = f"after {self.after!r}" if self.after else "at the start"
        shown = "\n".join(f"      | {line}" for line in self.near) or "      | (no output)"
        return (
            f"    docs line not found {where}:\n"
            f"      > {self.expected}\n"
            f"    output from there on:\n{shown}"
        )


def _prompts(extra=()) -> list[re.Pattern]:
    """The "]:" prompt plus any a hook names (e.g. "Select:")."""
    return [PROMPT] + [re.compile(rf"^(.*?{re.escape(p)})\s*(.*)$") for p in extra]


def _prompt(line: str, prompts) -> re.Match | None:
    for rx in prompts:
        if m := rx.match(line):
            return m
    return None


def expected_lines(block: str, prompts=(PROMPT,)) -> list[str]:
    out = []
    for raw in block.splitlines():
        line = normalise(raw)
        if m := _prompt(line, prompts):
            line = m.group(1)  # drop the typed answer
        if line and line not in ELISION:
            out.append(line)
    return out


def output_lines(output: str, prompts=(PROMPT,)) -> list[str]:
    out = []
    for raw in output.splitlines():
        line = normalise(raw)
        while (m := _prompt(line, prompts)) and m.group(2):
            out.append(m.group(1))
            line = m.group(2)
        if line:
            out.append(line)
    return out


def check(expected_block: str, output: str, prompts=()) -> Mismatch | None:
    """None when every docs line shows up in order, else the first miss.
    prompts: extra prompt endings besides "]:" (see _prompts)."""
    rxs = _prompts(prompts)
    want = expected_lines(expected_block, rxs)
    got = output_lines(output, rxs)
    pos, after = 0, None
    for i, line in enumerate(want):
        rx = _pattern(line)
        for k in range(pos, len(got)):
            if got[k] == line or rx.match(got[k]):
                pos, after = k + 1, line
                break
        else:
            return Mismatch(line, i, after, got[pos : pos + 12])
    return None
