"""Structural tests for the documentation site.

The docs are a Jekyll site whose navigation and cross references are plain
strings: a `permalink` in the front matter, a `parent` naming another page by
title, and Markdown links written by hand against those permalinks. Nothing in
the build fails when one of them stops matching, so a renamed page leaves dead
links that only a reader discovers.

These tests check the three things that silently rot.

  * every internal link resolves to a page that exists
  * every link fragment resolves to a heading anchor on the target page
  * the navigation tree is consistent, meaning `parent` / `grand_parent` name
    real pages and no two siblings claim the same `nav_order`

Anchors are generated with kramdown's own algorithm, since that is what the
site is built with, and explicit `{: #id }` attributes are honoured.
"""

from __future__ import annotations

import posixpath
import re
from dataclasses import dataclass, field
from pathlib import Path

import pytest


DOCS_ROOT = Path(__file__).resolve().parent.parent

#: Directories that are not part of the documentation itself.
SKIP_DIRS = {
    "_site",
    "_includes",
    "_layouts",
    "_sass",
    "_plugins",
    "node_modules",
    "vendor",
    "fixtures",
    "assets",
    ".git",
    ".pytest_cache",
    ".ruff_cache",
    "tests",
    "bin",
    "lib",
}

#: Pages that exist for GitHub rather than for the site.
SKIP_FILES = {"README.md", "CODE_OF_CONDUCT.md"}

FRONT_MATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
FENCE_RE = re.compile(r"^(?:```|~~~).*?^(?:```|~~~)", re.M | re.S)
INLINE_CODE_RE = re.compile(r"`[^`]*`")
LINK_RE = re.compile(r"\[(?P<text>[^\]]*)\]\((?P<href>[^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$", re.M)
EXPLICIT_ID_RE = re.compile(r"^\{:\s*#([A-Za-z0-9_-]+)\s*\}\s*$")
HTML_ANCHOR_RE = re.compile(r"<a\s+[^>]*(?:id|name)=[\"']([^\"']+)[\"']", re.I)


def kramdown_anchor(text: str) -> str:
    """Reproduce the GFM parser's header id, which is what Jekyll renders.

    Downcase, drop every character that is not a word character (letters,
    digits, underscore), a space or a hyphen, turn spaces into hyphens.
    Leading digits stay, so "14. Operator settings" is "14-operator-settings".
    """
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # links keep their text
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[^\w \t-]", "", text.lower())
    return re.sub(r"[ \t]", "-", text)


def parse_front_matter(raw: str) -> dict:
    """Very small YAML subset reader, enough for just-the-docs front matter."""
    match = FRONT_MATTER_RE.match(raw)
    if not match:
        return {}
    data = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.startswith(("#", " ", "\t", "-")):
            continue
        key, _, value = line.partition(":")
        value = value.strip().strip("\"'")
        data[key.strip()] = value
    return data


@dataclass
class Page:
    path: Path
    front: dict
    body: str
    anchors: set[str] = field(default_factory=set)

    @property
    def rel(self) -> str:
        return str(self.path.relative_to(DOCS_ROOT))

    @property
    def permalink(self) -> str:
        """The declared permalink, or the one ``permalink: pretty`` implies.

        Not every page declares one. ``getting-started.md`` at the root is
        served at ``/getting-started`` because of the site-wide pretty
        permalink style, and links to it are perfectly valid.
        """
        link = self.front.get("permalink")
        if link:
            return link.rstrip("/") or "/"
        rel = self.path.relative_to(DOCS_ROOT).with_suffix("").as_posix()
        if rel == "index":
            return "/"
        return "/" + rel

    @property
    def served_url(self) -> str:
        """The URL a browser shows for the page, trailing slash included.

        A declared permalink is served exactly as written. Without one, the
        site-wide ``permalink: pretty`` style serves the page as a directory,
        so ``getting-started.md`` lives at ``/getting-started/``. The trailing
        slash matters, because a browser resolves relative links against it.
        """
        link = self.front.get("permalink")
        if link:
            return link
        rel = self.path.relative_to(DOCS_ROOT).with_suffix("").as_posix()
        if rel == "index":
            return "/"
        return "/" + rel + "/"

    @property
    def title(self) -> str | None:
        return self.front.get("title")


def _strip_code(body: str) -> str:
    """Remove fenced blocks and inline code, which are not real links."""
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("", body))


def _collect_anchors(body: str) -> set[str]:
    anchors: set[str] = set()
    stripped = FENCE_RE.sub("", body)
    lines = stripped.splitlines()
    for index, line in enumerate(lines):
        heading = HEADING_RE.match(line)
        if not heading:
            continue
        anchors.add(kramdown_anchor(heading.group(2)))
        # An explicit {: #id } on the following line overrides nothing, it adds.
        for follower in lines[index + 1 : index + 3]:
            explicit = EXPLICIT_ID_RE.match(follower.strip())
            if explicit:
                anchors.add(explicit.group(1))
                break
            if follower.strip() and not follower.strip().startswith("{:"):
                break
    anchors.update(HTML_ANCHOR_RE.findall(stripped))
    return anchors


