---
layout: default
title: Menus and shells
parent: SPLENT Framework
permalink: /framework/menus-and-shells
nav_order: 11
---

# Menus and shells
{: .no_toc }

A product renders through two shells, the signed-in application and the public website. The framework gives them what they need without writing any markup. Features declare menu entries in a registry and the shell asks on each request which ones the account sees, `shell()` names the layout a page extends, each asset says which shell loads it, and every request has a nonce for its Content-Security-Policy.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 330" role="img" aria-labelledby="ms-fig-title">
  <title id="ms-fig-title">How menu entries go from the features to the shell on each request</title>
  <defs>
    <marker id="ms-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">AT STARTUP</text>
  <text x="280" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">EACH REQUEST</text>
  <text x="560" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">TO THE SHELL</text>

  <rect x="20" y="34" width="230" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">Features, in init_feature</text>
  <g font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">
    <text x="36" y="80">register_menu_item(...)</text>
    <text x="36" y="98">register_user_menu_item(...)</text>
    <text x="36" y="116">register_menu_section(...)</text>
  </g>

  <rect x="20" y="142" width="230" height="74" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="166" font-size="13" font-weight="600" fill="var(--fg-strong)">The product's pyproject</text>
  <text x="36" y="186" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">[tool.splent.layout.menu]</text>
  <text x="36" y="204" font-size="11" fill="var(--fg-muted)">hide and order, by key</text>

  <line x1="252" y1="82" x2="276" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ms-arrow)"/>
  <line x1="252" y1="179" x2="276" y2="179" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ms-arrow)"/>

  <rect x="280" y="34" width="250" height="182" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <rect x="294" y="46" width="222" height="26" rx="13" fill="var(--bg-panel)"/>
  <text x="405" y="63" text-anchor="middle" font-size="11.5" fill="var(--fg)">not hidden by the product</text>
  <rect x="294" y="80" width="222" height="26" rx="13" fill="var(--bg-panel)"/>
  <text x="405" y="97" text-anchor="middle" font-size="11.5" fill="var(--fg)">the section admits the account</text>
  <rect x="294" y="114" width="222" height="26" rx="13" fill="var(--bg-panel)"/>
  <text x="405" y="131" text-anchor="middle" font-size="11.5" fill="var(--fg)">a URL from the endpoint</text>
  <rect x="294" y="148" width="222" height="26" rx="13" fill="var(--bg-panel)"/>
  <text x="405" y="165" text-anchor="middle" font-size="11.5" fill="var(--fg)">roles, and the endpoint's policy</text>
  <rect x="294" y="182" width="222" height="26" rx="13" fill="var(--brand-soft)" stroke="var(--brand)" stroke-width="1.5"/>
  <text x="405" y="199" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--fg-strong)">the current entry, then badges</text>

  <line x1="532" y1="125" x2="556" y2="125" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ms-arrow)"/>

  <rect x="560" y="34" width="180" height="182" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="576" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">Plain data</text>
  <g font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">
    <text x="576" y="84">label, url, icon</text>
    <text x="576" y="102">active, aria_current</text>
    <text x="576" y="120">badge, section, external</text>
  </g>
  <text x="576" y="152" font-size="11" fill="var(--fg-muted)">from menu_sections()</text>
  <text x="576" y="170" font-size="11" fill="var(--fg-muted)">and user_menu(), which</text>
  <text x="576" y="188" font-size="11" fill="var(--fg-muted)">the theme turns into</text>
  <text x="576" y="206" font-size="11" fill="var(--fg-muted)">markup</text>

  <rect x="20" y="236" width="720" height="78" rx="10" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="3 6"/>
  <text x="36" y="262" font-size="12" fill="var(--fg)">shell('app') names the layout a page extends, and a product may point it at another file.</text>
  <text x="36" y="284" font-size="12" fill="var(--fg)">get_assets(kind, shell='app') gives each shell its own assets.</text>
  <text x="36" y="302" font-size="12" fill="var(--fg)">csp_nonce() gives each request its own nonce, for the tags a template owns.</text>
