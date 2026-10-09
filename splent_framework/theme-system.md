---
layout: default
title: Theme system
parent: SPLENT Framework
permalink: /framework/theme-system
nav_order: 8
---

# Theme system (dual-shell, tokens, skins)
{: .no_toc }

SPLENT separates the *public website* of a product from its *admin/app
interface*, and makes the public look fully data-driven. A product becomes its
own website by setting config, not by rewriting CSS. The whole system is
delivered by `splent_feature_theme`, with optional *skin* features layering a
concrete aesthetic on top.

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## 1. The dual-shell idea

A SPLENT product renders through **two distinct shells**.

- **The public shell**. Provided by `splent_feature_theme` via
  `public_base.html`. This is the brand-agnostic, marketing-facing website
  (landing, events, sponsors, etc.). It is built entirely from design tokens and
  product config, so it carries no product-specific markup of its own.
- **The admin shell**. The authenticated app interface where the actual
  application lives.

Public pages extend the theme's base template.

{% raw %}
```jinja
{% extends "public_base.html" %}
```
{% endraw %}

The public shell defines the page skeleton (`<head>` with brand tokens and the
base stylesheet, a `site-header` with brand/nav/language switcher, hero and
content regions, and a `site-footer`), plus a set of named **hook slots** and
Jinja **blocks** that downstream features fill in. The shell never hardcodes a
product name, palette, or font.

---

## 2. Design tokens → `:root { --brand-* }`

The look of the public shell is driven by a small set of **design tokens**
defined in `tokens.py`. These are neutral defaults.

```python
DEFAULT_TOKENS = {
    "primary": "#6366f1",
    "primary_contrast": "#ffffff",
    "accent": "#10b981",
    "bg": "#ffffff",
    "surface": "#f8fafc",
    "text": "#1f2933",
    "heading": "#0f172a",
    "muted": "#64748b",
    "border": "#e5e9f0",
    "radius": "14px",
    "container": "1140px",
    "font_body": "'Inter', system-ui, sans-serif",
    "font_heading": "'Inter', system-ui, sans-serif",
    "font_display": "'Inter', system-ui, sans-serif",
    "font_url": "https://fonts.googleapis.com/css2?family=Inter:...&display=swap",
}
```

Each token key maps to a CSS custom property under `--brand-*` (the `font_url`
token is the one exception; it is a font stylesheet URL, not a CSS var).

```python
_CSS_VAR = {
    "primary": "--brand-primary",
    "primary_contrast": "--brand-primary-contrast",
    "accent": "--brand-accent",
    "bg": "--brand-bg",
    "surface": "--brand-surface",
    ...
    "font_display": "--brand-font-display",
}
```

### Overriding tokens via `THEME_TOKENS`

A product (or a skin feature) sets `THEME_TOKENS` in `app.config`. `get_tokens`
merges those overrides over the defaults, then lets the admin Appearance editor
have the last word. The `brand_*` settings stored there (`brand_primary`,
`brand_accent`, `brand_bg`, `brand_surface`, `brand_text`, `brand_heading`)
win over `THEME_TOKENS`. Only non-`None` values win from `THEME_TOKENS`, and
only non-empty ones from the panel.

```python
def get_tokens(app) -> dict:
    """Merge runtime settings over product/skin overrides over defaults.

    Order (highest wins): admin Appearance settings (``brand_*``) >
    ``app.config['THEME_TOKENS']`` (product/skin) > DEFAULT_TOKENS.
    """
    tokens = dict(DEFAULT_TOKENS)
    overrides = (app.config.get("THEME_TOKENS") if app is not None else None) or {}
    tokens.update({k: v for k, v in overrides.items() if v is not None})
    # Runtime overrides from the settings store (admin-editable Appearance).
    try:
        from splent_framework.services.service_locator import service_proxy

        svc = service_proxy("SettingsService")
        for tk in ("primary", "accent", "bg", "surface", "text", "heading"):
            v = svc.get(f"brand_{tk}", None)
            if v:
                tokens[tk] = v
    except Exception:
        pass
    return tokens
```

`get_tokens` reads one `THEME_TOKENS` dict, and a skin replaces it whole. Every
skin assigns `app.config["THEME_TOKENS"]` in its `init_feature`, which runs
after the product's config is loaded, so with a skin installed the product's own
`THEME_TOKENS` are discarded. A product with a skin adjusts its colours through
the Appearance `brand_*` settings instead. `THEME_TOKENS` in the product's config
only takes effect when no skin is installed.

