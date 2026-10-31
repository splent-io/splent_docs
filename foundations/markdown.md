---
layout: default
title: Markdown and code
parent: Foundations
permalink: /foundations/markdown
nav_order: 10
---

# Markdown and code
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

Every feature that stores written material renders it through one function, `render_markdown`. Cutting a stored body down to an allowlist is a security decision, and one copy of it is easier to keep right than several.

```python
from splent_framework.markdown import render_markdown

@bp.route("/page/<slug>")
def page(slug):
    page = service.get(slug)
    return render_template("page.html", body_html=render_markdown(page.body_md))
```

The result is `Markup`, so your template renders it with `{% raw %}{{ body_html }}{% endraw %}` and no filter.

{: .warning }
> Never write `| safe` on a raw stored body, which runs whatever it contains. A body stored as HTML, from a rich text editor, goes through the [`rich_text` filter](/framework/template-system#stored-rich-text) instead.

---

## What it does to a body
{: #what-it-does-in-this-order }

<figure class="splent-figure">
<svg viewBox="0 0 760 222" role="img" aria-labelledby="md-fig-title">
  <title id="md-fig-title">The render_markdown pipeline</title>
  <defs>
    <marker id="md-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="24" width="124" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="82" y="56" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">body_md</text>
  <text x="82" y="80" text-anchor="middle" font-size="11" fill="var(--fg-muted)">what was stored</text>

  <line x1="146" y1="64" x2="165" y2="64" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#md-arrow)"/>

  <rect x="169" y="24" width="124" height="80" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="189" cy="44" r="10" fill="var(--brand)"/>
  <text x="189" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">1</text>
  <text x="231" y="49" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Parse</text>
  <text x="231" y="74" text-anchor="middle" font-size="11" fill="var(--fg-muted)">GitHub-flavoured,</text>
  <text x="231" y="90" text-anchor="middle" font-size="11" fill="var(--fg-muted)">raw HTML allowed</text>

  <line x1="295" y1="64" x2="314" y2="64" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#md-arrow)"/>

  <rect x="318" y="24" width="124" height="80" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="338" cy="44" r="10" fill="var(--brand)"/>
  <text x="338" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">2</text>
  <text x="386" y="49" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Highlight</text>
  <text x="380" y="74" text-anchor="middle" font-size="11" fill="var(--fg-muted)">code blocks, by</text>
  <text x="380" y="90" text-anchor="middle" font-size="11" fill="var(--fg-muted)">Pygments, into spans</text>

  <line x1="444" y1="64" x2="463" y2="64" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#md-arrow)"/>

  <rect x="467" y="24" width="124" height="80" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="487" cy="44" r="10" fill="var(--brand)"/>
  <text x="487" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">3</text>
  <text x="535" y="49" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Sanitise</text>
  <text x="529" y="74" text-anchor="middle" font-size="11" fill="var(--fg-muted)">all of it, by nh3,</text>
  <text x="529" y="90" text-anchor="middle" font-size="11" fill="var(--fg-muted)">against one allowlist</text>

  <line x1="593" y1="64" x2="612" y2="64" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#md-arrow)"/>

  <rect x="616" y="24" width="124" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="678" y="56" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">Markup</text>
  <text x="678" y="80" text-anchor="middle" font-size="11" fill="var(--fg-muted)">rendered as is</text>

  <path d="M 529 106 V 150 H 548" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#md-arrow)"/>
  <rect x="552" y="128" width="188" height="72" rx="10" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.6" stroke-dasharray="4 4"/>
  <text x="566" y="150" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">external_links_new_tab</text>
  <text x="566" y="170" font-size="11" fill="var(--fg-muted)">adds target="_blank",</text>
  <text x="566" y="186" font-size="11" fill="var(--fg-muted)">then sanitises again</text>
  <path d="M 700 126 V 110" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#md-arrow)"/>
  <text x="290" y="170" text-anchor="middle" font-size="12" fill="var(--fg)">Highlighting runs before sanitising, so the</text>
  <text x="290" y="188" text-anchor="middle" font-size="12" fill="var(--fg)">highlighter's spans go through the allowlist too.</text>
</svg>
<figcaption>Nothing reaches the page without passing the allowlist, the framework's own markup included.</figcaption>
</figure>

It reads GitHub-flavoured markdown, with tables, strikethrough and bare URLs. Raw HTML is allowed and cleaned afterwards, since imported bodies contain it. Heading anchors, definition lists, footnotes and task lists are on.

Then it sanitises everything with nh3, against nh3's own allowlist plus a little more.

- `id`, `class`, `lang` and `title` on any element, for anchors, highlighting and imported styles. None of them can execute anything.
- `<input>` only as a disabled checkbox, which is what a task list is.
- URLs only with `http`, `https` or `mailto`.

---

## Opening external links in a new tab
{: #links-that-leave-the-site }

```python
render_markdown(page.body_md, external_links_new_tab=True)
```

Links with an absolute `http` or `https` address get `target="_blank"`. It is off by default, since the feature that owns the material decides. Every link already carries `rel="noopener noreferrer"`, and an author cannot choose a target, because the allowlist removes any target a body writes.

---

## Highlighting code
{: #code-highlighting }

Code is coloured on the server, at render time, by Pygments. No JavaScript is loaded, so code is never on screen uncoloured, and a page works printed or with JavaScript off.

```html
<pre><code class="language-bash">vagrant init ubuntu/trusty32 <span class="tok-c1">#comentario</span>
</code></pre>
```

A language without a lexer renders plain, and never raises. Blocks tagged `text`, `txt` or `plaintext` are left alone, since colouring pasted output invents structure. Whitespace is never wrapped in markup.

### Styling the colours
{: #styling-it }

Token classes carry a `tok-` prefix, so they never clash with classes an imported body brings. Your theme maps them to a few custom properties, and a skin with a dark panel overrides them in one block.

```css
.site {
    --code-comment: #7c8797;
    --code-keyword: #ff7bbf;
    --code-string:  #8ddb8d;
    --code-number:  #ffb86c;
    --code-name:    #c9a6ff;
    --code-builtin: #79c0ff;
    --code-added:   #8ddb8d;
    --code-removed: #ff8080;
}
```

Check the contrast against the panel, 4.5:1 at least. Colour only what carries meaning, and let punctuation and plain names inherit the text colour.
