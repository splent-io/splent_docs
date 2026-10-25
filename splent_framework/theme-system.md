---
layout: default
title: Theme system
parent: SPLENT Framework
permalink: /framework/theme-system
nav_order: 8
---

# Theme system
{: .no_toc }

A product's look comes from its features, like everything else it has. The framework gives a product its shells, loads the stylesheets features register in a fixed order and lets features fill the slots a shell opens. A theme feature draws the public website on top of that, and an optional skin feature lays a concrete aesthetic over the theme, so a product changes how it looks by selecting features and setting values, not by rewriting CSS.
{: .fs-4 .fw-300 }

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
<figcaption>The framework orders the stylesheets and resolves the shell, the theme draws the website, and the other features fill it.</figcaption>
</figure>

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Who does what

| Part | Gives |
|------|-------|
| The framework | The shells and `shell()`, the asset registry and its order, template hooks, the nav and menu registries, `param()` |
| A theme feature | The public shell's layout (`public_base.html`), its base stylesheet, the helpers and context it hands templates, and the settings a product decides its identity with |
| A skin feature | A palette and fonts for the theme, and a stylesheet that loads last |
| The product | Which theme and skin it selects, and the values it decides in `[tool.splent.config]` |
| Content features | Their nav entries, their pages, and what they put in the shell's slots |

---

## 1. Two shells

A product renders through two shells. The application shell is the signed-in interface every product has, `base_template.html`, which [`product:create`](/cli/product/create) writes. The public shell is the website, `public_base.html`, which the product's theme feature ships. A page names its shell instead of a file.

{% raw %}
```jinja
{% extends shell('public') %}
```
{% endraw %}

`shell('public')` resolves to `public_base.html` unless `SPLENT_SHELL_PUBLIC` names another template, so a product can point its website at a layout of its own and no page that extends the shell changes. [Layouts by shell](/framework/menus-and-shells#layouts-by-shell) covers the three shells and their settings.

The public shell is the page skeleton: a `<head>` with the stylesheets, a header with the brand and the nav, the regions a page fills through Jinja blocks, and a footer. Named hook slots let other features fill it, and it never hardcodes a product name, palette or font.

---

## 2. Stylesheets in order

Every feature registers its stylesheets and scripts with the asset registry, and the shell loads what the registry holds for it, by `order`.

```python
def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    register_asset(
        "css", "my_theme.assets", order=0, subfolder="css", filename="public.css"
    )
```

| Order | By convention |
|-------|---------------|
| Around `0` | The theme's base stylesheet |
| Around `100` | The stylesheets of the features, the default |
| Around `200` | A skin, which wins last |

The cascade is deterministic, so a skin overrides the base look and every feature's style without anybody editing them. `shell=` says which shell loads the file, see [Assets per shell](/framework/menus-and-shells#assets-per-shell).

### Design tokens

A theme reads its palette, fonts and radii from settings and writes them as CSS custom properties in `<head>`, before the stylesheets. Its stylesheet then reads every colour from a variable, never a literal, so reskinning a product means changing values.

```css
.site {
    background: var(--brand-bg);
    color: var(--brand-text);
    font-family: var(--brand-font-body);
}
.btn-primary {
    background: var(--brand-primary);
    color: var(--brand-primary-contrast);
}
```

The values are the theme's settings, declared in its `[tool.splent.config]` with the defaults the theme ships, so a product decides the ones it changes in its own `[tool.splent.config]` (see [Feature settings](/foundations/feature-settings)). One a settings panel should let an administrator change is a `runtime` parameter, read with `param()`.

---

## 3. Hook slots in the public shell

Any feature can add markup to the shell through its slots without editing it. The shell renders every callback registered for each slot, as the product's layout does (see [Template hooks](/foundations/extensibility/template-hooks)).

{% raw %}
```jinja
{% for hook in get_template_hooks("layout.head") %}{{ hook() | safe }}{% endfor %}
```
{% endraw %}

Which slots a public shell opens is the theme's choice, and the theme documents them. Naming them like the product layout's (`layout.head`, `layout.nav`, `layout.footer`, `layout.scripts`) lets a feature fill the same slot in either shell.

A page that has its own markup for a slot, and steps aside only when a feature contributes, uses `render_template_hooks(name)`, which returns the slot's joined output, empty when nobody contributed or every hook declined for this page. A home page can open a hero slot this way.

{% raw %}
```jinja
{% set contributed_hero = render_template_hooks("home.hero") %}
{% if contributed_hero %}{{ contributed_hero }}{% else %}…the page's own hero…{% endif %}
```
{% endraw %}

A hook meant for one page checks `request.endpoint` and returns `""` elsewhere.

---

## 4. Skins

A skin is a light feature with no domain logic, models or routes. It sets the theme's palette and fonts and registers its own stylesheet at order 200, so it cascades last.

```python
from splent_framework.blueprints.base_blueprint import create_blueprint

skin_ocean_bp = create_blueprint(__name__)

OCEAN_TOKENS = {
    "primary": "#1E63BD",
    "accent": "#0E9F8E",
    "bg": "#F5FAFC",
    # ... the other tokens the theme reads
}


def init_feature(app):
    # The skin's palette for the theme, and its stylesheet (order 200, so it
    # cascades last) on top of the theme's base public.css.
    from splent_framework.assets.asset_registry import register_asset

    app.config["MY_THEME_TOKENS"] = OCEAN_TOKENS
    register_asset(
        "css",
        "skin_ocean.assets",
        order=200,
        subfolder="css",
        filename="skin_ocean.css",
    )
```

`skin_ocean.css` lives under the feature's `assets/css/` and is served by its blueprint's asset route. It comes after the theme's base and every feature stylesheet, so it can override the base look while inheriting every variable. A skin's `init_feature` runs after the product's config, so the setting it writes is the one in force. Installing or removing a skin changes the whole public aesthetic with no edit to the theme or the product's templates.

---

## 5. The main nav

Each content feature declares its public nav entry in `init_feature` with `register_nav_item(key, label, href, order)` from `splent_framework.nav.nav_registry`, so the menu follows the product's derivation. Remove a feature and its entry is gone, add one and it shows up. The theme reads `get_nav_items()` and draws them by `order`, with whatever overrides of its own it offers on top. An entry with `children` (a list, or a callable read on every render) is drawn as a dropdown.

The signed-in application's menus come from another registry, the [menu registry](/framework/menus-and-shells#menu-entries).

---

## See also

- [Menus and shells](/framework/menus-and-shells). `shell()`, the menu registry and the assets of each shell
- [Template system](/framework/template-system). Template hooks and the product layout
- [Feature settings](/foundations/feature-settings). Where a theme's values come from