The merged tokens are rendered into a `:root` block by `tokens_to_css`.

```python
def tokens_to_css(tokens: dict) -> str:
    lines = [f"  {_CSS_VAR[k]}: {tokens[k]};" for k in _CSS_VAR if k in tokens]
    return ":root {\n" + "\n".join(lines) + "\n}"
```

The public shell loads the brand font if present, emits that block inline in
`<head>`, and then every stylesheet declared through the asset registry, in
order. The base stylesheet (which references the vars) is one of them. The
theme registers it at order 0 from its `init_feature`, feature stylesheets sit
around 100 and skins at 200, so the cascade is deterministic.

{% raw %}
```jinja
{% if theme_tokens and theme_tokens.font_url %}
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{{ theme_tokens.font_url }}">
{% endif %}
<style id="brand-tokens">{{ theme_tokens_css | safe }}</style>
{# Feature stylesheets, declared via register_asset(); emitted in a
   deterministic, deduplicated order (theme base ~0, features ~100, skins ~200). #}
{% for href in get_assets('css') %}<link rel="stylesheet" href="{{ href }}">
{% endfor %}
```
{% endraw %}

```python
def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    register_asset(
        "css", "theme.assets", order=0, subfolder="css", filename="public.css"
    )
```

`public.css` is **brand-agnostic**. Every colour, font, and radius is read from
a `--brand-*` var, never a literal.

```css
body.cms-public {
    background: var(--brand-bg);
    color: var(--brand-text);
    font-family: var(--brand-font-body);
}
.btn-primary {
    background: var(--brand-primary);
    color: var(--brand-primary-contrast);
}
```

> **Reskinning a product means changing tokens, not rewriting CSS.** This is
> what replaces the old "one css and that's it" approach.

The tokens, their CSS, the block renderer, the automatic breadcrumb trail and
the site config are all exposed to templates by `inject_context_vars`.

```python
return {
    "theme_tokens": tokens,
    "theme_tokens_css": tokens_to_css(tokens),
    "render_block": _make_render_block(),
    "auto_breadcrumb": auto_breadcrumb,
    "site": site,
}
```

`auto_breadcrumb(page_title, mode)` returns the trail derived from the current
URL, the page title and the composed nav, or `None` when the `site_breadcrumbs`
mode hides it on that page. The shell calls it only when the page passed no
explicit `breadcrumb`, which always wins.

---

## 3. Composable blocks + `render_block`

Beyond the page skeleton, the theme offers reusable, self-contained UI
**blocks** living in `templates/blocks/<name>.html`. They are rendered through a
`render_block` helper injected into the template context.

```python
def _make_render_block():
    from flask import render_template
    from markupsafe import Markup

    def render_block(name, **context):
        """Render a composable theme block: templates/blocks/<name>.html."""
        return Markup(render_template(f"blocks/{name}.html", **context))

    return render_block
```

Inside any template you compose blocks declaratively.

{% raw %}
```jinja
{{ render_block('hero', title=site.name, subtitle=site.tagline) }}
```
{% endraw %}

The return value is wrapped in `Markup`, so the rendered HTML is injected as-is
(not escaped) inside autoescaped templates. Blocks pair with the component
classes already in `public.css` (`.block-hero`, `.card-grid`, `.feature-grid`,
`.cta-banner`, `.countdown`, `.logo-wall`, `.gallery-grid`, …), so the look
stays consistent across products and skins.

---

## 4. Hook slots in the public shell

The public shell exposes named **template hook slots**, so any feature can
inject markup into the shell without editing it. The shell iterates the hooks
registered for each slot.

{% raw %}
```jinja
{% for hook in get_template_hooks("layout.head") %}{{ hook() | safe }}{% endfor %}
```
{% endraw %}

The slots provided by `public_base.html` are listed below.

| Slot                | Location                                                        |
| ------------------- | --------------------------------------------------------------- |
| `layout.head`       | end of `<head>` (styles, meta), after the registered stylesheets |
| `layout.body_start` | right after `<body>` opens                                      |
| `layout.nav`        | inside the main `<nav>`, after the feature entries              |
| `layout.nav.end`    | far right of the `<nav>`, after the language switcher (the account control lives here) |
| `layout.hero`       | before the `hero` block                                         |
| `layout.footer`     | inside the footer social list                                   |
| `layout.scripts`    | end of `<body>`, after the registered scripts                   |

