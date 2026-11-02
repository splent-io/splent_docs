---
layout: default
title: Template system
parent: SPLENT Framework
permalink: /framework/template-system
nav_order: 7
---

# Template system
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

SPLENT templates are Flask's Jinja templates with two additions. A feature can put variables in every template, and a feature can add HTML to a named slot of a layout without editing the layout. That is how features you add or remove change the shared pages with no template edit.

```python
from splent_framework.hooks.template_hooks import register_template_hook


def terms_link():
    return '<a href="/terms">Terms of use</a>'


def init_feature(app):
    register_template_hook("layout.footer", terms_link)
```

Every page of the product now shows the link in its footer. Remove the feature and the link goes with it.

<figure class="splent-figure">
<svg viewBox="0 0 760 310" role="img" aria-labelledby="ts-fig-title">
  <title id="ts-fig-title">How context variables and template hooks reach a template</title>
  <defs>
    <marker id="ts-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">CONTEXT VARIABLES</text>
  <rect x="20" y="34" width="210" height="78" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">Each feature</text>
  <text x="36" y="80" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">inject_context_vars(app)</text>
  <text x="36" y="98" font-size="11" fill="var(--fg-muted)">returns a dict</text>
  <line x1="232" y1="73" x2="266" y2="73" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ts-arrow)"/>
  <rect x="270" y="34" width="220" height="78" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="286" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">JinjaManager</text>
  <text x="286" y="80" font-size="11" fill="var(--fg-muted)">one context processor,</text>
  <text x="286" y="98" font-size="11" fill="var(--fg-muted)">base context, then features</text>
  <line x1="492" y1="73" x2="526" y2="73" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ts-arrow)"/>
  <rect x="530" y="34" width="210" height="78" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="546" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">Every template</text>
  <text x="546" y="80" font-size="11" fill="var(--fg-muted)">gets the merged variables,</text>
  <text x="546" y="98" font-size="11" fill="var(--fg-muted)">on every render</text>

  <text x="20" y="146" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">TEMPLATE HOOKS</text>
  <rect x="20" y="156" width="210" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="180" font-size="13" font-weight="600" fill="var(--fg-strong)">notes</text>
  <text x="36" y="200" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">notes_scripts, order 100</text>
  <rect x="20" y="226" width="210" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="250" font-size="13" font-weight="600" fill="var(--fg-strong)">reports</text>
  <text x="36" y="270" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">reports_navbar, order 100</text>
  <line x1="232" y1="186" x2="266" y2="203" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ts-arrow)"/>
  <line x1="232" y1="256" x2="266" y2="256" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ts-arrow)"/>

  <rect x="270" y="156" width="220" height="130" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="286" y="180" font-size="13" font-weight="600" fill="var(--fg-strong)">Hook registry</text>
  <text x="286" y="206" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">layout.scripts</text>
  <text x="300" y="222" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">notes_scripts</text>
  <text x="286" y="248" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">layout.navbar.anonymous</text>
  <text x="300" y="264" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">reports_navbar</text>
  <line x1="492" y1="221" x2="526" y2="221" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ts-arrow)"/>

  <rect x="530" y="156" width="210" height="130" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="546" y="180" font-size="13" font-weight="600" fill="var(--fg-strong)">A layout</text>
  <text x="546" y="206" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">get_template_hooks</text>
  <text x="546" y="222" font-size="11" fill="var(--fg-muted)">the callbacks, by order</text>
  <text x="546" y="248" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">render_template_hooks</text>
  <text x="546" y="264" font-size="11" fill="var(--fg-muted)">their joined output</text>
</svg>
<figcaption>Features return context variables and register hook callbacks while they load. Every render merges the variables, and a layout calls the callbacks of each slot it names.</figcaption>
</figure>

---

## Passing variables to every template

```python
def inject_context_vars(app):
    return {"notes_enabled": True, "notes_page_size": 20}
```

Define `inject_context_vars(app)` in your feature's `__init__.py` and the dict reaches every template of the product, not only your feature's. No `render_template` call has to pass it.

{% raw %}
```jinja
{% if notes_enabled %}
  <a href="{{ url_for('notes.index') }}">Notes</a>
{% endif %}
```
{% endraw %}

When two features return the same key, the one that loads later wins, so prefix your keys with the feature's name. A function that raises, or returns something that is not a dict, is logged and skipped, and the page still renders.

---

## Registering a hook

