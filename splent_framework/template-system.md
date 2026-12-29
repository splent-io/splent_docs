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

SPLENT templates are Flask's Jinja templates with two additions. A feature can put variables in every template, and it can add HTML to a named slot of a layout without editing the layout.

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
</figure>

## Passing variables to every template

Define `inject_context_vars(app)` in your feature's `__init__.py`. The dict reaches every template of the product.

```python
def inject_context_vars(app):
    return {"notes_enabled": True, "notes_page_size": 20}
```

{% raw %}
```jinja
{% if notes_enabled %}
  <a href="{{ url_for('notes.index') }}">Notes</a>
{% endif %}
```
{% endraw %}

When two features return the same key, the one that loads later wins, so prefix your keys with the feature's name. A function that raises, or returns something that is not a dict, is logged and skipped.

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

`get_template_hooks(name)` gives you the slot's functions in order. To show markup of your own in an empty slot, use `render_template_hooks(name)`, which returns their joined output.

{% raw %}
```jinja
{% set extra = render_template_hooks("notes.sidebar") %}
{% if extra %}{{ extra }}{% else %}<p>{{ _('Nothing here yet.') }}</p>{% endif %}
```
{% endraw %}

---

## Opening a slot for other features

Any feature can open slots in its own templates. Name a slot `<feature>.<template>.<slot>`, apart from the product's `layout.*` slots.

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

The gift cards feature requires the shop in the UVL, and the shop never imports it. Without gift cards, the slot draws nothing.

---

## Replacing a base feature's hook

A refiner declares the slot in its `pyproject.toml`, then calls `replace_template_hook`.

```toml
[tool.splent.refinement.overrides]
hooks = [{ target = "layout.footer" }]
```

```python
from splent_framework.hooks.template_hooks import replace_template_hook


def init_feature(app):
    replace_template_hook("layout.footer", custom_terms_link)
```

The callbacks its base put in that slot go, and every other feature's stay. A hook belongs to the feature whose code registers it. Called from outside any feature, as in a test, it replaces every callback of the slot.