Each slot also coexists with a Jinja {% raw %}`{% block %}`{% endraw %} (`head`, `hero`, `content`,
`scripts`) for page-level overrides.

The home page (`splent_feature_public`) opens two more slots of its own, so
content features compose the landing instead of the product hardcoding it.

| Slot           | Behaviour | Who fills it |
| -------------- | --------- | ------------ |
| `home.hero`    | exclusive with fallback. When any feature renders something here, it **is** the hero and the shell's own `SITE_*` hero is not drawn | a feature that owns the headline moment, e.g. `editions` renders the current edition (dates, venue, countdown, registration) |
| `home.section` | additive, ordered by the `order` given at registration | `events` (upcoming events, order 20), `partners` (logo strip, 30), `media` (latest photos, 40)… |

The fallback shape uses `render_template_hooks(name)`, a Jinja global that
returns the joined output of a slot as one `Markup` string. An empty result
means nobody contributed (or every hook declined for this page), which is
what lets a template keep a built-in fallback.

{% raw %}
```jinja
{% set contributed_hero = render_template_hooks("home.hero") %}
{% if contributed_hero %}{{ contributed_hero }}{% else %}…shell hero from SITE_*…{% endif %}
```
{% endraw %}

Hooks that apply to one page only check `request.endpoint` (`"public.index"`
for the home) and return `""` elsewhere.

### Flashed messages

A feature that sends the reader somewhere after an action says what happened
with Flask's `flash()`, and the public shell shows it. A sign-up that ends on
the home page and a form that redirects after saving both rely on this. The
messages appear in a `container site-flashes` block between the header (with
its breadcrumb) and the hero, one `<div class="alert alert-<kind>">` each.

| Category passed to `flash()` | Shown as | Announced |
| ---------------------------- | -------- | --------- |
| `success`, `info`, `warning` | that kind | politely (`role="status"`) |
| `danger`, `error`            | `danger`  | at once (`role="alert"`) |
| anything else                | `info`    | politely (`role="status"`) |

The left border of each alert takes its colour from the brand tokens
(`--brand-success`, `--brand-primary` for info, `--brand-warning`,
`--brand-danger`), with neutral fallbacks, so a skin restyles them by setting
those tokens.

Some pages show their messages in a box of their own, such as a contact form
or a login page that uses the public layout. The shell renders the page
content first and leaves out any message the page already shows, so nothing
appears twice. A message counts as already shown only when it is the whole
text of an element in the page. The same words inside a sentence of body copy
do not count, so the shell still shows a "Welcome" flash on a page whose
copy says "Welcome" in the middle of a paragraph. Pages need no change for this. The `content`
block is still the one they fill.

---

## 5. Skins as light features (tokens + `skin.css` via the asset registry)

A **skin** is a deliberately light feature. It does not add domain logic,
models, or routes. It only (a) sets `THEME_TOKENS` and (b) registers its own
stylesheet through the asset registry, at order 200 so it cascades last.
`splent_feature_skin_arcade` is the reference example. Here is its `__init__.py`.

```python
from splent_framework.blueprints.base_blueprint import create_blueprint

skin_arcade_bp = create_blueprint(__name__)

# Design tokens (the real innosoftdays.com palette/fonts, cleaned up).
ARCADE_TOKENS = {
    "primary": "#1E63BD",
    "primary_contrast": "#FFFFFF",
    "accent": "#EAA903",
    "bg": "#FAFCE6",
    "surface": "#FFFFFF",
    "text": "#1B2430",
    "heading": "#0B1320",
    "muted": "#5B6472",
    "border": "#0B1320",
    "radius": "10px",
    "container": "1160px",
    "font_body": "'Roboto', system-ui, sans-serif",
    "font_heading": "'Pixelify Sans', system-ui, cursive",
    "font_display": "'Pixelify Sans', system-ui, cursive",
    "font_url": "https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@400;500;600;700&family=Roboto:wght@400;500;700&display=swap",
}


def init_feature(app):
    # A skin sets the theme tokens and registers its stylesheet (order 200, so it
    # cascades last) on top of the theme's brand-agnostic base public.css.
    from splent_framework.assets.asset_registry import register_asset

    app.config["THEME_TOKENS"] = ARCADE_TOKENS
    register_asset(
        "css",
        "skin_arcade.assets",
        order=200,
        subfolder="css",
        filename="skin_arcade.css",
    )


def inject_context_vars(app):
    return {}
```

