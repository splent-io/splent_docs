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

A feature declares its stylesheets and scripts in `init_feature`, and the shell draws the tags. You write no `<link>` or `<script>` by hand.

| The asset is for | Use |
|------------------|-----|
| Every page | [`register_asset`](#register_asset) in `init_feature(app)` |
| Some pages | [`feature_script` and `feature_style`](#a-features-bundle) in the template |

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

Both read the manifest [`feature:compile`](/cli/feature/compile) wrote. Every tag gets the request's `nonce`, a production build adds `integrity`, and a module gets `type="module"` instead of `defer`. `?v=` is the file's content hash, so browsers cache it for a year.

```html
{% raw %}{{ feature_script('notes', 'editor') }}
{{ feature_script('notes', defer=False) }}{% endraw %}
```

The second argument picks the entry. Without it, you get the one named after the feature, or the only one. `defer=False` keeps a blocking script, for inline code that calls the bundle while the page parses.

- A feature the product does not have draws nothing, so a template can name an optional one.
- An entry drawn twice in one response appears once.
- When the bundle consumes another feature's API (`splent.consumes`), the provider's bundle is drawn first. Code that cannot wait in document order uses `SPLENT.ready("uploads").then(...)`, which settles once that feature's bundles have run.

---

## Registering an asset for every page
{: #register_asset }

Ship the file under the feature's `assets/` folder and register it from `init_feature(app)`. Registering the same asset twice draws one tag.

```python
register_asset("js", "gallery.assets", subfolder="js", filename="gallery.js")
register_asset("css", "gallery.assets", shell="app", subfolder="css", filename="gallery-admin.css")
register_asset("css", "gallery.assets", scope="blueprint", subfolder="css", filename="lightbox.css")
```

| Parameter | Required | Description |
|-----------|:--------:|-------------|
| `kind` | yes | `"css"` or `"js"` |
| `endpoint` | yes | The blueprint's asset route, such as `"gallery.assets"` |
| `order` | no | Load order, lower first. `100` by default |
| `shell` | no | Keyword only. `"public"` (the public site, default), `"app"` (the signed-in application) or `"both"`. See [Assets per shell](/framework/menus-and-shells#assets-per-shell) |
| `scope` | no | Keyword only. `"global"` (default), or `"blueprint"` to load it only on the feature's own pages, for a library whose CSS styles global class names |
| `type` | no | Keyword only. `"classic"` or `"module"`. A bundle takes it from its manifest |
| `integrity` | no | Keyword only. The `sha384-…` to check. A production bundle takes it from its manifest |
| `**params` | no | `url_for` parameters, such as `subfolder` and `filename` |

A wrong `shell`, `scope` or `type` raises `ValueError` when the app starts.

### Order
{: #order }

Tags are sorted by `(order, endpoint)`.

| Layer | `order` |
|-------|:-------:|
| Theme base | about 0, loads first |
| Features | 100, the default |
| Skins | about 200, loads last and wins |

---

## Functions

The first four are template globals. A shell draws the registered tags with `{% raw %}{{ render_assets('css') }}{% endraw %}`.

| Function | Returns |
|----------|---------|
| `feature_script(feature, entry=None, *, defer=True)` | The `<script>` tags of an entry, providers first |
| `feature_style(feature, entry=None)` | The `<link>` tags of the CSS the entry's build wrote |
| `get_assets(kind, *, shell="public")` | The registered URLs, ordered, deduplicated, each with `.type` and `.integrity` |
| `render_assets(kind, *, shell="public")` | The tags of `get_assets` |
| `clear_assets()` | Empties the registry, as each app does before it loads its features |

- The asset route serves only `js/`, `css/`, `dist/` and `vendor/`. `assets/meta`, source maps and `package.json` are never served. `assets/vendor` is for files that are no npm package.
- Every URL carries `?v=`, the content hash of a bundle or the modification time of any other file.
- A route that cannot be resolved is skipped.
- For a legacy feature without a manifest, `feature_script` draws `<feature>/dist/<entry>.bundle.js` without integrity, and `feature_style` draws nothing. Its CSS lives in `assets/css`.
