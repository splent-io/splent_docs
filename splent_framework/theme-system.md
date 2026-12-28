---
layout: default
title: Theme system
parent: SPLENT Framework
permalink: /framework/theme-system
nav_order: 8
---

# Theme system
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A theme feature draws the public website, and a skin feature lays a palette and fonts over it. Your product selects both and sets their values.

## How the parts fit

| Part | Gives |
|------|-------|
| The framework | The shells and `shell()`, the asset registry and its order, template hooks, the nav and menu registries, `param()` |
| A theme feature | The public layout (`public_base.html`), its base stylesheet, the context its templates read, and the settings a product sets its identity with |
| A skin feature | A palette and fonts for the theme, and a stylesheet that loads last |
| The product | Which theme and skin it selects, and the values it sets in `[tool.splent.config]` |
| Content features | Their pages, their nav entries and what they put in the shell's slots |

<figure class="splent-figure">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="th-fig-title">
  <title id="th-fig-title">What the framework gives a theme, and what the features add</title>
  <defs>
    <marker id="th-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">STYLESHEETS, BY ORDER</text>
  <rect x="20" y="36" width="230" height="44" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="63" font-size="12" fill="var(--fg)">the theme's base, order 0</text>
  <rect x="20" y="88" width="230" height="44" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="115" font-size="12" fill="var(--fg)">feature styles, around 100</text>
  <rect x="20" y="140" width="230" height="44" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="36" y="167" font-size="12" fill="var(--fg)">a skin's stylesheet, order 200</text>

  <text x="20" y="214" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">VALUES</text>
  <rect x="20" y="226" width="230" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="249" font-size="12" fill="var(--fg)">the theme's settings,</text>
  <text x="36" y="267" font-size="12" fill="var(--fg)">decided by the product</text>

  <line x1="252" y1="110" x2="296" y2="130" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>
  <line x1="252" y1="254" x2="296" y2="200" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>

  <rect x="300" y="36" width="210" height="246" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="405" y="62" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">shell('public')</text>
  <text x="405" y="80" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the layout a theme ships</text>
  <rect x="316" y="96" width="178" height="30" rx="4" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="405" y="115" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">layout.head</text>
  <rect x="316" y="134" width="178" height="30" rx="4" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="405" y="153" text-anchor="middle" font-size="11" fill="var(--fg)">the nav, from the features</text>
  <rect x="316" y="172" width="178" height="62" rx="4" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="405" y="198" text-anchor="middle" font-size="11" fill="var(--fg)">block content</text>
  <text x="405" y="218" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the page</text>
  <rect x="316" y="242" width="178" height="30" rx="4" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="405" y="261" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">layout.scripts</text>

  <line x1="556" y1="110" x2="512" y2="110" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>
  <line x1="556" y1="150" x2="512" y2="150" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>
  <line x1="556" y1="203" x2="512" y2="203" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>

  <text x="560" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FEATURES</text>
  <rect x="560" y="88" width="180" height="44" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="576" y="114" font-size="11" fill="var(--fg)">fill the shell's slots</text>
  <rect x="560" y="140" width="180" height="44" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="576" y="166" font-size="11" fill="var(--fg)">register nav entries</text>
  <rect x="560" y="192" width="180" height="44" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="576" y="218" font-size="11" fill="var(--fg)">serve the pages</text>
</svg>
</figure>

---

## Extending the public shell

{% raw %}
```jinja
{% extends shell('public') %}

{% block content %}
  <h1>{{ _('Upcoming events') }}</h1>
{% endblock %}
```
{% endraw %}

`shell('public')` resolves to `public_base.html`, the layout the theme ships. A product points its website at a layout of its own with `SPLENT_SHELL_PUBLIC`, and no page changes.

```toml
[tool.splent.config]
SPLENT_SHELL_PUBLIC = "my_site_base.html"
```

See [every shell and its setting](/framework/menus-and-shells#layouts-by-shell).

---

## Loading stylesheets in order

```python
def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    register_asset(
        "css", "my_theme.assets", order=0, subfolder="css", filename="public.css"
    )
```

The shell loads stylesheets and scripts by `order`, lowest first.

| Order | By convention |
|-------|---------------|
| Around `0` | The theme's base stylesheet |
| Around `100` | Each feature's stylesheet, the default |
| Around `200` | A skin, which wins last |

`shell=` says [which shell loads the file](/framework/menus-and-shells#assets-per-shell).

---

## Styling with design tokens

```css
.btn-primary {
    background: var(--brand-primary);
    color: var(--brand-primary-contrast);
}
```

A theme writes its palette, fonts and radii as CSS custom properties in `<head>`, and its stylesheet reads every colour from a variable, never a literal.

The values are the theme's settings. Your product changes them in its `[tool.splent.config]` (see [Feature settings](/foundations/feature-settings)). Make one a `runtime` parameter, read with `param()`, when an administrator should change it from a panel.

---

## Adding a skin

```python
from splent_framework.blueprints.base_blueprint import create_blueprint

skin_ocean_bp = create_blueprint(__name__)

OCEAN_TOKENS = {"primary": "#1E63BD", "accent": "#0E9F8E", "bg": "#F5FAFC"}


def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    app.config["MY_THEME_TOKENS"] = OCEAN_TOKENS
    register_asset(
        "css", "skin_ocean.assets", order=200, subfolder="css", filename="skin_ocean.css"
    )
```

A skin has no models and no routes of its own. It gives the theme its tokens and registers a stylesheet from its `assets/css/` at order 200. It must require the theme, so it loads after it and its tokens are the ones the theme reads.

---

## Filling the public shell's slots

{% raw %}
```jinja
{% for hook in get_template_hooks("layout.head") %}{{ hook() | safe }}{% endfor %}
```
{% endraw %}

A feature adds markup to the shell through its slots, with [template hooks](/foundations/extensibility/template-hooks). The theme chooses which slots it opens and documents them. Name them like the product layout's (`layout.head`, `layout.nav`, `layout.footer`, `layout.scripts`) and a feature fills the same slot in either shell.

### Keeping a fallback for an empty slot

{% raw %}
```jinja
{% set hero = render_template_hooks("home.hero") %}
{% if hero %}{{ hero }}{% else %}<section class="hero">{{ _('Welcome') }}</section>{% endif %}
```
{% endraw %}

`render_template_hooks(name)` returns the slot's joined output, empty when no hook drew anything. A hook meant for one page checks `request.endpoint` and returns `""` elsewhere.

---

## Adding an entry to the main nav

```python
from splent_framework.nav.nav_registry import register_nav_item


def init_feature(app):
    register_nav_item("events", "Events", "/events", order=20)
```

The theme reads the entries with `get_nav_items()`, sorted by `order`, and draws them.

| Argument | Default | Meaning |
|----------|---------|---------|
| `key` | Required | Stable identifier. Registering it again replaces the entry |
| `label` | Required | The text, translated when the theme draws it |
| `href` | Required | The URL the entry opens |
| `order` | `100` | Lower first, ties by label |
| `icon` | `None` | An icon name |
| `children` | `None` | Makes it a dropdown. A list of `{"label", "href"}`, or a function that returns one on every render. If the function fails, the entry is a plain link |

The signed-in application has [its own menus](/framework/menus-and-shells#menu-entries).