def load_pages() -> list[Page]:
    pages = []
    for path in sorted(DOCS_ROOT.rglob("*.md")):
        rel_parts = path.relative_to(DOCS_ROOT).parts
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        if path.name in SKIP_FILES:
            continue
        raw = path.read_text(encoding="utf-8")
        front = parse_front_matter(raw)
        if not front:
            continue
        body = FRONT_MATTER_RE.sub("", raw, count=1)
        pages.append(
            Page(path=path, front=front, body=body, anchors=_collect_anchors(body))
        )
    return pages


PAGES = load_pages()
BY_PERMALINK = {p.permalink: p for p in PAGES}

#: nav_order collisions that predate this test. just-the-docs falls back to
#: sorting by title when two siblings claim the same number, so these are a
#: cosmetic backlog rather than a breakage. They are listed rather than
#: ignored so a NEW collision still fails the suite.
KNOWN_NAV_ORDER_CLASHES = {
    ("", "", "3"),
    ("", "Foundations", "2"),
    ("", "SPLENT CLI", "12"),
    ("", "SPLENT Framework", "8"),
    ("Foundations", "Extensibility", "2"),
    ("SPLENT CLI", "Feature Contracts & Hooks", "3"),
    ("SPLENT CLI", "Feature Contracts & Hooks", "4"),
    ("SPLENT CLI", "Feature Development", "8"),
    ("SPLENT CLI", "Feature Discovery", "5"),
    ("SPLENT CLI", "Feature Lifecycle", "1"),
    ("SPLENT CLI", "Product Inspection", "3"),
    ("SPLENT CLI", "Product Setup", "3"),
}


def _url_dir(url: str) -> str:
    """The directory a browser resolves relative links against."""
    return url if url.endswith("/") else posixpath.dirname(url) + "/"


def _resolve(page: Page, href: str) -> str | None:
    """Turn a link into a permalink key, or None when it is not one to check."""
    if href.startswith(("http://", "https://", "mailto:", "#")):
        return None
    target = href.split("#", 1)[0]
    if not target:
        return None
    if target.startswith("/"):
        return target.rstrip("/") or "/"
    # A relative link is resolved the way a browser resolves it, against the
    # URL the page is served at, not against its source folder. The two
    # differ for a page such as claude-code/claude-code.md, served at
    # /claude-code: there ./installation means /installation, a 404.
    resolved = posixpath.join(_url_dir(page.served_url), target)
    parts: list[str] = []
    for part in resolved.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if parts:
                parts.pop()
            continue
        parts.append(part)
    return "/" + "/".join(parts)


def _links(page: Page):
    for match in LINK_RE.finditer(_strip_code(page.body)):
        yield match.group("href")


def test_pages_were_found():
    assert len(PAGES) > 100, "the docs tree was not discovered"


def test_permalinks_are_unique():
    seen: dict[str, str] = {}
    clashes = []
    for page in PAGES:
        if not page.permalink:
            continue
        if page.permalink in seen:
            clashes.append(f"{page.permalink}: {seen[page.permalink]} and {page.rel}")
        seen[page.permalink] = page.rel
    assert not clashes, "duplicate permalinks\n" + "\n".join(clashes)


def test_internal_links_resolve():
    broken = []
    for page in PAGES:
        for href in _links(page):
            key = _resolve(page, href)
            if key is None:
                continue
            if key in BY_PERMALINK:
                continue
            # A link may also point at a file that is served as-is.
            if (DOCS_ROOT / key.lstrip("/")).exists():
                continue
            broken.append(f"{page.rel} -> {href}")
    assert not broken, "links to pages that do not exist\n" + "\n".join(broken)


def test_link_fragments_resolve():
    broken = []
    for page in PAGES:
        for href in _links(page):
            if "#" not in href:
                continue
            base, _, fragment = href.partition("#")
            if not fragment:
                continue
            target = page if not base else BY_PERMALINK.get(_resolve(page, href) or "")
            if target is None:
                continue  # missing page is reported by the test above
            if fragment not in target.anchors:
                broken.append(f"{page.rel} -> {href} (no anchor on {target.rel})")
    assert not broken, "links to headings that do not exist\n" + "\n".join(broken)


def test_parents_exist():
    titles = {p.title for p in PAGES if p.title}
    missing = []
    for page in PAGES:
        for key in ("parent", "grand_parent"):
            value = page.front.get(key)
            if value and value not in titles:
                missing.append(f"{page.rel}: {key} '{value}' names no page")
    assert not missing, "\n".join(missing)


def test_nav_order_is_unique_among_siblings():
    groups: dict[tuple[str, str, str], list[tuple[str, str]]] = {}
    for page in PAGES:
        order = page.front.get("nav_order")
        if order is None:
            continue
        key = (
            page.front.get("grand_parent", ""),
            page.front.get("parent", ""),
            order,
        )
        groups.setdefault(key, []).append((page.rel, page.title or ""))
    clashes = [
        f"{key[1] or 'top level'} nav_order {key[2]}: "
        + ", ".join(rel for rel, _ in pages)
        for key, pages in sorted(groups.items())
        if len(pages) > 1 and key not in KNOWN_NAV_ORDER_CLASHES
    ]
    assert not clashes, "siblings fighting over the same nav_order\n" + "\n".join(
        clashes
    )


