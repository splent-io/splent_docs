---
layout: default
title: Asset registry
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/assets
nav_order: 6
---

# Asset registry
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

A feature declares the stylesheets and scripts every page needs, and the shell draws them, deduplicated and in a fixed order. You write no `<link>` or `<script>` tag by hand. A bundle only some pages need is drawn by the template, with `feature_script`.

```python
def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    register_asset("css", "gallery.assets", subfolder="css", filename="gallery.css")
```

<figure class="splent-figure">
<svg viewBox="0 0 760 236" role="img" aria-labelledby="fass-fig-title">
  <title id="fass-fig-title">Features register assets, the registry orders them, the shell renders them</title>
  <defs>
    <marker id="fass-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">INIT_FEATURE REGISTERS</text>
  <text x="290" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">REGISTRY</text>
  <text x="530" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">THE SHELL RENDERS</text>

  <rect x="20" y="40" width="230" height="52" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="36" y="71" font-size="13" font-weight="600" fill="var(--fg-strong)">Theme base</text>
  <text x="236" y="71" text-anchor="end" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">order=0</text>
  <rect x="20" y="104" width="230" height="52" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="36" y="135" font-size="13" font-weight="600" fill="var(--fg-strong)">Each feature</text>
  <text x="236" y="135" text-anchor="end" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">order=100</text>
  <rect x="20" y="168" width="230" height="52" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="36" y="199" font-size="13" font-weight="600" fill="var(--fg-strong)">Skin</text>
  <text x="236" y="199" text-anchor="end" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">order=200</text>

  <line x1="252" y1="66" x2="286" y2="66" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fass-arrow)"/>
  <line x1="252" y1="130" x2="286" y2="130" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fass-arrow)"/>
  <line x1="252" y1="194" x2="286" y2="194" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fass-arrow)"/>

  <rect x="290" y="40" width="200" height="180" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="390" y="68" text-anchor="middle" font-size="12.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">asset_registry</text>
  <text x="390" y="110" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Sorted</text>
  <text x="390" y="128" text-anchor="middle" font-size="12" fill="var(--fg-muted)">by order, then endpoint</text>
  <text x="390" y="168" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Deduplicated</text>
  <text x="390" y="186" text-anchor="middle" font-size="12" fill="var(--fg-muted)">by kind, endpoint, params</text>

  <line x1="492" y1="82" x2="526" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fass-arrow)"/>
  <line x1="492" y1="178" x2="526" y2="178" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fass-arrow)"/>

  <rect x="530" y="40" width="210" height="84" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="635" y="76" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">get_assets('css')</text>
  <text x="635" y="98" text-anchor="middle" font-size="12" fill="var(--fg-muted)">a &lt;link&gt; each, in &lt;head&gt;</text>
  <rect x="530" y="136" width="210" height="84" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="635" y="172" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">get_assets('js')</text>
  <text x="635" y="194" text-anchor="middle" font-size="12" fill="var(--fg-muted)">deferred, before &lt;/body&gt;</text>
</svg>
<figcaption>Install a feature that registers an asset and its tag appears. Remove it and derive again, and the tag is gone.</figcaption>
</figure>

---