```python
from splent_framework.hooks.template_hooks import register_template_hook


def notes_navbar_button():
    return '<a class="btn btn-light" href="/notes/new">New note</a>'


def init_feature(app):
    register_template_hook("layout.navbar.items", notes_navbar_button, order=50)
```

A hook is a function with no arguments that returns HTML. Register it from `init_feature` or from your feature's `hooks.py`. Lower `order` draws first, 100 by default, and equal orders keep the order features load in.

{: .warning }
> Register hooks only while the app starts. The registry is shared by the whole process and is not safe to change while requests are served.

---

## Drawing a slot in a template

{% raw %}
```jinja
{% for hook in get_template_hooks("layout.footer") %}
  {{ hook() | safe }}
{% endfor %}
```
{% endraw %}

`get_template_hooks(name)` gives you the slot's functions in order. To keep markup of your own for an empty slot, use `render_template_hooks(name)`, which returns their joined output, empty when no hook drew anything.

{% raw %}
```jinja
{% set extra = render_template_hooks("notes.sidebar") %}
{% if extra %}{{ extra }}{% else %}<p>{{ _('Nothing here yet.') }}</p>{% endif %}
```
{% endraw %}

---

## Opening a slot for other features

Any feature can open slots in its own templates, so optional features extend it without either one knowing the other. Name a slot `<feature>.<template>.<slot>`, apart from the product's `layout.*` slots.

{% raw %}
```jinja
{# splent_feature_shop/templates/shop/checkout_form.html #}
<form method="post">
  <button type="submit">Pay</button>
  {% for hook in get_template_hooks("shop.checkout.form_footer") %}{{ hook() | safe }}{% endfor %}
</form>
```
{% endraw %}

```python
# splent_feature_gift_cards/hooks.py
from flask import render_template
from splent_framework.hooks.template_hooks import register_template_hook


def gift_card_link():
    return render_template("hooks/checkout_footer.html")


register_template_hook("shop.checkout.form_footer", gift_card_link)
```

The shop never imports the gift cards feature, which requires the shop in the UVL. Without gift cards, the slot draws nothing.

---

## Replacing a base feature's hook

```toml
[tool.splent.refinement.overrides]
hooks = [{ target = "layout.footer" }]
```

```python
from splent_framework.hooks.template_hooks import replace_template_hook


def init_feature(app):
    replace_template_hook("layout.footer", custom_terms_link)
```

A refiner declares the slot in its `pyproject.toml`, then calls `replace_template_hook`. The callbacks its base put in that slot go, every other feature's stay, and the new one takes their place once every feature has loaded.

- A hook belongs to the feature whose code registers it, which is how only the base's go.
- Without the declaration the app stops at start with `FeatureError`. Only one refiner of a base may replace a given slot.
- Called from outside any feature, as in a test, it replaces every callback of the slot.

