"""SPL model pins quoted in the docs agree with the pins the CLI ships.

A ``[tool.splent.spl_model]`` block in a page is something a reader copies
into a product. The CLI ships its own pin for the sample line
(``BUILTIN_PINS`` in ``splent_cli/services/spl_store.py``), and a product pin
wins over it, so a documented block that names the same DOI with another
file name or version breaks the download for whoever copies it. That is how
the sample v4 pin once carried ``file = "sample_splent_app.uvl"``, a name
UVLHub only served up to v3.

Only blocks whose ``doi`` is one of the built-in pins are compared. A block
without ``file`` asks UVLHub for ``<spl>.uvl``, so it is compared as that.
The CLI is read from source with ``ast``, never imported, and the test is
skipped when the CLI checkout does not sit next to the docs.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest
import workspace


DOCS_ROOT = Path(__file__).resolve().parent.parent
SPL_STORE = (
    workspace.WORKSPACE / "splent_cli" / "src" / "splent_cli" / "services" / "spl_store.py"
)
SKIP_DIRS = {"_site", "vendor", ".jekyll-cache", "node_modules", ".git", "tests"}

# The pages whose examples must keep pinning the sample line, so the check is
# never vacuous. The product in the pyproject page belongs to an invented
# line, since the docs name no feature of the catalog, so only the UVL page
# quotes the sample line's pin.
PAGES_WITH_SAMPLE_PIN = ("foundations/sources-of-truth/uvl.md",)

TOML_BLOCK_RE = re.compile(r"^```toml[^\n]*\n(.*?)^```", re.S | re.M)
HEADER_RE = re.compile(r"^\s*\[([^\]]+)\]\s*(?:#.*)?$")
KEY_RE = re.compile(r'^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*"([^"]*)"')


def _builtin_pins() -> dict[str, dict[str, str]]:
    """BUILTIN_PINS as {doi: {name, concept_doi, version, file}}."""
    tree = ast.parse(SPL_STORE.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        target = None
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            target, value = node.target.id, node.value
        elif isinstance(node, ast.Assign) and len(node.targets) == 1:
            first = node.targets[0]
            target = first.id if isinstance(first, ast.Name) else None
            value = node.value
        if target != "BUILTIN_PINS" or not isinstance(value, ast.Dict):
            continue
        pins = {}
        for call in value.values:
            assert isinstance(call, ast.Call), "BUILTIN_PINS values must be SplPin(...)"
            fields = {
                kw.arg: kw.value.value
                for kw in call.keywords
                if isinstance(kw.value, ast.Constant)
            }
            pins[fields["doi"]] = fields
        return pins
    raise AssertionError("BUILTIN_PINS not found in spl_store.py")


def _pages() -> list[Path]:
    pages = []
    for path in sorted(DOCS_ROOT.rglob("*.md")):
        parts = set(path.relative_to(DOCS_ROOT).parts)
        if parts & SKIP_DIRS:
            continue
        pages.append(path)
    return pages


def _sections(block: str) -> dict[str, dict[str, str]]:
    """The string keys of every table in a TOML snippet, by table name."""
    sections: dict[str, dict[str, str]] = {}
    current = ""
    for line in block.splitlines():
        header = HEADER_RE.match(line)
        if header:
            current = header.group(1).strip()
            sections.setdefault(current, {})
            continue
        key = KEY_RE.match(line)
        if key:
            sections.setdefault(current, {})[key.group(1)] = key.group(2)
    return sections


def documented_pins() -> list[tuple[str, dict[str, str], str | None]]:
    """(page, spl_model keys, spl name in the same block) for every block."""
    found = []
    for page in _pages():
        text = page.read_text(encoding="utf-8")
        for block in TOML_BLOCK_RE.findall(text):
            sections = _sections(block)
            model = sections.get("tool.splent.spl_model")
            if not model:
                continue
            spl = sections.get("tool.splent", {}).get("spl")
            found.append((str(page.relative_to(DOCS_ROOT)), model, spl))
    return found


pytestmark = pytest.mark.skipif(
    not SPL_STORE.is_file(), reason="splent_cli checkout not next to the docs"
)


def test_documented_spl_model_blocks_match_builtin_pins():
    pins = _builtin_pins()
    problems = []
    for page, model, spl in documented_pins():
        pin = pins.get(model.get("doi", ""))
        if not pin:
            continue
        name = pin["name"]
        if spl and spl != name:
            problems.append(f"{page}: spl = {spl!r} for the DOI of {name!r}")
        for key in ("concept_doi", "version", "mirror"):
            if key in model and key in pin and model[key] != pin[key]:
                problems.append(
                    f"{page}: {key} = {model[key]!r}, the CLI pins {pin[key]!r}"
                )
        documented_file = model.get("file") or f"{name}.uvl"
        builtin_file = pin.get("file") or f"{name}.uvl"
        if documented_file != builtin_file:
            problems.append(
                f"{page}: file = {documented_file!r} for {pin['doi']}, "
                f"UVLHub serves {builtin_file!r}"
            )
    assert not problems, "\n".join(problems)


@pytest.mark.parametrize("page", PAGES_WITH_SAMPLE_PIN)
def test_sample_pin_is_documented(page):
    pins = _builtin_pins()
    pages = {p for p, model, _ in documented_pins() if model.get("doi") in pins}
    assert page in pages, f"{page} no longer quotes the sample SPL pin"
