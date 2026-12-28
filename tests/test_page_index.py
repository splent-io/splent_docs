"""Every page with two or more sections opens with an index of them."""

import re

import workspace

SKIP_DIRS = ("_", "e2e/", "fixtures/", "node_modules/", "tests/", "lib/")
SKIP_PAGES = {"README.md", "CODE_OF_CONDUCT.md", "index.md"}
FENCE = re.compile(r"^([> ]*)(```+).*?^\1\2[ ]*$", re.S | re.M)
HEADING = re.compile(r"^#{2,3} .*(?:\n\{:[^\n]*\})?", re.M)


def pages():
    for path in sorted(workspace.DOCS_ROOT.rglob("*.md")):
        rel = path.relative_to(workspace.DOCS_ROOT).as_posix()
        if rel in SKIP_PAGES or rel.startswith(SKIP_DIRS):
            continue
        yield rel, path.read_text(encoding="utf-8")


def sections(text):
    found = HEADING.findall(FENCE.sub("", text))
    return [h for h in found if "no_toc" not in h]


def test_every_page_with_several_sections_has_an_index():
    checked = [(rel, text) for rel, text in pages() if len(sections(text)) >= 2]
    assert len(checked) > 100
    missing = [rel for rel, text in checked if "{:toc}" not in text]
    assert not missing, "pages without an index\n" + "\n".join(missing)