## Drawing a feature's bundle in a template
{: #a-features-bundle }

```html
{% raw %}{{ feature_style('notes') }}
{{ feature_script('notes') }}{% endraw %}
```

```html
<script nonce="…">/* window.SPLENT.ready */</script>
<script src="/notes/dist/notes.bundle.js?v=9a07…" defer integrity="sha384-…" nonce="…" data-splent-feature="notes"></script>
```

Both read the manifest [`feature:compile`](/cli/feature/compile) wrote. The URL carries `?v=` the file's content hash, so browsers cache it for a year. A production build adds `integrity`, every tag gets the request's `nonce`, and a module gets `type="module"` instead of `defer`.

A feature the product does not have draws nothing, so a template can name an optional one. An entry drawn twice in one response is drawn once.

```html
{% raw %}{{ feature_script('notes', 'editor') }}
{{ feature_script('notes', defer=False) }}{% endraw %}
```

The second argument picks the entry. Without it, you get the one named after the feature, or the only one. `defer=False` keeps a blocking script, for inline code that calls the bundle while the page parses.

When the bundle consumes another feature's API (`splent.consumes`), the provider's bundle is drawn first. Code that cannot wait in document order uses `SPLENT.ready("uploads").then(...)`, which settles once that feature's bundles have run.

---

## Registering an asset for every page
{: #register_asset }

```python
register_asset("css", "gallery.assets", order=100, subfolder="css", filename="gallery.css")
register_asset("js", "gallery.assets", order=100, subfolder="js", filename="gallery.js")
```

Ship the file under the feature's `assets/` folder and register it from `init_feature(app)`. Registering the same asset twice draws one tag.

```python
register_asset("css", "gallery.assets", shell="app", subfolder="css", filename="gallery-admin.css")
register_asset("css", "gallery.assets", scope="blueprint", subfolder="css", filename="lightbox.css")
```

`shell` picks the public site (`"public"`, the default), the signed-in application (`"app"`) or `"both"`, see [Assets per shell](/framework/menus-and-shells#assets-per-shell). `scope="blueprint"` loads the asset only on the feature's own pages, for a library whose CSS styles global class names.

---

## Ordering the cascade
{: #order }

| Layer | `order` |
|-------|:-------:|
| Theme base | about 0, loads first |
| Features | 100, the default |
| Skins | about 200, loads last and wins |

A shell draws the registered tags with `{% raw %}{{ render_assets('css') }}{% endraw %}`, sorted by `(order, endpoint)`.

---

## Reference

### `register_asset`

| Parameter | Required | Description |
|-----------|:--------:|-------------|
| `kind` | yes | `"css"` or `"js"` |
| `endpoint` | yes | The blueprint's asset route, such as `"gallery.assets"` |
| `order` | no | Load order, lower first. `100` by default |
| `shell` | no | Keyword only. `"public"` (default), `"app"` or `"both"` |
| `scope` | no | Keyword only. `"global"` (default) or `"blueprint"` |
| `type` | no | Keyword only. `"classic"` or `"module"`. A bundle takes it from its manifest |
| `integrity` | no | Keyword only. The `sha384-…` to check. A production bundle takes it from its manifest |
| `**params` | no | `url_for` parameters, such as `subfolder` and `filename` |

A wrong `shell`, `scope` or `type` raises `ValueError` when the app starts.

### Functions

| Function | Returns |
|----------|---------|
| `feature_script(feature, entry=None, *, defer=True)` | The `<script>` tags of an entry, providers first |
| `feature_style(feature, entry=None)` | The `<link>` tags of the CSS the entry's build wrote |
| `get_assets(kind, *, shell="public")` | The registered URLs, ordered, deduplicated, each with `.type` and `.integrity` |
| `render_assets(kind, *, shell="public")` | The tags of `get_assets` |
| `clear_assets()` | Empties the registry, as each app does before it loads its features |

The first four are template globals. Every URL carries `?v=`, the content hash of a bundle or the file's modification time. A route that cannot be resolved is skipped.

{: .note }
> The asset route serves only `js/`, `css/`, `dist/` and `vendor/`. `assets/meta`, source maps and `package.json` never are. `assets/vendor` is for files that are no npm package.

{: .note }
> A legacy feature without a manifest gets `<feature>/dist/<entry>.bundle.js` from `feature_script`, without integrity. `feature_style` draws nothing for it, its CSS lives in `assets/css`.

---

## See also

- [Navigation registry](/cli/feature/nav) uses the same pattern for the main menu.
- [Feature settings](/cli/feature/settings) declares settings an administrator can change.
- [Template hooks](/cli/feature/hooks) inject HTML into layout slots.