See [Template hooks](/foundations/extensibility/template-hooks#hook-replacement).

---

## Product layout hooks

The `base_template.html` that `product:create` scaffolds defines 12 standard hook slots. Fill them from any feature to add to the application shell.

| Hook name | Purpose |
|-----------|---------|
| `layout.head.css` | Extra stylesheets in `<head>` |
| `layout.header.menu` | The header bar, before its buttons, such as a search box |
| `layout.navbar.items` | The header's buttons, before the account menu |
| `layout.navbar.user` | The top of the account menu for a signed-in account, before the entries of `user_menu_sections()` |
| `layout.footer` | Footer content |
| `layout.scripts` | Extra `<script>` tags before `</body>` |
| `layout.sidebar.top` | Menu slot. Sidebar, above the first section |
| `layout.anonymous_sidebar` | Menu slot. Sidebar items for visitors who are not signed in |
| `layout.authenticated_sidebar` | Menu slot. Sidebar items for signed-in accounts |
| `layout.sidebar.authenticated.items` | Menu slot. Single items inside the signed-in sidebar |
| `layout.navbar.anonymous` | Menu slot. Navbar content for visitors who are not signed in |
| `layout.navbar.authenticated` | Menu slot. Navbar content for signed-in accounts |

The first six are the widget slots every application shell provides, listed with its blocks in [What the application shell provides](/framework/menus-and-shells#what-the-application-shell-provides).

Where the [menu registry](/framework/menus-and-shells#menu-entries) has nothing for the account, the menu slots are the whole menu. Next to it, the sidebar draws `layout.anonymous_sidebar`, `layout.authenticated_sidebar` and `layout.sidebar.authenticated.items` for the features that register no entry, so no entry shows twice. Declare menu entries in the registry (see [From menu slots to the registry](/framework/menus-and-shells#from-menu-slots-to-the-registry)).

The public website has a shell and slots of its own, see [Theme system](/framework/theme-system#filling-the-public-shells-slots).

---

## Loading a feature's scripts

```python
# splent_feature_notes/hooks.py
from splent_framework.assets.feature_assets import feature_script
from splent_framework.hooks.template_hooks import register_template_hook


def notes_scripts():
    return feature_script("notes")


register_template_hook("layout.scripts", notes_scripts)
```

Each feature adds its own bundle through the `layout.scripts` slot and never points at another feature's files. Adding or removing a feature then adds or removes its scripts, and no template breaks.

`feature_script("notes")` draws the bundle from the [asset route](/framework/architecture-layers/blueprints#asset-routes) with its version, integrity and nonce (see [A feature's bundle](/cli/feature/assets#a-features-bundle)). A hook that draws something counts its feature as drawn on the page, for the page's [Content-Security-Policy](/framework/configuration#content-security-policy-per-page).

---

## Showing stored HTML
{: #stored-rich-text }

{% raw %}
```jinja
<div class="prose">{{ note.content | rich_text }}</div>
```
{% endraw %}

HTML your feature stores and shows again goes through the `rich_text` filter. Never use `| safe` on a stored value, which runs whatever it holds, a script included. The filter returns `Markup`, shows `None` as nothing and cleans a value that is already `Markup` too. In Python, call the function behind it.

```python
from splent_framework.rich_text import sanitize_html

excerpt = sanitize_html(post.excerpt)
```

Cleaning twice changes nothing, so a body cleaned when it is saved and again when it is shown loses nothing more.

### Where the filter goes

| Where the stored value goes | What to write |
|-----------------------------|---------------|
| An element's content, such as `<div class="prose">` | `x \| rich_text` |
| An attribute, such as a `title` or a description `meta` | `x \| striptags` |
| A `textarea` where the HTML itself is edited | `x` alone |
| `script`, `style`, `noscript` | Never a stored body |

### What the filter keeps

| Elements | Attributes besides `lang` and `title` |
|----------|---------------------------------------|
| `p`, `h2` to `h6`, `ul`, `ol`, `li`, `blockquote`, `pre`, `code`, `br`, `hr` | None |
| `strong`, `em`, `b`, `i`, `u`, `s`, `span`, `div`, `figure`, `figcaption` | None |
| `table`, `caption`, `thead`, `tbody`, `tfoot`, `tr` | None |
| `th`, `td` | `colspan`, `rowspan`, and `scope` on `th` |
| `a` | `href` with an `http`, `https`, `mailto` or relative address, and `target` only as `_blank` |
| `img` | `src` with an `http`, `https` or relative address, `alt`, `width`, `height` |

Every link gets `rel="noopener noreferrer"`. Everything else goes.

- `style`, `class`, `id` and every event handler, on every element.
- An address with any other scheme, `javascript:` and `data:` included. The attribute goes and the element stays.
- `script`, `style`, `iframe`, `noscript` and `template`, with their content. An `iframe` from a host your product lists is the exception, see below.
- Any other element, such as `h1`, `form` or `font`. The tag goes and its text stays.
- HTML comments.

### Embedding players
{: #embedded-players }

```toml
[tool.splent.config]
RICH_TEXT_EMBED_HOSTS = ["www.youtube.com", "player.vimeo.com"]
```

A stored body keeps an `iframe` only when its `src` is an `https` address on a host your product lists, and none by default. In a `.env` the list is comma separated, and `sanitize_html(value, embed_hosts=[...])` replaces it for one call.

A kept iframe keeps `src`, `width`, `height`, `title`, `allow` (only `fullscreen`, `picture-in-picture` and `encrypted-media`) and `allowfullscreen`, and nothing inside it. It always gets `sandbox="allow-scripts allow-same-origin allow-popups allow-presentation"`, `loading="lazy"` and `referrerpolicy="strict-origin-when-cross-origin"`.

- **List each host exactly as addresses write it.** `www.youtube.com` and `youtube.com` are two entries, and no subdomain is included.
- **Never list your product's own host.** A frame of the page's own origin can lift its own sandbox.
- **Add the hosts to your `frame-src` too** when you send a policy in `SPLENT_CONTENT_SECURITY_POLICY`, or the browser blocks the frame.

{: .note }
> An address with a port, a trailing dot, userinfo (`user@`), no scheme or `http` is refused, and so is a host with a space, a backslash, a percent escape or a letter outside ASCII. The host is compared in any case.

### Showing a stored address
{: #stored-addresses }

{% raw %}
```jinja
<a href="{{ event.link | safe_url }}">More info</a>
```
{% endraw %}

An address your feature stores goes into `href` or `src` through `safe_url`. It keeps `https:`, `http:`, `mailto:` and addresses with no scheme, such as a path on the site, and turns anything else, `javascript:` and `data:` included, into an empty string. It reads the scheme the way a browser does, so spaces, tabs and case do not sneak one past.

A form that stores an address refuses a bad one with `is_safe_url(value)` from `splent_framework.rich_text`.

{: .note }
> A body stored as markdown goes through [`render_markdown`](/foundations/markdown) instead. Keep `| safe` for markup your code built itself, such as a hook's output, never for a value read from the database.

---

## Using the page script

Every page of every shell loads `splent-ui.js`, a small script the framework serves in the `layout.scripts` slot. It gives your templates a few behaviours through `data-` attributes and your scripts a `SPLENT` object. You add nothing to use it.

### Asking before a form is sent

{% raw %}
```html
<form method="post" action="{{ url_for('notes.delete', note_id=note.id) }}"
      data-confirm="{{ _('Delete this note?') }}"
      data-confirm-button="{{ _('Delete') }}"
      data-confirm-tone="danger">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <button type="submit" class="btn btn-outline-danger">{{ _('Delete') }}</button>
</form>
```
{% endraw %}

`data-confirm` asks before the form is sent. It also works on a link, on a button outside a form, or on one submit button only. `data-confirm-title` and `data-confirm-button` change the title and the button's words, and `data-confirm-tone="danger"` paints the button red. The question opens in Bootstrap's modal, or in a `<dialog>` on a page without Bootstrap.

{: .note }
> Use it instead of `onsubmit="return confirm(...)"`. A Content-Security-Policy without `'unsafe-inline'` does not run inline handlers, so the action would go ahead unasked.

### Copying to the clipboard

{% raw %}
```html
<code id="api-key">{{ key }}</code>
<button type="button" class="btn btn-sm btn-light" data-copy-target="api-key">{{ _('Copy') }}</button>
<button type="button" class="btn btn-sm btn-light" data-copy="{{ invite_url }}">{{ _('Copy link') }}</button>
```
{% endraw %}

`data-copy` copies its own value, and `data-copy-target` the value or text of the element with that id. The button says "Copied" for two seconds, or the words of `data-copied-label`. With an icon, only its `[data-copy-label]` part changes.

### Sending a form from a field

```html
<select name="status" class="form-select" data-submit-on-change>...</select>
<input type="text" name="name" value="{{ section.name }}" data-submit-on-blur>
```

`data-submit-on-change` sends the field's form when the field changes, as a filter or a colour does. `data-submit-on-blur` edits a name in place. Enter leaves the field, and leaving it sends the form when the text changed and is not empty. Both send the form as its submit button would, so `data-confirm` and `data-busy` still apply. Use them instead of `onchange=` or `onblur=`, which the Content-Security-Policy blocks.

### Showing a password

```html
<input type="password" name="password" class="form-control" data-reveal>
```

`data-reveal` adds a button that shows and hides what was typed, to the fields on the page when it loads.

### Calling the site from a script

```js
try {
    const note = await SPLENT.json('/api/v2/notes', { method: 'POST', body: { title: 'Groceries' } });
    SPLENT.notify('Saved');
} catch (error) {
    SPLENT.notify(error.message, 'danger');
}
```

`SPLENT.json(url, options)` returns the parsed body. A failed answer throws an `Error` whose message is the body's `detail`, `message`, `error` or `title`, with `status` and `body` attached. `SPLENT.fetch(url, options)` returns the `Response` instead. Both add the page's CSRF token to every call to this site that is not `GET`, `HEAD` or `OPTIONS`, and send a plain object as JSON.

### Showing a notice

`SPLENT.notify(text, tone)` shows a notice in a corner of the page for five seconds, ten for `danger`. The tone is `success` (the default), `danger`, `warning` or `info`.

### Marking a button at work

{% raw %}
```html
<button type="submit" class="btn btn-primary" data-busy="{{ _('Saving...') }}">{{ _('Save') }}</button>
```
{% endraw %}

While its form is sent, the button is disabled and shows a spinner, with the words of `data-busy` if it has some. From a script, call `SPLENT.busy(button, true)` and `SPLENT.busy(button, false)`.

---

## Reference

### Variables available in every template
{: #summary-of-variables-available-in-every-template }

| Name | What it gives |
|------|---------------|
| `SPLENT_APP` | The product's name |
| `get_template_hooks(name)`, `render_template_hooks(name)` | A slot's callbacks in order, or their joined output as `Markup` |
| `get_assets(kind, shell="public")`, `render_assets(kind, shell="public")` | The `"css"` or `"js"` assets registered for a shell, as URLs or as tags with integrity and nonce |
| `feature_script(feature, entry=None, defer=True)`, `feature_style(feature, entry=None)` | A feature's bundle, see [A feature's bundle](/cli/feature/assets#a-features-bundle) |
| `menu(section)`, `menu_sections()`, `user_menu()`, `user_menu_sections()` | The menu entries the account sees, see [Menus and shells](/framework/menus-and-shells) |
| `shell(name)` | The layout of the `"app"`, `"public"` or `"login"` shell |
| `csp_nonce()` | The request's Content-Security-Policy nonce |
| `has_endpoint(name)` | Whether the endpoint exists in this product |
| `has_role(*roles, endpoint=None)` | Whether the account may open a screen, as `role_required` decides. See [Access control](/framework/access-control#hide-a-link) |
| `param(feature, key)` | A parameter a feature declares in `[tool.splent.config_schema]`, typed |
| `feature_setting(feature, key)`, `feature_settings(feature)` | Settings an administrator edits, the panel's value first, then the environment |
| `localized(raw, default="")` | A string your product supplied, in the active language |
| `icon(name, size=None, class_="", label=None, set=None)` | An icon of a registered set, as inline SVG |
| `empty_state(title, text="", icon=None, action=None, compact=False)` | The block that says a list has nothing to show yet |
| `pager(page)` | The pagination under a list paged with `page_of`, see [Content helpers](/framework/content#paging-a-list) |
| `external_url_for(endpoint, **values)` | A link on the site's own address, see [The site](/framework/site#building-links-for-mails-and-documents) |
| `html_lang`, `current_locale`, `supported_locales` | The active language and the product's languages |
| What each feature's `inject_context_vars(app)` returns | Its variables |
| `request`, `session`, `g`, `url_for`, `config` and the rest | Flask's own |

| Filter | What it does |
|--------|--------------|
| `rich_text` | Stored HTML cut down to the [allowlist](#stored-rich-text) |
| `safe_url` | A stored address, or `""` when it is not [safe](#stored-addresses) |
| `summary(length=160)` | Plain text for a description, see [Content helpers](/framework/content#writing-a-summary) |
| `date`, `datetime`, `time_tag` | A date in the page's language and the product's time zone, `time_tag` as a `<time>` element |
| `filesize` | A size in bytes as words, such as `1.5 MB` |

### Template hook functions

All in `splent_framework.hooks.template_hooks`.

| Function | What it does |
|----------|--------------|
| `register_template_hook(name, func, order=100)` | Adds `func` to the slot. Lower `order` first |
| `replace_template_hook(name, func, order=100)` | Replaces the callbacks the calling refiner's base put in the slot |
| `remove_template_hook(name, func)` | Removes one callback |
| `get_template_hooks(name)` | The slot's callbacks, sorted by `order` |
| `render_template_hooks(name)` | Calls them and returns the joined output as `Markup` |
| `resolve_pending_replacements()` | Applies the replacements asked for while features loaded. The feature loader calls it |
| `unreplaced_hook_overrides(registry)` | Declared hook overrides whose refiner never called `replace_template_hook` |
| `clear_hooks()` | Empties the registry, for tests |

---

## See also

- [Feature loading](/framework/feature-loading), for when `inject_context_vars` is collected.
- [Application initialization](/framework/application-initialization), for when the template globals are set up.
- [Theme system](/framework/theme-system), for the public shell and its slots.
- [Extensibility](/foundations/extensibility), for how refiners extend and override base features.
- [`feature:hooks`](/cli/feature/hooks), [`feature:hook-add`](/cli/feature/hook-add) and [`feature:hook-remove`](/cli/feature/hook-remove), to list, add and remove a feature's hooks.