</svg>
<figcaption>Features declare entries once. On every request the registry keeps what the account may open, marks the current entry and hands plain data to the shell, which owns all of the markup.</figcaption>
</figure>

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Example

A feature declares its entries in `init_feature`.

```python
from flask_babel import lazy_gettext as _l

from splent_framework.nav.menu_registry import (
    register_menu_item,
    register_user_menu_item,
)
from splent_framework.services.service_locator import service_proxy

notes_service = service_proxy("NotesService")


def _waiting_review():
    return notes_service.count_waiting_review()


def init_feature(app):
    register_menu_item(
        "notes",
        _l("Notes"),
        endpoint="notes.index",
        icon="file-text",
        section="site",
    )
    # notes.admin_review is gated with role_required("admin", "editor"),
    # and the entry takes those roles from the screen.
    register_menu_item(
        "notes_review",
        _l("Review"),
        endpoint="notes.admin_review",
        icon="check-circle",
        section="admin",
        badge=_waiting_review,
    )
    register_user_menu_item(
        "user_notes", _l("My notes"), endpoint="notes.mine", icon="user"
    )
```

The application shell draws what the account sees. This excerpt of `base_template.html`, the layout `shell('app')` names, fills its sidebar. The shell is a whole page and extends nothing, and the pages of the application extend it.

{% raw %}
```html
<nav id="sidebar" class="sidebar">
  <ul class="sidebar-nav">
    {% for section in menu_sections() %}
      {% if section.label %}
        <li class="sidebar-header">{{ section.label }}</li>
      {% endif %}
      {% for item in section.entries %}
        <li class="sidebar-item{{ ' active' if item.active else '' }}">
          <a class="sidebar-link" href="{{ item.url }}"
             {% if item.aria_current %}aria-current="{{ item.aria_current }}"{% endif %}
             {% if item.external %}target="_blank" rel="noopener"{% endif %}>
            {% if item.icon %}<i data-feather="{{ item.icon }}"></i>{% endif %}
            <span>{{ item.label }}</span>
            {% if item.badge %}<span class="badge">{{ item.badge }}</span>{% endif %}
          </a>
        </li>
      {% endfor %}
    {% endfor %}
  </ul>
</nav>

<main class="content">
  {% block content %}{% endblock %}
</main>
```
{% endraw %}

A page fills `content` and gets the sidebar with it.

{% raw %}
```html
{% extends shell('app') %}

{% block content %}
  <h1>Notes</h1>
{% endblock %}
```
{% endraw %}

The product hides and reorders entries by key, without touching any feature.

```toml
[tool.splent.layout.menu]
hide = ["notes"]
order = { notes_review = 10, user_notes = 5 }
```

The framework only resolves the menu. Drawing it is the shell's job, and a `base_template.html` that never calls `menu_sections()` shows none of these entries. Many shells still draw the menu slots instead, so a feature moves its entries to the registry in two minors, see [From menu slots to the registry](#from-menu-slots-to-the-registry).

---

## Menu entries

### Who sees an entry