def test_known_nav_order_clashes_still_exist():
    """Keep the allowlist honest, so a fixed collision does not stay listed."""
    groups: dict[tuple[str, str, str], int] = {}
    for page in PAGES:
        order = page.front.get("nav_order")
        if order is None:
            continue
        key = (page.front.get("grand_parent", ""), page.front.get("parent", ""), order)
        groups[key] = groups.get(key, 0) + 1
    stale = sorted(k for k in KNOWN_NAV_ORDER_CLASHES if groups.get(k, 0) < 2)
    assert not stale, (
        "allowlisted collisions that no longer exist, remove them\n"
        + "\n".join(map(str, stale))
    )


#: Pages allowed to name the credential that no longer exists, because their
#: whole job is saying it is gone.
UVLHUB_KEY_EXEMPT = {
    "splent_cli/spl/spl-publish.md",
    "splent_cli/env/env-tokens.md",
    "marketplace/publishing.md",
}

#: Publishing a model goes through the marketplace now, which holds the only
#: UVLHub key. Nothing may send a developer off to mint one of their own.
UVLHUB_KEY_PATTERNS = (
    re.compile(r"UVLHUB_API_KEY"),
    re.compile(r"write_dataset"),
    re.compile(r"uvlhub\.io/developer/api-keys"),
)


def test_no_page_tells_you_to_get_a_uvlhub_key():
    offenders = []
    for page in PAGES:
        if page.rel in UVLHUB_KEY_EXEMPT:
            continue
        for pattern in UVLHUB_KEY_PATTERNS:
            if pattern.search(page.body):
                offenders.append(f"{page.rel}: {pattern.pattern}")
    assert not offenders, (
        "the marketplace holds the only UVLHub key, so no page may ask a "
        "developer for one\n" + "\n".join(offenders)
    )


def test_the_exemptions_still_say_the_key_is_gone():
    """A page exempted above must be denying the credential, not asking for it."""
    for rel in sorted(UVLHUB_KEY_EXEMPT):
        page = next(p for p in PAGES if p.rel == rel)
        lowered = page.body.lower()
        assert "marketplace" in lowered, (
            f"{rel} names the old key without the new story"
        )
        assert any(
            phrase in lowered
            for phrase in ("that is gone", "no longer", "never generate", "holds one")
        ), f"{rel} mentions the old key without saying it is gone"


def test_splent_catalog_is_not_mentioned():
    """The catalog repository is retired. SPL lines live on the marketplace."""
    offenders = [
        page.rel
        for page in PAGES
        if "splent_catalog" in page.body or "migrate-catalog" in page.body
    ]
    assert not offenders, (
        "splent_catalog was retired in favour of the marketplace, so no page "
        "may send a reader to it\n" + "\n".join(offenders)
    )


@pytest.mark.parametrize(
    "text,expected",
    [
        ("The channel gate", "the-channel-gate"),
        ("`spl:publish`", "splpublish"),
        # The site renders with the GFM parser, which keeps leading digits,
        # underscores and the hyphens left by removed punctuation.
        ("1. Make it a real SPLENT feature", "1-make-it-a-real-splent-feature"),
        ("14. Operator settings", "14-operator-settings"),
        ("The `register_asset` API", "the-register_asset-api"),
        ("`test_app` (session scope)", "test_app-session-scope"),
        ("2. No container_name", "2-no-container_name"),
        ("What it does", "what-it-does"),
    ],
)
def test_kramdown_anchor(text, expected):
    assert kramdown_anchor(text) == expected


@pytest.mark.parametrize(
    "front,source,href,expected",
    [
        # A permalink with no trailing slash is a file in its parent folder.
        (
            {"permalink": "/claude-code"},
            "claude-code/claude-code.md",
            "./installation",
            "/installation",
        ),
        (
            {"permalink": "/claude-code/installation"},
            "claude-code/installation.md",
            "../getting-started",
            "/getting-started",
        ),
        (
            {"permalink": "/tutorials/feature-with-claude-code"},
            "tutorials/feature-with-claude-code.md",
            "./create-feature",
            "/tutorials/create-feature",
        ),
        # A trailing slash makes the permalink itself the base.
        (
            {"permalink": "/claude-code/"},
            "claude-code/claude-code.md",
            "./installation",
            "/claude-code/installation",
        ),
        # No permalink: the pretty style serves the page as a directory.
        ({}, "getting-started.md", "./tutorials", "/getting-started/tutorials"),
        ({}, "getting-started.md", "/cli", "/cli"),
    ],
)
def test_relative_links_resolve_against_the_served_url(front, source, href, expected):
    page = Page(path=DOCS_ROOT / source, front=front, body="")
    assert _resolve(page, href) == expected