Its `hooks.py` registers nothing. Because `get_assets('css')` sorts stylesheets
by `order`, `skin_arcade.css` is emitted after `public.css` (order 0) and after
every feature stylesheet (around 100), so it can override or extend the base
look while still inheriting all the `--brand-*` vars the tokens set. The file
itself lives under the feature's `assets/css/` and is served by the blueprint's
asset route. Installing or removing a skin feature changes the entire public
aesthetic with no edits to the theme or to product templates.

---

## 6. Product-level config (`SITE_*` → `site.*`)

The theme never hardcodes a product's identity. Instead, `inject_context_vars`
builds a single `site` object for templates. The name, tagline and logo come
from the admin Appearance editor first, then from `app.config['SITE_*']`,
which the theme's own `config.py` fills from the `.env` (`SITE_NAME`,
`SITE_TAGLINE`, `SITE_BRAND_MODE`, `SITE_LOGO_SIZE`, `SITE_BREADCRUMBS`). The
main nav is composed from the installed features and the admin Menus editor
(see below). Everything else is read from `app.config['SITE_*']`.

```python
site = {
    "name": _s(
        "site_name",
        app.config.get("SITE_NAME") or os.getenv("SPLENT_APP") or "Site",
    ),
    "tagline": _s("site_tagline", app.config.get("SITE_TAGLINE", "")),
    "nav": nav,
    "footer_nav": footer_nav,
    "social": app.config.get("SITE_SOCIAL", []),
    "event": app.config.get("SITE_EVENT", {}),
    "sponsors": app.config.get("SITE_SPONSORS", []),
    "logo": _s("site_logo", app.config.get("SITE_LOGO", "")),
    "gallery": app.config.get("SITE_GALLERY", []),
    "hero_eyebrow": app.config.get("SITE_HERO_EYEBROW", ""),
    "hero_actions": app.config.get("SITE_HERO_ACTIONS", []),
    "highlights_title": app.config.get("SITE_HIGHLIGHTS_TITLE", ""),
    "highlights": app.config.get("SITE_HIGHLIGHTS", []),
    "sponsors_title": app.config.get("SITE_SPONSORS_TITLE", "Patrocinadores"),
    "gallery_title": app.config.get("SITE_GALLERY_TITLE", "Galería"),
    "cta": app.config.get("SITE_CTA", {}),
}
```

`_s(key, default)` reads a runtime setting from the admin Appearance editor and
falls back to `default` when it is unset. `nav` and `footer_nav` come from
`compose_nav(app, _translate)` and `compose_footer_nav(app, _translate)` in the
theme's `nav.py`.

| Config key             | `site.*`           | Used for                              |
| ---------------------- | ------------------ | ------------------------------------- |
| `SITE_NAME`            | `site.name`        | brand name, title, footer (the Appearance setting `site_name` wins) |
| `SITE_TAGLINE`         | `site.tagline`     | meta description, hero subtitle (the Appearance setting `site_tagline` wins) |
| `SITE_NAV`             | `site.nav`         | header nav links, legacy fallback only (see below) |
| `SITE_SOCIAL`          | `site.social`      | footer social links                   |
| `SITE_LOGO`            | `site.logo`        | brand logo `<img>` (the Appearance setting `site_logo` wins) |
| `SITE_EVENT`           | `site.event`       | countdown + event eyebrow (fallback; the `editions` feature owns this through `home.hero`) |
| `SITE_SPONSORS`        | `site.sponsors`    | sponsor logo wall (fallback; the `partners` feature owns this through `home.section`) |
| `SITE_HIGHLIGHTS`      | `site.highlights`  | feature/highlight grid                |
| `SITE_HERO_ACTIONS`    | `site.hero_actions`| hero call-to-action buttons           |
| `SITE_GALLERY`         | `site.gallery`     | image gallery (fallback; the `media` feature owns this through `home.section`, see `MEDIA_HOME_COUNT`) |
| `SITE_CTA`             | `site.cta`         | bottom call-to-action banner          |

`site.footer_nav` has no config key. It is the row of links the admin Menus
editor stores under the `site_footer_nav` setting, custom links only, and the
shell draws it before the social list when it is not empty.