Each entry belongs to a section, and the section says who it is for. The roles narrow that, and an [access policy](/framework/access-control#access-policies) covering the entry's endpoint decides before the roles, exactly as it does for the screen.

| The entry has | Shown to |
|---------------|----------|
| No roles, and its screen is gated by `role_required` | The accounts `has_role(*the screen's roles, endpoint=endpoint)` lets in, the answer the screen gives |
| No roles, and its screen is not | Everyone the section is for, unless a policy covering the endpoint refuses the account |
| `roles` | The accounts `has_role(*roles, endpoint=endpoint)` lets in. These roles replace the screen's |
| An `href` and no endpoint | Everyone the section is for, or the accounts with one of its `roles`. No policy is asked, because no endpoint is there for one to cover |

The menu never offers a door that answers 403, and a feature does not repeat the roles of its screens. `role_required` leaves the roles it asks for on the view, and `required_roles(view)` in `splent_framework.decorators.decorators` reads them. Name `roles` only for an entry that must be narrower than its screen. Policies are only asked about a signed-in, active account, and never about an endpoint the product does not have, because the entry's URL is built first.

### The current entry

At most one entry of the sidebar is current, and one of the user menu. An entry matches when the request's endpoint starts with its endpoint, and the longest match of the whole menu wins, so `admin.users` beats an Admin entry that matches every `admin.` screen. Among equal matches the first one drawn wins. `match` sets the prefix, or several, when the endpoint is not the right one.

A whole blueprint is its name and a dot. `match="admin."` covers every screen of the admin blueprint, while `match="admin"` would also cover `admin_tools.index`, so a `match` without a dot logs a warning once.

```python
register_menu_item(
    "admin",
    _l("Admin"),
    endpoint="admin.dashboard",
    section="admin",
    match="admin.",
)
```

A feature that adds screens under an entry it does not own, such as the pages a reports feature adds about the notes under the Notes entry of notes, makes that entry current on them with `register_menu_match` (splent_framework 1.27 and later), from its `init_feature`. It names the entry's key and the prefix, or prefixes, of its screens. The entry keeps its own `match`, and the longest prefix of the whole menu still decides, so an entry of the feature's own for one of those screens wins there.

```python
from splent_framework.nav.menu_registry import register_menu_match


def init_feature(app):
    register_menu_match("notes", "reports.")
```

It applies to the entry of that key in the sidebar and in the user menu, whichever feature loads first, and it stays when the entry is registered again, as a refiner does. A key no entry has changes nothing. Registering the entry again to widen its `match` would take it over instead.

The current entry has `active` set to True and `aria_current` set to `"page"`.

### Badges and labels

A badge is a value next to the label, usually a count. A zero-argument callable is asked on render, only for an entry the account sees, and once per request however many times the shell reads the menu. `None`, `0` and `""` show nothing, and a callable that raises shows nothing and logs a warning.

A label is translated when the menu is resolved, so it follows the language switcher. Write it with `lazy_gettext` (or `_l`), which `feature:translate --extract` collects into the feature's catalog. A plain string is passed through gettext too, and a zero-argument callable is called.

### Sections

| Key | Heading | Order | For |
|-----|---------|-------|-----|
| `site` | No heading | 50 | Everyone, signed in or not |
| `main` | Menu | 100 | Signed-in accounts |
| `admin` | Administration | 200 | Signed-in accounts |
| `developer` | Developer | 300 | Signed-in accounts |
| `account` | Account | 400 | Signed-in accounts |
| `anonymous` | Get started | 500 | Visitors who are not signed in |

`site` holds the entries of the site itself, such as Home, Notes or Shop, which visitors and accounts both see. It comes first and has no heading, so the sidebar opens with those entries. The default sections use the orders 50 to 500, and a feature's section fits between them.

A feature adds a section with `register_menu_section(key, label, order)`. `audience="everyone"` makes one for everybody, signed in or not. A `label` of `""`, `None` or a lazy string of `""` gives a section without a heading, whose `label` is `""` when the shell reads it.

```python
from splent_framework.nav.menu_registry import register_menu_section

register_menu_section("research", _l("Research"), 150)
```

The headings ship in the framework's catalog, in Spanish too. `site` has no heading, so there is nothing of it to translate.

### The product's hide and order

`[tool.splent.layout.menu]` in the product's `pyproject.toml` takes two options, both by entry key and both for the sidebar and the user menu.

| Option | Value | Effect |
|--------|-------|--------|
| `hide` | A list of keys | Those entries are never shown, and their badges are never asked |
| `order` | A table of key to whole number | That number replaces the order the feature gave |

Since both options apply to both menus, a sidebar entry and a user menu entry with the same key are hidden or moved together. So a key is lowercase words joined by underscores, and a user menu entry's key starts with `user_`, as in `user_login` and `user_notes` next to the sidebar's `login` and `notes`. A key is published API. Renaming it leaves every product that hides or orders the entry naming a key no entry has.

The framework reads the table when the app starts and keeps it in `app.config["SPLENT_LAYOUT_MENU"]`. `unknown_menu_keys(app)` lists the keys it names that no entry has, once every feature has loaded. [`product:validate`](/cli/product/validate#phase-5-menus) asks it in its fifth phase, which builds the product's app to warn about a typo or a feature that left the product.

### From menu slots to the registry
{: #from-menu-slots-to-the-registry }

Before the registry, each feature drew its entries as markup in the shell's menu slots, `layout.sidebar.top`, `layout.anonymous_sidebar`, `layout.authenticated_sidebar`, `layout.sidebar.authenticated.items`, `layout.navbar.anonymous` and `layout.navbar.authenticated`, and many products' shells still draw them. A feature of the catalog moves over in two minors.

1. A minor registers the entries and keeps its menu hooks as they were. A product whose shell draws the slots shows what it showed, and one whose shell draws the registry gets the entries.
2. The next minor drops the hooks.

A shell draws the registry or the menu slots, never both, or it shows twice every entry of a feature in its first minor. A product moves its shell to the registry in the same change that pins the minors that register, once every feature it pins has one. A feature only one product uses may drop its hooks in the minor that registers, when that product pins it in the change that moves its shell.

The other slots of the shell are not menus and stay, see [What the application shell provides](#what-the-application-shell-provides).

---

## Layouts by shell

`shell(name)` returns the template a page extends, so a page names its shell instead of a file.

{% raw %}
```html
{% extends shell('app') %}
```
{% endraw %}

| Name | Resolves to | Unless |
|------|-------------|--------|
| `app` | `base_template.html` | `SPLENT_SHELL_APP` names another template |
| `public` | `public_base.html` | `SPLENT_SHELL_PUBLIC` names another template |
| `login` | The application shell | `AUTH_LOGIN_LAYOUT` names a template |

The settings are read from the app config first and the environment second, so a product sets them in `[tool.splent.config]`.

`SPLENT_SHELL_APP` and `SPLENT_SHELL_PUBLIC` only move the pages that extend `shell(...)`. A page that names a file, `{% raw %}{% extends "base_template.html" %}{% endraw %}`, stays in that file.

| Page | Extends | Follows |
|------|---------|---------|
| A page written with `shell('app')` or `shell('public')` | The shell's template | `SPLENT_SHELL_APP` or `SPLENT_SHELL_PUBLIC` |
| The framework's 403 page | `shell('app')` | `SPLENT_SHELL_APP` |
| A sign-in page written with `shell('login')` | `shell('login')` | `AUTH_LOGIN_LAYOUT`, else `SPLENT_SHELL_APP` |
| A sign-in page that names `config.AUTH_LOGIN_LAYOUT or "base_template.html"` | That template | `AUTH_LOGIN_LAYOUT` only |

A sign-in page of the second kind agrees with `shell('login')` while `SPLENT_SHELL_APP` is empty. With it set and `AUTH_LOGIN_LAYOUT` empty, `shell('login')` names the new layout and such a page stays in `base_template.html`, so a product that moves its application shell and pins one sets `AUTH_LOGIN_LAYOUT` too.

---

## What the application shell provides
{: #what-the-application-shell-provides }

A feature's page extends `shell('app')` without knowing which template is behind it, so every template a product puts there provides the same blocks and slots, and the pages of the catalog's features rely on them.

| Block | Holds |
|-------|-------|
| `title` | The page's name, from which the shell writes `<title>` with the site's name. Its default is the variable `title`, so a page that sets `{% raw %}{% set title = ... %}{% endraw %}` instead of filling the block is named too |
| `head_extra` and `head` | Tags the page adds to `<head>`, such as a stylesheet of its own. Pages of the catalog use both names |
| `breadcrumb` | The page's trail, above its content |
| `content` | The page |
| `scripts` | Scripts the page adds at the end of `<body>`, after the shell's own and after `layout.scripts` |

The shell draws the sidebar from `menu_sections()` and the account menu from `user_menu_sections()`, and opens these slots for the features' widgets. None of them is a menu.

| Slot | Where | For example |
|------|-------|-------------|
| `layout.head.css` | `<head>`, after the shell's stylesheets | A feature's stylesheet |
| `layout.header.menu` | The header bar, before its buttons | A search box |
| `layout.navbar.items` | The header's buttons, before the account menu | A button that exports every note |
| `layout.navbar.user` | The top of the account menu, for a signed-in account, inside `.dropdown-menu` and before the entries of `user_menu_sections()` | Who is signed in, the initials, the name and the address, from the feature that keeps them |
| `layout.footer` | The footer | Links and credits |
| `layout.scripts` | The end of `<body>`, before the `scripts` block | A feature's script bundle |

The button that opens the account menu is the shell's, and so is the divider under `layout.navbar.user`, drawn only when the slot renders something. A feature that fills the slot draws neither.

{% raw %}
```html
<div class="dropdown-menu dropdown-menu-end">
  {% set who = render_template_hooks("layout.navbar.user") %}
  {% if who %}{{ who }}<div class="dropdown-divider"></div>{% endif %}
  {% for section in user_menu_sections() %}
    {% if not loop.first %}<div class="dropdown-divider"></div>{% endif %}
    {% if section.label %}<h6 class="dropdown-header">{{ section.label }}</h6>{% endif %}
    {% for item in section.entries %}
      <a class="dropdown-item" href="{{ item.url }}"
         {% if item.external %}target="_blank" rel="noopener"{% endif %}>{{ item.label }}</a>
    {% endfor %}
  {% endfor %}
</div>
```
{% endraw %}

The `base_template.html` that [`product:create`](/cli/product/create) writes provides all of this since CLI 1.45: it draws the registry, and the menu slots only while the registry has nothing for the account, its `title` block reads the variable `title`, and it has `head_extra` and every widget slot above. A product created by an older CLI keeps the template it was written with, which drew the menu slots alone; take the new one by hand from a newly created product. The slots of that template are listed in the [template system](/framework/template-system#product-layout-hooks).

---

## Assets per shell

`register_asset` takes the shell that loads the file.

```python
from splent_framework.assets.asset_registry import register_asset

register_asset(
    "css", "skin_ocean.assets", order=200, shell="app",
    subfolder="css", filename="admin_ocean.css",
)
```

| `shell` | Loaded by |
|---------|-----------|
| `"public"`, the default | The public shell |
| `"app"` | The application shell |
| `"both"` | Both shells |

A shell asks for its own with `get_assets("css", shell="app")`, which returns the assets registered for that shell and those registered for `"both"`. `get_assets("css")` is the public shell's answer, which includes every asset registered without a shell. Registering an asset again for the other shell makes it serve both. `shell` is keyword only in both functions and never reaches `url_for`.

---

## The CSP nonce

`csp_nonce()` returns the nonce of the request being served, 128 random bits in base64url. Every call of one request returns the same value and the next request gets a new one. A template puts it on the tags it owns.

{% raw %}
```html
<script nonce="{{ csp_nonce() }}" src="{{ href }}"></script>
```
{% endraw %}

The policy composed per page, report-only for now, carries the nonce in `script-src` and `style-src` (see [Content-Security-Policy per page](/framework/configuration#content-security-policy-per-page)). A policy written in `SPLENT_CONTENT_SECURITY_POLICY` is sent exactly as written instead (see [security headers](/framework/configuration#security-headers)), so there the attribute changes nothing, and a tag that carries it is ready for a policy that asks for it.

Once a directive carries a nonce, browsers ignore `'unsafe-inline'` in it, and every inline script or style without the nonce stops running. So the nonce will only ever be added to a policy that asks for it, never to one that relies on `'unsafe-inline'`.

---

## Options

### register_menu_item and register_user_menu_item

`register_user_menu_item` takes the same arguments and puts the entry in the user menu, with `account` as its default section.

| Argument | Default | Meaning |
|----------|---------|---------|
| `key` | required | Stable identifier. The product hides and orders by it, and registering it again replaces the entry |
| `label` | required | The text, a lazy string, a plain string or a zero-argument callable |
| `endpoint` | `None` | The endpoint it opens. Give this or `href` |
| `href` | `None` | A URL, used as written |
| `icon` | `None` | A feather icon name |
| `section` | `"main"` | The section it belongs to |
| `order` | `100` | Lower first within the section, ties by key |
| `roles` | `None` | The roles that see it, in place of the roles of its screen's `role_required`. One role may be a string |
| `badge` | `None` | A value or a zero-argument callable |
| `match` | the endpoint | Keyword only. The endpoint prefix, or a tuple of prefixes, that make it current. A whole blueprint ends with a dot, `"admin."` |
| `external` | `False` | Keyword only. True for an entry that opens in a new tab, such as the API docs or a tool outside the application. The shell draws its link with `target="_blank"` and `rel="noopener"`, and the URL does not change |

### register_menu_match

| Argument | Default | Meaning |
|----------|---------|---------|
| `key` | required | The key of an entry, of the sidebar or the user menu, registered before or after this call |
| `match` | required | An endpoint prefix, or several, that make that entry current too. A whole blueprint ends with a dot, `"reports."` |

Raises `ValueError` for an empty key or no prefix, and logs a warning once for a prefix without a dot. `clear_menus()` drops what it added.

### register_menu_section

| Argument | Default | Meaning |
|----------|---------|---------|
| `key` | required | The name entries use in `section` |
| `label` | required | The heading, translated like an entry's label. `""`, `None` or a lazy string of `""` give a section without a heading |
| `order` | `100` | Lower first |
| `audience` | `"signed_in"` | Keyword only. `"signed_in"`, `"anonymous"` or `"everyone"` |

### Reading the menus

| Function | Returns |
|----------|---------|
| `menu(section="main")` | The entries of one sidebar section the account sees |
| `menu_sections()` | `[{"key", "label", "entries"}]`, the sidebar's sections with something to show, in order. A template reads `section.entries`, because `section.items` is the dict's method. `label` is `""` for a section without a heading, such as `site` |
| `user_menu()` | Every user menu entry the account sees, sections in order |
| `user_menu_sections()` | The user menu grouped by section, for a dropdown with dividers. Its sections have the same shape, `site` with `""` too, so a dropdown draws a section's heading only when `label` is not empty |
| `unknown_menu_keys(app=None, layout=None)` | The keys of the product's table that no entry has |
| `parse_layout_menu(raw)` | The table checked and normalized, or `ValueError` |
| `clear_menus()` | Empties both menus and restores the default sections, for tests |
| `required_roles(view)` | The roles `role_required` asks for on `view`, only those both accept when two are stacked, `()` for none, or `None` when it does not gate the view. In `splent_framework.decorators.decorators` |

Each entry is a dict.

| Key | Holds |
|-----|-------|
| `key` | The entry's key |
| `label` | The translated text |
| `url` | The endpoint's URL or the `href` |
| `icon` | The icon name or `None` |
| `active` | True on the current entry |
| `aria_current` | `"page"` on the current entry, else `None` |
| `badge` | The badge value or `None` |
| `section` | The section's key |
| `external` | True for an entry the shell opens in a new tab, `target="_blank"` and `rel="noopener"` |

### Jinja globals

`menu`, `menu_sections`, `user_menu`, `user_menu_sections`, `shell` and `csp_nonce` are globals of every template, next to the ones in the [template system](/framework/template-system#summary-of-variables-available-in-every-template).

### Settings

| Setting | Where | Default | Effect |
|---------|-------|---------|--------|
| `SPLENT_SHELL_APP` | `[tool.splent.config]` or the environment | empty | The template `shell('app')` resolves to, which the framework's 403 page extends too |
| `SPLENT_SHELL_PUBLIC` | `[tool.splent.config]` or the environment | empty | The template `shell('public')` resolves to |
| `AUTH_LOGIN_LAYOUT` | `[tool.splent.config]` or the environment | empty | The template of the sign-in pages, `shell('login')` |
| `[tool.splent.layout.menu]` | The product's `pyproject.toml` | absent | `hide` and `order`, read when the app starts |

---

## Special cases

| Case | Behaviour |
|------|-----------|
| The endpoint is not in this product | The entry is left out, as when its feature is not installed, and no access policy is asked about it |
| The endpoint needs URL arguments | The entry is left out. Give an `href` instead |
| The same key registered twice | The later entry replaces the earlier one, which is how a refiner changes its base's |
| An entry registered in a module body | It is lost when the next app is built, because the menus are cleared before the features load. Register from `init_feature` |
| Two apps built in one process, as in a test session | The registries are process-wide, so the last app built wins and both serve its entries |
| An entry names a section nobody registered | It is left out, with one warning in the log |
| `roles` on an entry of the `anonymous` section | `ValueError`, because a visitor who is not signed in has no role |
| An entry of a section for visitors, `anonymous` or one registered with `audience="anonymous"`, with no roles and a screen gated by `role_required` | Never shown, because a visitor has no role, and one warning per key in the log. Point it at a screen visitors can open, or move it to a section for signed-in accounts |
| `roles=()`, or a screen gated by `role_required()` with no roles | Nobody sees it unless an access policy covering the endpoint lets the account in |
| A screen gated by two stacked `role_required` | The entry takes the roles both accept, the only ones the screen lets in |
| A screen gated by a decorator that drops the view's attributes | The entry no longer knows the screen's roles and is shown as an entry without roles. Write the decorator with `functools.wraps`, or name `roles` |
| A `match` without a dot | One warning in the log, because it also matches every blueprint whose name starts with it |
| Both `endpoint` and `href`, or neither | `ValueError` |
| An inactive account | Sees no entry with roles and no entry whose screen is gated by `role_required`, only the rest |
| Outside a request, as in an email | Nobody is signed in and nothing is current. An endpoint entry is left out unless `SERVER_NAME` is set, and outside any app context the menus are empty |
| A malformed `[tool.splent.layout.menu]` | The app does not start, and the error names the option and the file |
| A key in `hide` or `order` that no entry has | Ignored when drawing, and listed by `unknown_menu_keys` |
| The table changed | Read when the app starts, so restart it |
| `register_asset(..., shell="admin")` | `ValueError` when the feature loads |
| `get_assets(kind, shell="both")` | `ValueError`. A page renders in one shell, so it asks for `"public"` or `"app"` |
| The same asset registered for each shell | One asset that serves both |
| `shell('admin')` | `ValueError` naming the shells |
| The template a shell setting names extends that same shell | It extends itself, and the page fails with `RecursionError`. That template extends the file, for example `{% raw %}{% extends "base_template.html" %}{% endraw %}` |
| `csp_nonce()` outside any app context | `RuntimeError`, as for `flask.g` |
| Several requests inside one app context, as in tests | Each request still gets its own nonce and resolves its own menu |

## See also

- [Access control](/framework/access-control), for the roles and policies the menu follows
- [Template system](/framework/template-system), for the hook slots and the other globals
- [Theme system](/framework/theme-system), for the public shell and its main nav
