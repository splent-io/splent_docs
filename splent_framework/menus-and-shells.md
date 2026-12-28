---
layout: default
title: Menus and shells
parent: SPLENT Framework
permalink: /framework/menus-and-shells
nav_order: 11
---

# Menus and shells
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A product renders through two shells, the signed-in application and the public website. Your feature registers menu entries, and the shell draws the ones each account may open.

## Adding a menu entry
{: #menu-entries }

```python
from flask_babel import lazy_gettext as _l

from splent_framework.nav.menu_registry import register_menu_item, register_user_menu_item


def waiting_review():
    return Note.query.filter_by(reviewed=False).count()


def init_feature(app):
    register_menu_item(
        "notes_review", _l("Review"), endpoint="notes.admin_review",
        icon="check-circle", section="admin", badge=waiting_review,
    )
    register_user_menu_item("user_notes", _l("My notes"), endpoint="notes.mine", icon="user")
```

`register_menu_item` adds an entry to the sidebar, and `register_user_menu_item` to the account's dropdown. All the arguments are in the [reference](#register_menu_item-and-register_user_menu_item).

- **Where.** Register from `init_feature`, never in a module's body, because the menus are emptied before the features load.
- **Label.** Use `lazy_gettext`, so it follows the language switcher and `feature:translate --extract` finds it.
- **Target.** Give an `endpoint`, or an `href` for an address outside the app. An endpoint this product does not have, or one that needs URL arguments, leaves the entry out.
- **Key.** Products hide and order the entry by it, so do not change it later. Use lowercase words joined by underscores, and start a user menu key with `user_`.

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
</figure>

### Choosing who sees an entry
{: #who-sees-an-entry }

An entry takes the roles of the screen it opens, so most entries need no `roles`.

| The entry has | Shown to |
|---------------|----------|
| No roles, and its screen is gated by `role_required` | The accounts the screen lets in |
| No roles, and its screen is not gated | Everyone its section is for, unless an [access policy](/framework/access-control#access-policies) for the endpoint refuses the account |
| `roles` | The accounts with one of those roles, or that a policy for the endpoint lets in. They replace the screen's roles |
| An `href` and no endpoint | Everyone its section is for, or the accounts with one of its `roles` |

Name `roles` only for an entry narrower than its screen. An inactive account sees only the entries without roles and without a gated screen.

A decorator that drops the view's attributes hides its roles from the menu. Write it with `functools.wraps`, or name `roles` on the entry.

### Marking the current entry
{: #the-current-entry }

```python
register_menu_item("admin", _l("Admin"), endpoint="admin.dashboard", section="admin", match="admin.")
```

An entry is current when the request's endpoint starts with its `match`, which is its endpoint by default. The longest match of the whole menu wins, so `admin.users` beats an Admin entry matching every `admin.` screen.

For a whole blueprint, write its name and a dot. `match="admin"` would also match `admin_tools.index`, so a `match` without a dot logs a warning.

### Marking another feature's entry as current

```python
from splent_framework.nav.menu_registry import register_menu_match


def init_feature(app):
    register_menu_match("notes", "reports.")
```

Use it when your feature adds screens under an entry it does not own. It works in the sidebar and the user menu, whichever feature loads first, and also when a refiner registers the entry again.

### Showing a badge

A badge is a value next to the label, usually a count. A function with no arguments is called once per request, only for an entry the account sees. `None`, `0` and `""` show nothing, and a function that raises shows nothing and logs a warning.

### Adding a section

```python
from splent_framework.nav.menu_registry import register_menu_section

register_menu_section("research", _l("Research"), 150)
```

An entry goes in the `main` section by default. The [default sections](#default-sections) use orders 50 to 500, so yours fits between them. Pass `audience="everyone"` or `"anonymous"` for a section that visitors see.

---

## Hiding and reordering entries in your product
{: #the-products-hide-and-order }

```toml
[tool.splent.layout.menu]
hide = ["notes"]
order = { notes_review = 10, user_notes = 5 }
```

Both options take entry keys and apply to the sidebar and the user menu. Restart the app after a change.

A malformed table stops the app and names the option. A key no entry has is ignored, and [`product:validate`](/cli/product/validate#phase-5-menus) warns about it.

---

## Drawing the menus in a shell

{% raw %}
```jinja
<ul class="sidebar-nav">
  {% for section in menu_sections() %}
    {% if section.label %}<li class="sidebar-header">{{ section.label }}</li>{% endif %}
    {% for item in section.entries %}
      <li class="sidebar-item{{ ' active' if item.active }}">
        <a class="sidebar-link" href="{{ item.url }}"
           {% if item.aria_current %}aria-current="{{ item.aria_current }}"{% endif %}
           {% if item.external %}target="_blank" rel="noopener"{% endif %}>
          {{ item.label }}
          {% if item.badge %}<span class="badge">{{ item.badge }}</span>{% endif %}
        </a>
      </li>
    {% endfor %}
  {% endfor %}
</ul>
```
{% endraw %}

`menu_sections()` gives the sidebar's sections with something to show, in order. `user_menu_sections()` gives the account's dropdown in the same shape. Read `section.entries`, because `section.items` is the dict's own method.

A shell that never calls `menu_sections()` shows none of the entries.

---

## Moving a shell from menu slots to the registry
{: #from-menu-slots-to-the-registry }

Older features fill menu slots with markup, such as `layout.anonymous_sidebar`. A feature that registers its entries and still fills its slot would show each entry twice. So a shell that draws the registry reads its menu slots through `menu_slot(name)`, which leaves out the features that have entries.

```html
{% raw %}{% for hook in menu_slot("layout.sidebar.authenticated.items") %}{{ hook() | safe }}{% endfor %}{% endraw %}
```

1. Each feature registers its entries and keeps its menu hooks for one minor version.
2. Your product moves its shell to the registry in the change that pins those versions.
3. The next minor of each feature drops its menu hooks.

The scaffolded `base_template.html` draws the registry and, after it, the menu slots of the features without entries.

---

## Choosing a page's layout
{: #layouts-by-shell }

{% raw %}
```jinja
{% extends shell('app') %}

{% block content %}
  <h1>Notes</h1>
{% endblock %}
```
{% endraw %}

`shell(name)` returns the template a page extends. Your product can point a shell at another layout and no page changes.

| Name | Resolves to | Unless |
|------|-------------|--------|
| `app` | `base_template.html` | `SPLENT_SHELL_APP` names another template |
| `public` | `public_base.html` | `SPLENT_SHELL_PUBLIC` names another template |
| `login` | The `app` shell | `AUTH_LOGIN_LAYOUT` names a template |

Set them in `[tool.splent.config]`. They move only the pages that extend `shell(...)`, the framework's 403 page among them. A page that names a file, such as `{% raw %}{% extends "base_template.html" %}{% endraw %}`, stays in that file.

A sign-in page that extends `config.AUTH_LOGIN_LAYOUT or "base_template.html"` ignores `SPLENT_SHELL_APP`. When you move the application shell, set `AUTH_LOGIN_LAYOUT` too.

{: .warning }
> The template a shell setting names must extend a file, never that same shell. A layout that extends `shell('app')` while `SPLENT_SHELL_APP` names it extends itself, and the page fails with `RecursionError`.

---

## What the application shell provides
{: #what-the-application-shell-provides }

Any template a product uses as `shell('app')` must provide these blocks and slots. The `base_template.html` that [`product:create`](/cli/product/create) writes has them all.

| Block | Holds |
|-------|-------|
| `title` | The page's name. The shell adds the site's name to `<title>`. It defaults to the variable `title`, so `{% raw %}{% set title = ... %}{% endraw %}` works too |
| `head_extra` and `head` | Tags the page adds to `<head>` |
| `breadcrumb` | The page's trail, above its content |
| `content` | The page |
| `scripts` | Scripts at the end of `<body>`, after `layout.scripts` |

The menus come from `menu_sections()` and `user_menu_sections()`. The slots are for widgets.

| Slot | Where | For example |
|------|-------|-------------|
| `layout.head.css` | `<head>`, after the shell's stylesheets | A feature's stylesheet |
| `layout.header.menu` | The header bar, before its buttons | A search box |
| `layout.navbar.items` | The header's buttons, before the account menu | An export button |
| `layout.navbar.user` | The top of the account menu, for a signed-in account | Who is signed in |
| `layout.footer` | The footer | Links and credits |
| `layout.scripts` | The end of `<body>`, before the `scripts` block | A feature's script bundle |

The shell draws the button that opens the account menu and the divider under `layout.navbar.user`, so a feature that fills the slot draws neither. See the [slots of the product layout](/framework/template-system#product-layout-hooks).

---

## Loading assets per shell
{: #assets-per-shell }

```python
from splent_framework.assets.asset_registry import register_asset

register_asset(
    "css", "skin_ocean.assets", order=200, shell="app",
    subfolder="css", filename="admin_ocean.css",
)
```

| Argument | Values |
|----------|--------|
| `shell` | `"public"` (default), `"app"` or `"both"`. Registering the same asset again for the other shell makes it serve both |
| `scope` | `scope="blueprint"` loads it only on the pages of its own blueprint. By default, on every page of the shell |

A shell draws its assets with `render_assets("css", shell="app")`, or reads their URLs with `get_assets`. Both return the assets of that shell plus those for `"both"`, in order and without repeats. Without `shell`, you get the public shell's.

---

## Using the CSP nonce
{: #the-csp-nonce }

{% raw %}
```jinja
<script nonce="{{ csp_nonce() }}" src="{{ href }}"></script>
```
{% endraw %}

Put `csp_nonce()` on the tags your template owns. It is the same for every call within a request.

The [policy composed per page](/framework/configuration#content-security-policy-per-page) carries the nonce in `script-src` and `style-src`. A policy you write in `SPLENT_CONTENT_SECURITY_POLICY` is sent as written, so the nonce does nothing there unless your policy asks for it.

---

## Reference

### register_menu_item and register_user_menu_item

Both in `splent_framework.nav.menu_registry`, with the same arguments. A user menu entry's default section is `account`.

| Argument | Default | Meaning |
|----------|---------|---------|
| `key` | Required | Stable identifier. Registering it again replaces the entry |
| `label` | Required | A lazy string, a plain string translated when drawn, or a function with no arguments |
| `endpoint` | `None` | The endpoint it opens. Give this or `href`, not both |
| `href` | `None` | A URL, used as written |
| `icon` | `None` | An icon name |
| `section` | `"main"` | The section it belongs to |
| `order` | `100` | Lower first within the section, ties by key |
| `roles` | `None` | The roles that see it, in place of its screen's. One role may be a string |
| `badge` | `None` | A value, or a function with no arguments |
| `match` | The endpoint | Keyword only. The endpoint prefix, or a tuple of them, that make it current |
| `external` | `False` | Keyword only. The shell opens it in a new tab with `target="_blank"` and `rel="noopener"` |

`register_menu_match(key, match)` takes an entry's key and a prefix, or several.

### register_menu_section

| Argument | Default | Meaning |
|----------|---------|---------|
| `key` | Required | The name entries use in `section` |
| `label` | Required | The heading, translated like a label. `""` or `None` for none |
| `order` | `100` | Lower first |
| `audience` | `"signed_in"` | Keyword only. `"signed_in"`, `"anonymous"` or `"everyone"` |

### Default sections

| Key | Heading | Order | For |
|-----|---------|-------|-----|
| `site` | None | 50 | Everyone, signed in or not |
| `main` | Menu | 100 | Signed-in accounts |
| `admin` | Administration | 200 | Signed-in accounts |
| `developer` | Developer | 300 | Signed-in accounts |
| `account` | Account | 400 | Signed-in accounts |
| `anonymous` | Get started | 500 | Visitors who are not signed in |

An entry whose screen is gated is never shown in `anonymous`, with a warning.

### Reading the menus

| Function | Returns |
|----------|---------|
| `menu(section="main")` | The entries of one sidebar section the account sees |
| `menu_sections()` | `[{"key", "label", "entries"}]`, the sidebar's sections with something to show, in order. `label` is `""` for a section without a heading |
| `user_menu()` | Every user menu entry the account sees |
| `user_menu_sections()` | The user menu grouped by section, in the same shape |
| `menu_slot(name)` | The callbacks of the slot `name` whose features register no menu entry |
| `unknown_menu_keys(app=None, layout=None)` | The keys of the product's table that no entry has |
| `parse_layout_menu(raw)` | The table checked and normalized, or `ValueError` |
| `clear_menus()` | Empties both menus and restores the default sections, for tests |

`menu`, `menu_sections`, `menu_slot`, `user_menu`, `user_menu_sections`, `shell` and `csp_nonce` are globals of every template, next to the [others](/framework/template-system#summary-of-variables-available-in-every-template).

`required_roles(view)`, in `splent_framework.decorators.decorators`, gives the roles `role_required` asks for on a view, `()` for none, or `None` when it does not gate the view.

Each entry is a dict with these keys.

| Key | Holds |
|-----|-------|
| `key`, `label`, `url`, `icon`, `section` | The entry's key, translated text, URL, icon name and section |
| `active` | `True` on the current entry |
| `aria_current` | `"page"` on the current entry, else `None` |
| `badge` | The badge value, or `None` |
| `external` | `True` for an entry the shell opens in a new tab |

Outside a request, as in a mail, nobody is signed in and nothing is current, and an endpoint entry is left out unless `SERVER_NAME` is set. Outside any app context the menus are empty and `csp_nonce()` raises `RuntimeError`.

The registries belong to the process. When a test session builds two apps, both serve the entries of the last one.

### Errors

| Call | Raises `ValueError` when |
|------|--------------------------|
| `register_menu_item`, `register_user_menu_item` | The key is empty, both `endpoint` and `href` are given or neither, `order` is not a whole number, or an entry in `anonymous` has `roles` |
| `register_menu_match` | The key is empty or there is no prefix |
| `register_asset(..., shell=...)` | `shell` is not `"public"`, `"app"` or `"both"` |
| `get_assets(kind, shell=...)`, `render_assets` | `shell` is not `"public"` or `"app"` |
| `shell(name)` | `name` is not `"app"`, `"public"` or `"login"` |