### The main nav

`site.nav` is not read from config. Each content feature declares its entry in
`init_feature` with `register_nav_item(key, label, href, order)` from
`splent_framework.nav.nav_registry`, so the menu tracks the product's
derivation. Install a feature and its entry appears; remove it and the entry
goes. The admin Menus editor stores an override under the `site_nav` setting
that reorders, hides or relabels those entries and adds custom links.
`compose_nav` reconciles the two at render time. The override drives order,
visibility and labels, entries of features no longer installed are dropped,
and newly installed ones are appended. Without an override the registered
entries render by `order`. `SITE_NAV` in `app.config` is used only when no
feature registered an entry and no override exists. Labels go through gettext,
so they follow the active locale.

### Which entry is current

The shell marks one entry of the main nav as the page being read, with the
`is-active` class and `aria-current="page"`. An entry matches when the request
path is its address or lies below it (`/marketplace/spls` lies below
`/marketplace`). When several entries match, the one with the longest address
wins, so on `/marketplace/spls` a "Product lines" entry at `/marketplace/spls`
is marked and "Marketplace" at `/marketplace` is not. When two entries share
the same address, the first one is marked. At most one entry is ever current,
which is what a screen reader expects of `aria-current="page"`. The home entry
(`/`) only matches the home page itself.

The shell consumes `site.*` directly for brand, nav, and footer.

{% raw %}
```jinja
<a class="site-brand" href="/">
    {% if site.logo %}<img class="site-brand__logo" src="{{ url_for('static', filename=site.logo) }}" alt="{{ site.name }}">{% endif %}
    <span class="site-brand__name">{{ site.name }}</span>
</a>
<nav class="site-nav" aria-label="Main navigation">
    {% for item in site.nav %}<a href="{{ item.href }}">{{ item.label }}</a>{% endfor %}
    ...
</nav>
```
{% endraw %}

### Language switcher

`inject_context_vars` also resolves the active locale via Flask-Babel and the
list of supported locales.

```python
try:
    from flask_babel import get_locale as _get_locale
    site["locale"] = str(_get_locale() or app.config.get("BABEL_DEFAULT_LOCALE", "en"))
except Exception:
    site["locale"] = app.config.get("BABEL_DEFAULT_LOCALE", "en")
site["locales"] = app.config.get("BABEL_SUPPORTED_LOCALES", ["en"])
```

The shell renders a switcher only when more than one locale is supported.

{% raw %}
```jinja
{% if site.locales and site.locales | length > 1 %}
<span class="lang-switch">
    {% for lc in site.locales %}<a class="lang-switch__opt {{ 'is-active' if lc == site.locale else '' }}"
        href="{{ url_for('theme.set_language', code=lc) }}">{{ lc | upper }}</a>{% endfor %}
</span>
{% endif %}
```
{% endraw %}

---

## 7. The home is composed by features (and reusable across products)

The home template in `splent_feature_public` (`templates/public/index.html`)
is generic and knows no content feature. Two things fill it.

1. **Content features**, through the `home.hero` and `home.section` slots
   (section 4). Install `events` and the next events appear; install
   `partners` and the logo strip appears; install `editions` and the hero
   becomes the current edition with its countdown. Remove a feature and its
   section disappears on its own. Anything editorial that changes from one
   edition to the next lives in a feature with an admin screen, never in
   `config.py`.
2. **Product brand copy** from `site.*` (`SITE_*` config). These are the name, tagline,
   highlights, hero actions and the closing CTA. These read the same for every
   edition, so config is the right place. `SITE_EVENT`, `SITE_SPONSORS` and
   `SITE_GALLERY` remain as zero-feature fallbacks and are ignored the moment
   a feature contributes the equivalent section.

Each config-driven section is guarded with an {% raw %}`{% if %}`{% endraw %}, and the shell hero
is drawn only when no feature rendered `home.hero`.

