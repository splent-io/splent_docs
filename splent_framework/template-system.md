---
layout: default
title: Template system
parent: SPLENT Framework
permalink: /framework/template-system
nav_order: 7
---

# Template system
{: .no_toc }

SPLENT adds two mechanisms to Flask's Jinja2. **Context processors** put each feature's variables in every template, and **template hooks** let features contribute HTML to named slots in a layout without editing it.
{: .fs-4 .fw-300 }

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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## JinjaManager

**File**. `managers/jinja_manager.py`

[Step 11](/framework/application-initialization#11-jinja-context) of the factory, after the locale and before the features. It does three things.

1. **Registers a context processor.** On every render it starts from the base context (`{"SPLENT_APP": ...}` plus `extra_context`) and merges each feature's `inject_context_vars(app)`. A feature whose function returns something other than a dict logs a warning, and one that raises logs an error with the traceback. Either way that feature's contribution is skipped and the request goes on.
2. **Registers the Jinja globals** listed in the [summary](#summary-of-variables-available-in-every-template).
3. **Registers the `rich_text` and `safe_url` filters**, which every template showing stored HTML or a stored address uses. See [Stored rich text](#stored-rich-text) and [Stored addresses](#stored-addresses).

---

## Stored rich text

**File**. `rich_text/sanitize.py`

HTML a feature stores and shows again, such as a note's content, an item's description or a page of terms, is rendered with the `rich_text` filter and never with `| safe`. `| safe` runs whatever the value contains, so anyone who can edit it could put a script on a public page.

{% raw %}
```jinja
<div class="prose">{{ note.content | rich_text }}</div>
```
{% endraw %}

The filter is `sanitize_html` from `splent_framework.rich_text`, for Python code that needs the same result.

```python
from splent_framework.rich_text import sanitize_html

excerpt = sanitize_html(post.excerpt)
```

It returns `Markup`, so the output is not escaped again, and `None` renders as nothing. A value that is already `Markup` is cleaned all the same.

### Where the filter goes

The filter goes in element content only, where the markup it returns is read as elements. Never put it inside an attribute, where a quote in that markup closes the attribute and the rest of the body is read as more attributes. Never put it in a raw text element such as `textarea`, `script`, `style` or `noscript`, where nothing is read as markup.

| Where the stored value goes | What to write |
|-----------------------------|---------------|
| An element's content, such as `<div class="prose">` | `x \| rich_text` |
| An attribute, such as a `title` or a description `meta` | `x \| striptags`, which autoescaping then escapes |
| A `textarea` where the HTML itself is edited | `x` alone, escaped by autoescaping |
| `script`, `style`, `noscript` | Never a stored body |

### Cleaning twice

The result is settled. Cleaning it again gives it back unchanged, so a body cleaned when it is saved and again when it is shown loses nothing the second time.

One pass of nh3 is not enough for that, for two reasons.

- nh3 unwraps an element it does not keep and leaves its children where it stood. Some of those elements, `object`, `applet`, `button` and `marquee`, are boundaries the HTML parser does not cross, so `<p><object><p>x</p></object></p>` comes out as a `p` inside a `p`, which the next parse splits into three paragraphs.
- The parser drops the newline right after `<pre>`, and nh3 does not write it back, so a `pre` whose text starts with a newline would lose one on every pass.

So nh3 runs again on its own output until nothing changes, at most four times (`MAX_PASSES`), and a `pre` whose text starts with a newline gets back the one the parser drops. Every body tried settles within three passes. A body still changing after four, which takes markup no editor writes, is reduced to its text, which is settled.

### What the allowlist keeps

Every element in the table keeps `lang` and `title`, and the second column names what else it keeps.

| Elements | Attributes besides `lang` and `title` |
|----------|---------------------------------------|
| `p`, `h2` to `h6`, `ul`, `ol`, `li`, `blockquote`, `pre`, `code`, `br`, `hr` | None |
| `strong`, `em`, `b`, `i`, `u`, `s`, `span`, `div` | None |
| `figure`, `figcaption` | None |
| `table`, `caption`, `thead`, `tbody`, `tfoot`, `tr` | None |
| `th`, `td` | `colspan`, `rowspan`, and `scope` on `th` |
| `a` | `href` with an `http`, `https`, `mailto` or relative address, and `target` only as `_blank` |
| `img` | `src` with an `http`, `https` or relative address, `alt`, `width`, `height` |

Every link gets `rel="noopener noreferrer"` in place of any `rel` the body wrote, so a page a link opens cannot reach back through `window.opener`.

### What it takes away

- `style`, every event handler (`onclick`, `onerror` and the rest), `class` and `id`, on every element.
- A link or image address with `javascript:`, `data:` or any scheme the table does not name, `tel:`, `ftp:`, `sms:`, `irc:` and `xmpp:` among them. The attribute goes and the element stays. An image loses a `mailto:` source too.
- `script`, `style`, `iframe`, `noscript` and `template`, with everything inside them. An `iframe` from a host the product lists is the one exception, see [Embedded players](#embedded-players).
- Any other element outside the list, `h1`, `form`, `object` and `font` among them. The tag goes and its text stays.
- HTML comments.

`class` goes because nothing in the catalog styles the classes stored bodies carry, and a class would let a body borrow the site's own stylesheet, a fixed full screen overlay for instance. `id` goes because it names a property on `window` that a script may read. The page's title is its `h1`, so an `h1` inside a body keeps its words and loses the tag.

### Embedded players

Bodies imported from the old sites embed videos and puzzles in iframes. None is kept unless the product lists the host it comes from in `RICH_TEXT_EMBED_HOSTS`, which is empty by default.

```toml
[tool.splent.config]
# Hosts whose players a stored body may embed, as their addresses write them.
RICH_TEXT_EMBED_HOSTS = ["www.youtube.com", "player.vimeo.com"]
```

`product:env` writes the list into the environment as `RICH_TEXT_EMBED_HOSTS=www.youtube.com,player.vimeo.com`, which is also how a deployment's env file sets it. A product's `config.py` may set it in `app.config` instead, as a list or as one comma separated string, and `app.config` is read first. The filter reads the setting every time it runs, and `sanitize_html(value, embed_hosts=[...])` replaces it for one call.

An iframe is kept when its `src` is an `https` address on one of the listed hosts, compared in any case. A kept iframe

- keeps `src`, `width`, `height`, `title`, `allow` and `allowfullscreen`, and nothing else,
- keeps in `allow` only `fullscreen`, `picture-in-picture` and `encrypted-media`, without any origin written after them,
- gets `sandbox="allow-scripts allow-same-origin allow-popups allow-presentation"`, `loading="lazy"` and `referrerpolicy="strict-origin-when-cross-origin"`, in place of any the body wrote,
- loses whatever was written inside it.

The sandbox lets the player run its scripts with its own cookies, open a window, which stays sandboxed, and present on a cast device. It leaves out navigating the page, submitting forms, dialogs and downloads. Every other iframe goes with its content.

| `src`, with `www.youtube.com` listed | Kept |
|--------------------------------------|------|
| `https://www.youtube.com/embed/abc` | Yes |
| `HTTPS://WWW.YOUTUBE.COM/embed/abc` | Yes, the host is compared in any case |
| `http://www.youtube.com/embed/abc` | No, only `https` |
| `//www.youtube.com/embed/abc`, `/embed/abc` | No, an address with no scheme |
| `https://youtube.com/embed/abc`, `https://m.www.youtube.com/embed/abc` | No, an entry names one host and none of its subdomains |
| `https://www.youtube.com.evil.example/embed/abc` | No, another host |
| `https://user@www.youtube.com/embed/abc`, `https://www.youtube.com@evil.example/` | No, an address with userinfo |
| `https://www.youtube.com./embed/abc`, `https://www.youtube.com:443/embed/abc` | No, a trailing dot or a port |
| A host holding a backslash, a space, a tab, a percent escape or a letter outside ASCII | No |
| `javascript:` and `data:` addresses | No |

- **List each host as the address writes it.** `www.youtube.com` and `www.youtube-nocookie.com` are two entries. Subdomains are not included, because a provider that gives every account its own subdomain would let anyone with an account in.
- **Never list the product's own host.** A frame from the page's own origin with `allow-scripts` and `allow-same-origin` can lift its own sandbox.
- **A Content-Security-Policy needs the hosts too.** A product that sends `SPLENT_CONTENT_SECURITY_POLICY` with a `frame-src` lists the same hosts there, or the browser blocks the frame the filter kept.

### Stored addresses

An address a feature stores, such as an event's link or a tool's website, goes into `href` or `src` through the `safe_url` filter.

{% raw %}
```jinja
<a href="{{ event.link | safe_url }}">More info</a>
```
{% endraw %}

| Address | Result |
|---------|--------|
| `https://`, `http://` or `mailto:` | Kept as written |
| A path on the site (`/events/2026`, `#map`) | Kept as written |
| `javascript:`, `data:` or any other scheme | An empty string |

The scheme is read the way a browser reads it, so spaces or control characters at the ends, tabs or newlines inside and any case do not get a `javascript:` past it. The result is plain text, and the template still escapes it.

A form that stores an address refuses a bad one with `is_safe_url(value)` from `splent_framework.rich_text`, so the filter only has to catch what was stored before the form checked it.

### Rich text, markdown and `| safe`

A body stored as markdown goes through [`render_markdown`](/foundations/markdown) instead, which has its own allowlist. `| safe` stays for markup the code built itself, such as a template hook's output, and never for a value read from the database.

---

## inject_context_vars

**Defined in** each feature's `__init__.py`.

```python
def inject_context_vars(app):
    return {
        "is_redis_enabled": True,
        "app_version": "1.1.0",
    }
```

The dict reaches every template of the product, not only the feature's own. Use it for feature flags (`notes_enabled`), configuration values a template needs (`shop_currency`), current user helpers, or any value you would otherwise pass to every `render_template` call.

{% raw %}
```html
<!-- No argument needed in render_template, available automatically -->
{% if notes_enabled %}
  <a href="{{ url_for('notes.index') }}">Notes</a>
{% endif %}
```
{% endraw %}

A feature's blueprint drops the `splent_feature_` prefix, so the endpoint is `notes.index`. When two features return the same key, the later one in load order wins, so prefix keys with the feature name.

```python
# Risky. "enabled" is too generic
return {"enabled": True}

# Safe
return {"notes_enabled": True}
```

---

## Template hooks

**File**. `hooks/template_hooks.py`

A template hook is a named slot in a layout. Features register callbacks for the slot, and the layout calls them in order and renders what they return.

| Function | Description |
|----------|-------------|
| `register_template_hook(name, func, order=100)` | Add `func` to slot `name`. Lower `order` renders first |
| `replace_template_hook(name, func, order=100)` | For a refiner that declares `name` in `overrides.hooks`. Removes the callbacks its base registered in the slot, keeps everyone else's and adds `func`. Called from outside any feature, replaces every callback of the slot |
| `resolve_pending_replacements()` | Apply the replacements asked for while the features loaded. `FeatureManager` calls it after the last feature |
| `unreplaced_hook_overrides(registry)` | Declared hook overrides whose refiner never called `replace_template_hook` |
| `remove_template_hook(name, func)` | Remove one callback from slot `name` |
| `get_template_hooks(name)` | The callbacks of slot `name`, sorted by `order` |
| `render_template_hooks(name)` | Call every callback of slot `name` with no arguments and return their joined output as `Markup`, empty when nothing rendered |
| `clear_hooks()` | Reset the registry, pending and applied replacements included (for tests) |

The registry is a module-level dict and is not thread-safe for writes. Register hooks only at startup, in `init_feature` or `hooks.py`, never while handling a request.

### Registering a hook

```python
from splent_framework.hooks.template_hooks import register_template_hook

def init_feature(app):
    register_template_hook("nav_items", render_nav_item)

def render_nav_item():
    return '<li><a href="/notes">Notes</a></li>'
```

The callback remembers the feature whose code registered it, which is what lets a refiner replace only its base's callbacks.

### Calling hooks in a template

{% raw %}
```html
<!-- base.html or any layout -->
<ul class="nav">
  {% for item in get_template_hooks("nav_items") %}
    {{ item() | safe }}
  {% endfor %}
</ul>
```
{% endraw %}

Callbacks come sorted by `order`, and ties keep registration order, which follows the feature load order. `render_template_hooks(name)` calls them and joins the output in one go, and returns an empty string when nothing rendered, so a template can keep a fallback for an empty slot.

### Replacing a hook

A refiner replaces the callbacks its base registers in a slot after declaring the slot in its `pyproject.toml`.

```toml
[tool.splent.refinement.overrides]
hooks = [{ target = "nav_items" }]
```

```python
from splent_framework.hooks.template_hooks import replace_template_hook

def init_feature(app):
    replace_template_hook("nav_items", custom_nav_item)

def custom_nav_item():
    return '<li><a href="/custom-notes">Custom Notes</a></li>'
```

- It removes the callbacks the caller's base registered in that slot (and earlier ones of the caller), keeps every other feature's and adds `func`.
- A call without the declaration stops startup with `FeatureError`, and only one refiner of a base may replace a given slot.
- During startup the replacement waits until every feature has loaded, then takes the place of the replaced callbacks in the render order.
- A call from outside any feature, such as a test or the product's own code, replaces every callback of the slot.

See [Template hooks](/foundations/extensibility/template-hooks#hook-replacement).

---

## Product layout hooks

The `base_template.html` that `product:create` scaffolds defines 12 standard hook slots. Features fill them to contribute to the shared layout.

| Hook name | Purpose |
|-----------|---------|
| `layout.head.css` | Extra stylesheets in `<head>` |
| `layout.header.menu` | The header bar, before its buttons, such as a search box |
| `layout.navbar.items` | The header's buttons, before the account menu |
| `layout.navbar.user` | The top of the account menu, for a signed-in account, before the entries of `user_menu_sections()` |
| `layout.sidebar.top` | Menu slot. Sidebar, above the first section |
| `layout.anonymous_sidebar` | Menu slot. Sidebar items shown to unauthenticated users |
| `layout.authenticated_sidebar` | Menu slot. Sidebar items shown to authenticated users |
| `layout.sidebar.authenticated.items` | Menu slot. Individual menu items inside the authenticated sidebar |
| `layout.navbar.anonymous` | Menu slot. Navbar content for unauthenticated users |
| `layout.navbar.authenticated` | Menu slot. Navbar content for authenticated users |
| `layout.footer` | Footer content |
| `layout.scripts` | Extra `<script>` tags before `</body>` |

Since CLI 1.45 the template draws the [menu registry](/framework/menus-and-shells#menu-entries), and the six menu slots only while the registry has nothing for the account, the sidebar and the account menu each on its own: a shell draws the registry or the menu slots, never both (see [From menu slots to the registry](/framework/menus-and-shells#from-menu-slots-to-the-registry)). The menu slots are on their way out. A feature declares its entries in the registry, keeps its menu hooks for one more minor while shells that draw these slots remain, and then drops them.

The other six are the widget slots every application shell provides, listed with its blocks in [What the application shell provides](/framework/menus-and-shells#what-the-application-shell-provides).

The public website has its own shell with its own slots, see [Theme system](/framework/theme-system#3-hook-slots-in-the-public-shell).

```python
from flask import url_for
from splent_framework.hooks.template_hooks import register_template_hook

def init_feature(app):
    register_template_hook("layout.footer", render_terms_link)
    register_template_hook("layout.scripts", render_terms_scripts)

def render_terms_link():
    return f'<a href="{url_for("terms.page")}">Terms of use</a>'

def render_terms_scripts():
    src = url_for("terms.assets", subfolder="dist", filename="terms.bundle.js")
    return f'<script src="{src}"></script>'
```

### Feature-defined hook slots

Any feature can open slots of its own in its templates, and other features fill them. That is how optional features extend each other without coupling. Name them `<feature_name>.<template>.<slot>` (for example `shop.checkout.form_footer`), apart from the product's `layout.*` namespace.

The checkout template of a shop feature renders a slot.

{% raw %}
```html
<!-- splent_feature_shop/templates/shop/checkout_form.html -->
<form method="post">
  ...
  <button type="submit">Pay</button>

  {% for hook in get_template_hooks("shop.checkout.form_footer") %}
    {{ hook() | safe }}
  {% endfor %}
</form>
```
{% endraw %}

A gift cards feature fills it with a "Pay with a gift card" link, and the anonymous navbar and sidebar too. This is its `hooks.py`.

```python
# splent_feature_gift_cards/hooks.py
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template


def gift_cards_checkout_footer():
    return render_template("hooks/checkout_footer.html")


def gift_cards_navbar():
    return render_template("hooks/navbar_gift_cards.html")


def gift_cards_sidebar():
    return render_template("hooks/sidebar_gift_cards.html")


register_template_hook("shop.checkout.form_footer", gift_cards_checkout_footer)
register_template_hook("layout.navbar.anonymous", gift_cards_navbar)
register_template_hook("layout.anonymous_sidebar", gift_cards_sidebar)
```

- Shop does not import or reference gift_cards.
- Gift_cards depends on shop in the UVL, so it loads after shop and its hooks register into shop's slots.
- Without gift_cards the slot renders nothing. Removing gift_cards removes the link with no code change.

---

## Frontend asset loading

Each feature adds its own compiled bundle through the `layout.scripts` hook, and never references another feature's assets in a template. Adding or removing a feature then adds or removes its scripts with no template edit, and no template breaks because a feature it pointed at is gone.

```python
# splent_feature_notes/hooks.py (excerpt)
from splent_framework.assets.feature_assets import feature_script
from splent_framework.hooks.template_hooks import register_template_hook


def notes_scripts():
    return feature_script("notes")


register_template_hook("layout.scripts", notes_scripts)
```

`feature_script("notes")` draws the bundle from the asset route every blueprint gets (see [Blueprints](/framework/architecture-layers/blueprints#asset-routes)), with what [A feature's bundle](/cli/feature/assets#a-features-bundle) says: its version, integrity and nonce. The product's `base_template.html` renders the slot. A hook that draws something counts its feature as drawn in the page, for the page's [Content-Security-Policy](/framework/configuration#content-security-policy-per-page).

{% raw %}
```html
{% for hook in get_template_hooks("layout.scripts") %}
    {{ hook() | safe }}
{% endfor %}
```
{% endraw %}

---

## The page script

Every page of every shell loads a small script the framework serves, `splent-ui.js`, in the `layout.scripts` slot. It gives your templates a few behaviours through `data-` attributes, and your own scripts a `SPLENT` object. You add nothing to use it.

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

`data-confirm` on a form asks before the form is sent. On a link, or a button outside a form, it asks before the link is followed or the button pressed. Put it on one submit button instead of the form to ask only for that button.

The question opens in Bootstrap's modal when the page has Bootstrap, and in the browser's `<dialog>` otherwise, in the page's language.

| Attribute | Means |
|-----------|-------|
| `data-confirm` | The question |
| `data-confirm-title` | Its title, "Are you sure?" by default |
| `data-confirm-button` | The words of the button that goes ahead, "Confirm" by default |
| `data-confirm-tone="danger"` | Paints that button red |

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

`data-copy` copies its own value, and `data-copy-target` the value or text of the element with that id. The button says "Copied" for two seconds, or the words of `data-copied-label`, and a screen reader hears it too.

A button with an icon changes only its `[data-copy-label]` part, and one with a Bootstrap tooltip says it in the tooltip.

### Showing a password

```html
<input type="password" name="password" id="password" class="form-control" data-reveal>
```

`data-reveal` adds a button after the field that shows what was typed, and hides it again. Only the fields on the page when it loads get the button.

### Calling the site from a script

```js
const note = await SPLENT.json('/api/v2/notes', {
    method: 'POST',
    body: { title: 'Groceries' },
});
```

`SPLENT.json` sends the request and answers the body, already parsed. A failed answer throws an `Error` whose message is the server's own words, the `detail`, `message`, `error` or `title` of its body, or a general message in the page's language. The error also carries `status` and `body`.

```js
try {
    await SPLENT.json(`/notes/${noteId}/archive`, { method: 'POST' });
    SPLENT.notify('Archived');
} catch (error) {
    SPLENT.notify(error.message, 'danger');
}
```

`SPLENT.fetch(url, options)` is the same request without reading the answer, and returns the `Response`. Both add the page's CSRF token to every call to this site that is not a `GET`, `HEAD` or `OPTIONS`, send a plain object as JSON, ask for JSON and keep the session cookie.

### Showing a notice

```js
SPLENT.notify('Saved');
SPLENT.notify('The file is too large.', 'danger');
```

`SPLENT.notify(text, tone)` shows a notice in a corner of the page, which a screen reader reads too. The tone is `success`, the default, `danger`, `warning` or `info`. It goes after five seconds, ten for `danger`, or when closed.

### Marking a button at work

{% raw %}
```html
<button type="submit" class="btn btn-primary" data-busy="{{ _('Saving...') }}">{{ _('Save') }}</button>
```
{% endraw %}

While its form is sent, a submit button with `data-busy` is disabled and shows a spinner, with the words of `data-busy` when it has some. A form that `data-confirm` held back leaves it as it is. A page the browser brings back from its history has the button ready again.

From a script, call `SPLENT.busy(button, true)` and `SPLENT.busy(button, false)`.

---

## Summary of variables available in every template

| Variable | Type | Source |
|----------|------|--------|
| `SPLENT_APP` | `str` | Base context in `create_splent_app()` |
| `get_template_hooks(name)` | `function` | `JinjaManager` global. The callbacks of a slot, sorted by `order` |
| `render_template_hooks(name)` | `function` | `JinjaManager` global. The joined output of a slot as `Markup` |
| `get_assets(kind, shell="public")` | `function` | `JinjaManager` global. Resolved URLs of the `"css"` or `"js"` assets registered for that shell, ordered and deduplicated |
| `render_assets(kind, shell="public")` | `function` | `JinjaManager` global. The tags of those assets, with their type, integrity and nonce |
| `feature_script(feature, entry=None, defer=True)`, `feature_style(feature, entry=None)` | `function` | `JinjaManager` global. A feature's bundle drawn from its manifest, see [A feature's bundle](/cli/feature/assets#a-features-bundle) |
| `localized(raw, default="")` | `function` | `JinjaManager` global. A product-supplied string resolved against the active locale |
| `feature_setting(feature, key)`, `feature_settings(feature)` | `function` | `JinjaManager` global. Admin-editable settings, panel value first, then the environment |
| `has_endpoint(name)` | `function` | `JinjaManager` global. Whether an endpoint exists in this product |
| `has_role(*roles, endpoint=None)` | `function` | `JinjaManager` global. Whether the signed-in account is active and has one of `roles`, or an access policy for `endpoint` lets it in, as `role_required` would. See [Access control](/framework/access-control#hide-a-link) |
| `menu(section)`, `menu_sections()`, `user_menu()`, `user_menu_sections()` | `function` | `JinjaManager` global. The menu entries the account sees, see [Menus and shells](/framework/menus-and-shells) |
| `shell(name)` | `function` | `JinjaManager` global. The layout of the `"app"`, `"public"` or `"login"` shell, for `{% raw %}{% extends shell('app') %}{% endraw %}` |
| `csp_nonce()` | `function` | `JinjaManager` global. The request's Content-Security-Policy nonce |
| `value \| rich_text` | filter | `JinjaManager` filter. Stored HTML cut down to the [rich text allowlist](#stored-rich-text), as `Markup`, for element content only |
| `pager(page)` | `function` | `JinjaManager` global. The pagination under a list paged with `page_of`, see [Content helpers](/framework/content#paging-a-list) |
| `external_url_for(endpoint, **values)` | `function` | `JinjaManager` global. A link on the site's own address, for a mail or a document, see [The site](/framework/site#building-links-for-mails-and-documents) |
| `value \| summary(length=160)` | filter | `JinjaManager` filter. Plain text for a description, see [Content helpers](/framework/content#writing-a-summary) |
| `html_lang`, `current_locale`, `supported_locales` | `str`, `str`, `list` | `LocaleManager` context processor |
| Everything each feature's `inject_context_vars(app)` returns | varies | Feature context processors |
| Standard Flask globals | varies | `request`, `session`, `g`, `url_for`, `config`, ... |

---

## See also

- [Feature loading](/framework/feature-loading). When `inject_context_vars` is collected
- [Application initialization](/framework/application-initialization). Where `JinjaManager` is called
- [Theme system](/framework/theme-system). The public shell, its slots and its context
- [Extensibility](/foundations/extensibility). How refinement features extend and override base features
- [`feature:hooks`](/cli/feature/hooks). List the hooks a feature registers
- [`feature:hook:add`](/cli/feature/hook-add). Add a hook to a feature
- [`feature:hook:remove`](/cli/feature/hook-remove). Remove a hook from a feature
