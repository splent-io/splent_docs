---
layout: default
title: Theme system
parent: SPLENT Framework
permalink: /framework/theme-system
nav_order: 8
---

# Theme system
{: .no_toc }

`splent_feature_theme` gives a product a public website, separate from its admin and app interface. The website's look comes from design tokens and its identity from config, so a product becomes its own website by setting values, not by rewriting CSS. Optional *skin* features lay a concrete aesthetic on top.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 410" role="img" aria-labelledby="th-fig-title">
  <title id="th-fig-title">How the theme, its tokens and the hook slots fit together</title>
  <defs>
    <marker id="th-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">TOKENS, HIGHEST WINS</text>
  <rect x="20" y="34" width="230" height="40" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="34" y="51" font-size="12" font-weight="600" fill="var(--fg-strong)">Admin Appearance</text>
  <text x="34" y="66" font-size="11" fill="var(--fg-muted)">the brand_* settings</text>
  <rect x="20" y="80" width="230" height="40" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="34" y="97" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">THEME_TOKENS</text>
  <text x="34" y="112" font-size="11" fill="var(--fg-muted)">the skin's, else the product's</text>
  <rect x="20" y="126" width="230" height="40" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="34" y="143" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">DEFAULT_TOKENS</text>
  <text x="34" y="158" font-size="11" fill="var(--fg-muted)">neutral, in tokens.py</text>

  <text x="20" y="196" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">STYLESHEETS, BY ORDER</text>
  <rect x="20" y="206" width="230" height="26" rx="13" fill="var(--brand-soft)"/>
  <text x="34" y="223" font-size="11.5" fill="var(--fg)">theme public.css, order 0</text>
  <rect x="20" y="238" width="230" height="26" rx="13" fill="var(--brand-soft)"/>
  <text x="34" y="255" font-size="11.5" fill="var(--fg)">feature styles, around 100</text>
  <rect x="20" y="270" width="230" height="26" rx="13" fill="var(--accent-soft)"/>
  <text x="34" y="287" font-size="11.5" fill="var(--fg)">skin.css, order 200</text>

  <path d="M 252 100 H 280 M 252 251 H 280 M 280 251 V 85 H 312" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" marker-end="url(#th-arrow)"/>

  <text x="20" y="330" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">IDENTITY</text>
  <rect x="20" y="340" width="230" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="34" y="361" font-size="12" font-weight="600" fill="var(--fg-strong)">Appearance, then SITE_*</text>
  <text x="34" y="379" font-size="11" fill="var(--fg-muted)">name, tagline, logo, nav</text>
  <path d="M 252 366 H 294 V 161 H 312" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" marker-end="url(#th-arrow)"/>

  <rect x="300" y="34" width="440" height="358" rx="12" fill="none" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="316" y="56" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">public_base.html</text>
  <text x="724" y="56" text-anchor="end" font-size="11" fill="var(--fg-muted)">the public shell</text>

  <rect x="316" y="66" width="408" height="38" rx="6" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.3"/>
  <text x="328" y="89" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;head&gt;</text>
  <text x="380" y="89" font-size="11" fill="var(--fg-muted)">--brand-* vars, stylesheets</text>
  <rect x="627" y="75" width="85" height="20" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="669" y="89" text-anchor="middle" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">layout.head</text>

  <rect x="316" y="110" width="408" height="26" rx="6" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.3"/>
  <text x="328" y="127" font-size="11" fill="var(--fg-muted)">body opens</text>
  <rect x="589" y="113" width="123" height="20" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="650" y="127" text-anchor="middle" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">layout.body_start</text>

  <rect x="316" y="142" width="408" height="38" rx="6" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.3"/>
  <text x="328" y="165" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">site-header</text>
  <text x="420" y="165" font-size="11" fill="var(--fg-muted)">brand, nav</text>
  <rect x="521" y="151" width="79" height="20" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="560" y="165" text-anchor="middle" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">layout.nav</text>
  <rect x="608" y="151" width="104" height="20" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="660" y="165" text-anchor="middle" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">layout.nav.end</text>

  <rect x="316" y="186" width="408" height="46" rx="6" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.3"/>
  <text x="328" y="213" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">hero</text>
  <text x="370" y="213" font-size="11" fill="var(--fg-muted)">block hero</text>
  <rect x="546" y="199" width="85" height="20" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="588" y="213" text-anchor="middle" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">layout.hero</text>
  <rect x="639" y="199" width="73" height="20" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.8"/>
  <text x="675" y="213" text-anchor="middle" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">home.hero</text>

  <rect x="316" y="238" width="408" height="62" rx="6" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.3"/>
  <text x="328" y="262" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">content</text>
  <text x="390" y="262" font-size="11" fill="var(--fg-muted)">block content</text>
  <rect x="620" y="250" width="92" height="20" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.8"/>
  <text x="666" y="264" text-anchor="middle" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">home.section</text>
  <text x="712" y="289" text-anchor="end" font-size="11" fill="var(--fg-muted)">events 20, partners 30, media 40</text>

  <rect x="316" y="306" width="408" height="38" rx="6" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.3"/>
  <text x="328" y="329" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">site-footer</text>
  <text x="420" y="329" font-size="11" fill="var(--fg-muted)">social links</text>
  <rect x="614" y="315" width="98" height="20" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="663" y="329" text-anchor="middle" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">layout.footer</text>

  <rect x="316" y="350" width="408" height="30" rx="6" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.3"/>
  <text x="328" y="369" font-size="11" fill="var(--fg-muted)">end of body, scripts</text>
  <rect x="608" y="355" width="104" height="20" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="660" y="369" text-anchor="middle" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">layout.scripts</text>
</svg>
<figcaption>Tokens and stylesheets give the shell its look, the site config gives it its identity, and features fill its slots. The <code>home.*</code> slots open only on the home page.</figcaption>
</figure>

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Who does what

| Part | Gives |
|------|-------|
| `splent_feature_theme` | The public shell (`public_base.html`), the brand-agnostic `public.css`, the token engine (`tokens.py`), `render_block`, the `site` context and the language switcher |
| The product | Its identity through `SITE_*` config, and `THEME_TOKENS` when no skin is installed |
| A skin feature | Palette and fonts through `THEME_TOKENS`, and its own stylesheet at order 200 |
| `splent_feature_public` | A home page any product reuses unchanged |
| Content features | Their nav entry, and the sections of the home through `home.hero` and `home.section` |
| The admin panel | Appearance (name, tagline, logo, `brand_*` colours) and Menus, which win over config at render time. From theme 0.14.0 they are the entries `theme_appearance` and `theme_menus` of the Administration section of the [menu registry](/framework/menus-and-shells#menu-entries) |

---

## 1. Two shells

A product renders through two shells.

- **The public shell**, `public_base.html` from the theme. The brand-agnostic website (landing, events, sponsors), built from design tokens and product config, with no product-specific markup of its own.
- **The admin shell**, the authenticated app interface where the application itself lives.

Public pages extend the theme's base template.

{% raw %}
```jinja
{% extends "public_base.html" %}
```
{% endraw %}

The public shell is the page skeleton. It has a `<head>` with the brand tokens and the stylesheets, a `site-header` with brand, nav and language switcher, hero and content regions, and a `site-footer`. Named hook slots and Jinja blocks let other features fill it, and it never hardcodes a product name, palette or font.

---

## 2. Design tokens

The look of the public shell comes from a small set of tokens. These are the neutral defaults in `tokens.py`.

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

Each key becomes a CSS custom property, `--brand-<key>` with `_` as `-` (`primary_contrast` is `--brand-primary-contrast`). `font_url` is the exception, a font stylesheet URL and not a variable.

`get_tokens(app)` merges three sources, highest first.

| Source | Which keys | Wins when |
|--------|------------|-----------|
| The admin Appearance settings `brand_primary`, `brand_accent`, `brand_bg`, `brand_surface`, `brand_text`, `brand_heading` | Those six colours | The value is not empty |
| `app.config["THEME_TOKENS"]` | Any token | The value is not `None` |
| `DEFAULT_TOKENS` | All | Always, as the base |

A product without a skin gives its tokens in `[tool.splent.config]`, from theme 0.14.0, as a JSON object of token name to CSS value. It names only the tokens it changes, and the defaults fill the rest. An empty `font_url` loads no web font, so the fonts `font_body`, `font_heading` and `font_display` name come from the reader's system.

```toml
[tool.splent.config]
THEME_TOKENS = '{"primary": "#287FB9", "font_url": "", "font_body": "system-ui, sans-serif", "font_heading": "system-ui, sans-serif"}'
```

The theme checks it when the app starts. A `THEME_TOKENS` that is not valid JSON, is not an object, names a token `DEFAULT_TOKENS` does not have, or gives a token a value that is not a string stops the boot with a message that says which, instead of leaving the default palette with nothing in the log. A product's own `config.py` that sets `THEME_TOKENS` wins over the environment.

A skin replaces `THEME_TOKENS` whole in its `init_feature`, which runs after the product's config, so with a skin installed the product's own `THEME_TOKENS` are discarded. Such a product adjusts its colours through the Appearance settings.

`tokens_to_css` renders the merged tokens as a `:root { --brand-*: ... }` block. The shell loads the brand font when there is one, emits that block inline in `<head>`, then every stylesheet the asset registry holds for the public shell, by `order`. The theme registers `public.css` at order 0, feature stylesheets sit around 100 and skins at 200, so the cascade is deterministic.

```python
def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    register_asset(
        "css", "theme.assets", order=0, subfolder="css", filename="public.css"
    )
```

`public.css` reads every colour, font and radius from a `--brand-*` variable, never a literal, so reskinning a product means changing tokens.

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

The theme's `inject_context_vars` gives every template these.

| Variable | What it is |
|----------|------------|
| `theme_tokens` | The merged tokens |
| `theme_tokens_css` | The `:root` block |
| `render_block(name, **context)` | Renders a [block](#3-blocks) |
| `auto_breadcrumb(page_title, mode)` | The trail derived from the URL, the page title and the composed nav, or `None` when the `site_breadcrumbs` mode hides it there. The shell calls it only when the page passed no `breadcrumb`, which always wins |
| `site_title(page_title)` | The document title, the page's name then the site name |
| `page_shows_flash` | Lets the shell skip a [flashed message](#flashed-messages) the page already shows |
| `site` | The product's identity and nav, see [section 6](#6-site-config) |

---

## 3. Blocks

Reusable UI blocks live in `templates/blocks/<name>.html`, and templates compose them with `render_block`.

{% raw %}
```jinja
{{ render_block('hero', title=site.name, subtitle=site.tagline) }}
```
{% endraw %}

The output is `Markup`, so it is inserted without escaping. Blocks pair with the component classes in `public.css` (`.block-hero`, `.card-grid`, `.feature-grid`, `.cta-banner`, `.countdown`, `.logo-wall`, `.gallery-grid` and more), so the look stays consistent across products and skins.

---

## 4. Hook slots in the public shell

Any feature can add markup to the shell through its slots without editing it. The shell renders every callback registered for each slot.

{% raw %}
```jinja
{% for hook in get_template_hooks("layout.head") %}{{ hook() | safe }}{% endfor %}
```
{% endraw %}

| Slot                | Location                                                        |
| ------------------- | --------------------------------------------------------------- |
| `layout.head`       | end of `<head>` (styles, meta), after the registered stylesheets |
| `layout.body_start` | right after `<body>` opens                                      |
| `layout.nav`        | inside the main `<nav>`, after the feature entries              |
| `layout.nav.end`    | far right of the `<nav>`, after the language switcher (the account control lives here) |
| `layout.hero`       | before the `hero` block                                         |
| `layout.footer`     | inside the footer social list                                   |
| `layout.scripts`    | end of `<body>`, after the registered scripts                   |

Pages override regions through the Jinja blocks {% raw %}`{% block %}`{% endraw %} `head`, `hero`, `content` and `scripts`.

The home page of `splent_feature_public` opens two more slots, so content features compose the landing.

| Slot           | Behaviour | Who fills it |
| -------------- | --------- | ------------ |
| `home.hero`    | Exclusive with fallback. When any feature renders here, it is the hero, and the shell's `SITE_*` hero is not drawn | A feature that owns the headline moment, such as `editions` with the current edition (dates, venue, countdown, registration) |
| `home.section` | Additive, by the `order` given at registration | `events` (upcoming events, 20), `partners` (logo strip, 30), `media` (latest photos, 40) |

The fallback uses `render_template_hooks(name)`, which returns the slot's joined output, empty when nobody contributed or every hook declined for this page.

{% raw %}
```jinja
{% set contributed_hero = render_template_hooks("home.hero") %}
{% if contributed_hero %}{{ contributed_hero }}{% else %}…shell hero from SITE_*…{% endif %}
```
{% endraw %}

A hook meant for one page checks `request.endpoint` (`"public.index"` for the home) and returns `""` elsewhere.

### Flashed messages

The public shell shows what a feature says with Flask's `flash()`, for a sign-up that ends on the home page or a form that redirects after saving. The messages sit in a `container site-flashes` block between the header (with its breadcrumb) and the hero, one `<div class="alert alert-<kind>">` each.

| Category passed to `flash()` | Shown as | Announced |
| ---------------------------- | -------- | --------- |
| `success`, `info`, `warning` | that kind | politely (`role="status"`) |
| `danger`, `error`            | `danger`  | at once (`role="alert"`) |
| anything else                | `info`    | politely (`role="status"`) |

The left border takes its colour from the tokens `--brand-success`, `--brand-primary` (info), `--brand-warning` and `--brand-danger`, with neutral fallbacks, so a skin restyles them by setting those tokens.

A page that shows its messages in a box of its own, such as a contact form or a login page on the public layout, does not get them twice. The shell renders the page content first and leaves out any message that is the whole text of an element in the page. The same words inside a sentence do not count. Pages need no change for this, and they still fill the `content` block.

---

## 5. Skins

A skin is a light feature with no domain logic, models or routes. It sets `THEME_TOKENS` and registers its own stylesheet at order 200, so it cascades last. `splent_feature_skin_arcade` is the reference.

```python
from splent_framework.blueprints.base_blueprint import create_blueprint

skin_arcade_bp = create_blueprint(__name__)

# Design tokens (the real innosoftdays.com palette/fonts, cleaned up).
ARCADE_TOKENS = {
    "primary": "#1E63BD",
    "accent": "#EAA903",
    "bg": "#FAFCE6",
    # ... the other tokens
    "font_heading": "'Pixelify Sans', system-ui, cursive",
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
```

`skin_arcade.css` lives under the feature's `assets/css/` and is served by its blueprint's asset route. It comes after `public.css` and every feature stylesheet, so it can override the base look while inheriting every `--brand-*` variable. Installing or removing a skin changes the whole public aesthetic with no edit to the theme or the product's templates.

---

## 6. Site config

The theme builds one `site` object for templates. The name, tagline and logo come from the admin Appearance settings first (`site_name`, `site_tagline`, `site_logo`), then from `app.config["SITE_*"]`. The Appearance editor stores each `runtime` parameter under its key in small letters, so `param('theme', 'SITE_NAME')` returns what it stored too (framework 1.23). The theme's own `config.py` fills `SITE_NAME`, `SITE_TAGLINE`, `SITE_LOGO`, `SITE_BRAND_MODE`, `SITE_LOGO_SIZE`, `SITE_BREADCRUMBS` and `THEME_TOKENS` from the environment, so a product sets them in `[tool.splent.config]`, and a value its own `config.py` sets wins. `SITE_LOGO` and `THEME_TOKENS` are read there from theme 0.14.0, and before it only a `config.py` could set them. The rest is read from `app.config`.

```toml
[tool.splent.config]
SITE_NAME = "uvlhub"
SITE_LOGO = "media/logos/default.svg"
SITE_BRAND_MODE = "logo"
```

| Config key | `site.*` | Used for |
|------------|----------|----------|
| `SITE_NAME` | `site.name` | Brand name, title, footer. Falls back to `SPLENT_APP`, then `Site` |
| `SITE_TAGLINE` | `site.tagline` | Meta description, hero subtitle |
| `SITE_LOGO` | `site.logo` | Brand logo `<img>`, a path inside the product's static folder such as `media/logos/logo.svg`. Empty draws no logo |
| `SITE_SOCIAL` | `site.social` | Footer social links |
| `SITE_HERO_EYEBROW`, `SITE_HERO_ACTIONS` | `site.hero_eyebrow`, `site.hero_actions` | The line above the hero title, and its buttons |
| `SITE_HIGHLIGHTS_TITLE`, `SITE_HIGHLIGHTS` | `site.highlights_title`, `site.highlights` | Highlight grid on the home |
| `SITE_CTA` | `site.cta` | Closing call-to-action banner |
| `SITE_EVENT` | `site.event` | Countdown and event line in the shell hero, when no feature fills `home.hero` |
| `SITE_SPONSORS`, `SITE_SPONSORS_TITLE` | `site.sponsors`, `site.sponsors_title` | Sponsor logo wall, a fallback for a product without `partners` |
| `SITE_GALLERY`, `SITE_GALLERY_TITLE` | `site.gallery`, `site.gallery_title` | Image gallery, a fallback for a product without `media` (see `MEDIA_HOME_COUNT`) |
| `SITE_NAV` | `site.nav` | Header nav, only when no feature registered an entry and no Menus override exists |

`site.footer_nav` has no config key. It is the row of custom links the admin Menus editor stores under `site_footer_nav`, drawn before the social list when not empty. `site.locale` and `site.locales` drive the language switcher, which appears only when more than one locale is supported (see [i18n](/framework/i18n#the-language-switcher)).

### The main nav

Each content feature declares its entry in `init_feature` with `register_nav_item(key, label, href, order)` from `splent_framework.nav.nav_registry`, so the menu follows the product's derivation. The admin Menus editor stores an override under `site_nav` that reorders, hides or relabels entries and adds custom links. `compose_nav` reconciles both at render time.

- The override drives order, visibility and labels.
- Entries of features that are not installed are dropped, and registered entries the override does not list are appended.
- Without an override, the registered entries render by `order`.
- Labels go through gettext, so they follow the active locale.

The shell marks at most one entry as current, with `is-active` and `aria-current="page"`. An entry matches when the request path is its address or lies below it, the longest matching address wins, and among equal addresses the first one. The home entry (`/`) matches only the home page.

---

## 7. The home page

The home template of `splent_feature_public` (`templates/public/index.html`) knows no content feature. Its sections, in order, are these.

| Section | Comes from | Shown when |
|---------|------------|------------|
| Hero | `home.hero`, else the shell hero from `site.*` (name, tagline, eyebrow or `SITE_EVENT`, countdown, actions) | Always |
| Highlights | `site.highlights` | Set |
| Feature sections | `home.section` | A feature contributes |
| Sponsors | `site.sponsors` | Set |
| Gallery | `site.gallery` | Set |
| Call to action | `site.cta` | It has a `title` |

What changes from one edition to the next belongs in a feature with an admin screen, never in `config.py`. Brand copy that reads the same for every edition (name, tagline, highlights, hero actions, closing CTA) belongs in `SITE_*`. The same template serves a conference site with a countdown, a programme and a sponsor strip, and a lab landing with highlights, projects and a CTA, by choosing features, `SITE_*` and a skin.

The shell's scripts serve any feature.

- `countdown.js` drives `.countdown[data-target]`, so anything that announces a date (the edition hero, a call for papers) gets a live timer without shipping one.
- `lightbox.js` opens, over the darkened page, every image inside `.prose`, anything marked `data-lightbox`, and every image of a gallery (`.gallery-grid` or `data-lightbox-gallery`), with previous and next, keyboard and swipe navigation, and a slideshow inside a gallery. A photo grid only wraps each thumbnail in a link to the full-size file, without `target="_blank"`. Control labels come from `data-lightbox-*` attributes on `<body>`. A page drives it through `window.splentLightbox` (`open(img, {play})`, `next()`, `prev()`, `refresh()`, `close()`). A gallery that grows during the slideshow listens for `splent:lightbox:end` on the grid, appends the next page and calls `refresh()` then `next()`, as the media feature does. `data-slideshow-ms` sets a grid's pace.