{% raw %}
```jinja
{% block hero %}
{% set contributed_hero = render_template_hooks("home.hero") %}
{% if contributed_hero %}
{{ contributed_hero }}
{% else %}
<section class="block block-hero hero--home">
    <div class="container">
        {% set ev_eyebrow = ('Edición ' ~ site.event.edition ~ ' · ' ~ site.event.dates ~ ' · ' ~ site.event.venue)
                            if (site.event and site.event.iso) else site.hero_eyebrow %}
        {% if ev_eyebrow %}<p class="hero-eyebrow">{{ ev_eyebrow }}</p>{% endif %}
        <h1 class="hero-title">{{ site.name }}</h1>
        <p class="hero-subtitle">{{ site.tagline }}</p>

        {% if site.event and site.event.iso %}
        <div class="countdown" data-target="{{ site.event.iso }}"> ... </div>
        {% endif %}

        {% if site.hero_actions %}
        <p class="hero-actions">
            {% for a in site.hero_actions %}<a class="btn {{ a.class | default('btn-primary') }}"
                href="{{ a.href }}">{{ a.label }}</a>{% endfor %}
        </p>
        {% endif %}
    </div>
</section>
{% endif %}
{% endblock %}
```
{% endraw %}

The countdown markup (`.countdown[data-target]`) is driven by the theme's
`countdown.js`, a shell asset registered like `lightbox.js`, so any feature
that announces a date (the edition hero, a call for papers) reuses it without
shipping a timer.

The same goes for pictures. `lightbox.js` opens every image inside `.prose`,
anything marked `data-lightbox`, and every image inside a gallery
(`.gallery-grid` or any element marked `data-lightbox-gallery`) large over
the darkened page, with previous/next, keyboard and swipe navigation and a
slideshow inside a gallery. A feature that renders a photo grid only has to
wrap each thumbnail in a link to the full-size file (no `target="_blank"`;
the link is what the lightbox opens and what remains without JavaScript)
inside a `.gallery-grid`. Control labels are translated by the shell through
`data-lightbox-*` attributes on `<body>`. Pages that drive it themselves use
`window.splentLightbox` (`open(img, {play})`, `next()`, `prev()`, `refresh()`,
`close()`); a gallery that grows while the slideshow runs (infinite scroll)
listens for `splent:lightbox:end` on the grid, appends the next page and
calls `refresh()` then `next()`, which is what the media feature's gallery
does. A grid may set its own pace with `data-slideshow-ms`.

Highlights and the CTA banner follow the same pattern, presenting the section
only when its config exists, and the feature sections render in between.

{% raw %}
```jinja
{% for hook in get_template_hooks("home.section") %}{{ hook() | safe }}{% endfor %}
```
{% endraw %}

{% raw %}
```jinja
{% if site.highlights %}
<section class="container section">
    {% if site.highlights_title %}<h2 class="section-title">{{ site.highlights_title }}</h2>{% endif %}
    <div class="feature-grid">
        {% for h in site.highlights %}
        <div class="feature">
            {% if h.icon %}<span class="feature__icon">{{ h.icon }}</span>{% endif %}
            <h3>{{ h.title }}</h3>
            {% if h.text %}<p>{{ h.text }}</p>{% endif %}
        </div>
        {% endfor %}
    </div>
</section>
{% endif %}

{% if site.cta and site.cta.title %}
<section class="cta-banner">
    <div class="container">
        <h2>{{ site.cta.title }}</h2>
        {% if site.cta.text %}<p>{{ site.cta.text }}</p>{% endif %}
        <a class="btn btn-primary" href="{{ site.cta.href | default('#') }}">{{ site.cta.button | default(_('Learn more')) }}</a>
    </div>
</section>
{% endif %}
```
{% endraw %}

The result is that the **same** landing template serves many products. One product
ships a conference site with the current edition's countdown, its programme
and a sponsor strip; another ships a lab landing with highlights, projects
and a CTA, purely by choosing features and setting `SITE_*` config, plus the
active skin. No template forks, no per-product CSS.

---

## Putting it together

1. **`splent_feature_theme`** supplies the public shell (`public_base.html`),
   the brand-agnostic base stylesheet (`public.css`), the design-token engine
   (`tokens.py`), the `render_block` helper, and the `site` context.
2. **A product** sets its identity through `SITE_*` config (and optionally
   `THEME_TOKENS`, which only applies when no skin is installed), turning the
   shell into *its* website.
3. **A skin feature** (e.g. `splent_feature_skin_arcade`) overrides the palette
   and fonts via `THEME_TOKENS` and registers `skin.css` through the asset
   registry at order 200, a complete reskin with no template edits.
4. **`splent_feature_public`** ships a home that any product can reuse
   unchanged. Content features fill its `home.hero` and `home.section` slots
   and the product's `SITE_*` config supplies the brand copy.