Without the declaration the app stops at start with `FeatureError`. Only one refiner of a base may replace a given slot. See [Template hooks](/foundations/extensibility/template-hooks#hook-replacement).

---

## Product layout hooks

The `base_template.html` that `product:create` scaffolds defines 12 standard hook slots.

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

Declare menu entries in the [menu registry](/framework/menus-and-shells#menu-entries). The menu slots are for features that register no entry, and they are the whole menu when the registry has nothing for the account. See [From menu slots to the registry](/framework/menus-and-shells#from-menu-slots-to-the-registry).

The public website has a shell and slots of its own, see [Theme system](/framework/theme-system#filling-the-public-shells-slots).

---

## Loading a feature's scripts

Each feature adds its own bundle through the `layout.scripts` slot.

```python
# splent_feature_notes/hooks.py
from splent_framework.assets.feature_assets import feature_script
from splent_framework.hooks.template_hooks import register_template_hook


def notes_scripts():
    return feature_script("notes")


register_template_hook("layout.scripts", notes_scripts)
```

`feature_script("notes")` draws the bundle from the [asset route](/framework/architecture-layers/blueprints#asset-routes) with its version, integrity and nonce (see [A feature's bundle](/cli/feature/assets#a-features-bundle)). A hook that draws something counts its feature as drawn on the page, for the page's [Content-Security-Policy](/framework/configuration#content-security-policy-per-page).

---

## Showing stored HTML
{: #stored-rich-text }

HTML your feature stores and shows again goes through the `rich_text` filter.

{% raw %}
```jinja
<div class="prose">{{ note.content | rich_text }}</div>
```
{% endraw %}

{: .warning }
> Never use `| safe` on a stored value. It runs whatever the value holds, a script included. Keep `| safe` for markup your code built itself, such as a hook's output.

The filter returns `Markup`, shows `None` as nothing, and can run twice on the same value. In Python, call the function behind it.

```python
from splent_framework.rich_text import sanitize_html

excerpt = sanitize_html(post.excerpt)
```

A body stored as markdown goes through [`render_markdown`](/foundations/markdown).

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

A stored body keeps an `iframe` only when its `src` is an `https` address on a host your product lists. The list is empty by default.

```toml
[tool.splent.config]
RICH_TEXT_EMBED_HOSTS = ["www.youtube.com", "player.vimeo.com"]
```

In a `.env` the list is comma separated, and `sanitize_html(value, embed_hosts=[...])` replaces it for one call.

- List each host exactly as addresses write it. `www.youtube.com` and `youtube.com` are two entries, and no subdomain is included.
- Never list your product's own host. A frame of the page's own origin can lift its own sandbox.
- Add the hosts to your `frame-src` too when you send a policy in `SPLENT_CONTENT_SECURITY_POLICY`, or the browser blocks the frame.

A kept iframe keeps `src`, `width`, `height`, `title`, `allow` (only `fullscreen`, `picture-in-picture` and `encrypted-media`) and `allowfullscreen`, and nothing inside it. It always gets `sandbox="allow-scripts allow-same-origin allow-popups allow-presentation"`, `loading="lazy"` and `referrerpolicy="strict-origin-when-cross-origin"`.

An address with a port, a trailing dot, userinfo (`user@`), no scheme or `http` is refused, and so is a host with a space, a backslash, a percent escape or a letter outside ASCII. The host is compared in any case.

### Showing a stored address
{: #stored-addresses }

An address your feature stores goes into `href` or `src` through `safe_url`.

{% raw %}
```jinja
<a href="{{ event.link | safe_url }}">More info</a>
```
{% endraw %}

It keeps `https:`, `http:`, `mailto:` and addresses with no scheme, such as a path on the site, and turns anything else, `javascript:` and `data:` included, into an empty string.

A form that stores an address refuses a bad one with `is_safe_url(value)` from `splent_framework.rich_text`.

---

## Drawing notices and delete buttons

{% raw %}
```html
{{ flashes() }}

{% for note in notes %}
  {{ note.title }}
  {{ delete_button(url_for('notes.delete', note_id=note.id), note.title) }}
{% endfor %}
```
{% endraw %}

`flashes()` draws each message a view sent with `flash()`, or nothing.

| `flash(message, category)` | Notice |
|----------------------------|--------|
| `"success"`, `"info"`, `"warning"`, `"danger"` | Of that colour |
| `"error"` | Red, as `"danger"` |
| No category, or any other | Blue, as `"info"` |

`delete_button(url, name="", question=None, label=None)` draws a form that asks before it is sent by `POST` to `url`, with its CSRF token.

| Call | Question | Button |
|------|----------|--------|
| `delete_button(url, note.title)` | "Remove Groceries?" | A cross |
| `delete_button(url)` | "Remove this?" | A cross |
| `delete_button(url, question=_("Delete this note?"), label=_("Delete"))` | Yours | Your words |

The framework's own words follow the page's language.

---

## Using the page script

Every page of every shell loads `splent-ui.js`, which the framework serves in the `layout.scripts` slot. It gives your templates these `data-` attributes and your scripts a `SPLENT` object.

| Attribute | What it does |
|-----------|--------------|
| `data-confirm` | Asks before the form is sent. Works on a form, a link, a button outside a form, or one submit button only |
| `data-confirm-title`, `data-confirm-button` | The question's title and its button's words |
| `data-confirm-tone="danger"` | Paints the button red |
| `data-copy` | Copies its own value |
| `data-copy-target` | Copies the value or text of the element with that id |
| `data-copied-label` | The words shown for two seconds after copying, "Copied" by default |
| `data-copy-label` | On an element inside the button, marks the part that changes, so an icon stays |
| `data-submit-on-change` | Sends the field's form when the field changes |
| `data-submit-on-blur` | Sends the form when you leave the field or press Enter, if the text changed and is not empty |
| `data-reveal` | Adds a button that shows and hides a password, to the fields on the page when it loads |
| `data-busy` | The words a submit button shows, with a spinner, while its form is sent |

{: .note }
> Use them instead of `onsubmit="return confirm(...)"`, `onchange=` or `onblur=`. A Content-Security-Policy without `'unsafe-inline'` does not run inline handlers, so a form would be sent unasked.

### Asking before a form is sent

{% raw %}
```html
<form method="post" action="{{ url_for('notes.publish', note_id=note.id) }}"
      data-confirm="{{ _('Publish this note?') }}"
      data-confirm-button="{{ _('Publish') }}">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <button type="submit" class="btn btn-primary">{{ _('Publish') }}</button>
</form>
```
{% endraw %}

The question opens in Bootstrap's modal, or in a `<dialog>` on a page without Bootstrap.

### Copying to the clipboard

{% raw %}
```html
<code id="api-key">{{ key }}</code>
<button type="button" class="btn btn-sm btn-light" data-copy-target="api-key">{{ _('Copy') }}</button>
<button type="button" class="btn btn-sm btn-light" data-copy="{{ invite_url }}">{{ _('Copy link') }}</button>
```
{% endraw %}

### Sending a form from a field

```html
<select name="status" class="form-select" data-submit-on-change>...</select>
<input type="text" name="name" value="{{ section.name }}" data-submit-on-blur>
```

Both send the form as its submit button would, so `data-confirm` and `data-busy` still apply.

### Showing a password

```html
<input type="password" name="password" class="form-control" data-reveal>
```

### Marking a button at work

{% raw %}
```html
<button type="submit" class="btn btn-primary" data-busy="{{ _('Saving...') }}">{{ _('Save') }}</button>
```
{% endraw %}

The button is disabled and shows a spinner while its form is sent. An empty `data-busy` keeps its words. From a script, call `SPLENT.busy(button, true)` and `SPLENT.busy(button, false)`.

### Calling the site from a script

```js
try {
    const note = await SPLENT.json('/api/v2/notes', { method: 'POST', body: { title: 'Groceries' } });
    SPLENT.notify('Saved');
} catch (error) {
    SPLENT.notify(error.message, 'danger');
}
```

`SPLENT.json(url, options)` returns the parsed body. A failed answer throws an `Error` whose message is the body's `detail`, `message`, `error` or `title`, with `status` and `body` attached. An answer that is not JSON throws too, such as the login page once the session has ended. `SPLENT.fetch(url, options)` returns the `Response` instead. Both add the page's CSRF token to every call to this site that is not `GET`, `HEAD` or `OPTIONS`, and send a plain object as JSON.

### Showing a notice

`SPLENT.notify(text, tone)` shows a notice in a corner of the page for five seconds, ten for `danger`. The tone is `success` (the default), `danger`, `warning` or `info`.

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
| `flashes()`, `delete_button(url, name="", question=None, label=None)` | What a view flashed, and a button that asks and removes. See [Drawing notices and delete buttons](#drawing-notices-and-delete-buttons) |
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

All in `splent_framework.hooks.template_hooks`. To list, add and remove a feature's hooks, use [`feature:hooks`](/cli/feature/hooks), [`feature:hook-add`](/cli/feature/hook-add) and [`feature:hook-remove`](/cli/feature/hook-remove).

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
