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

A feature declares the stylesheets and scripts it ships, and the public shell renders every declared asset, deduplicated and in a fixed order. The page's CSS and JS are composed from the installed features, with no `<link>` or `<script>` tag written into a hook or a template.
{: .fs-4 .fw-300 }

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

## How it works

- A feature ships the file under its blueprint's `assets/` folder, which the blueprint's asset route serves, and registers it from `init_feature(app)`.
- The registry, `splent_framework.assets.asset_registry`, keeps every registration of the app and hands the theme the URLs in order.
- The set of assets follows the set of installed features, so there is no product-level list of stylesheets to keep.

## A feature's bundle

The registry is for what every page of a shell loads. A bundle a feature builds with [`feature:compile`](/cli/feature/compile) is drawn by the template that needs it, with `feature_script` and `feature_style`, which read the `assets/meta/manifest.json` the build wrote:

```html
{% raw %}{{ feature_style('notes') }}
{{ feature_script('notes') }}
{{ feature_script('notes', 'editor') }}{% endraw %}
```

```html
<script nonce="…">/* window.SPLENT.ready */</script>
<script src="/uploads/dist/uploads.bundle.js?v=3f1c…" defer integrity="sha384-…" nonce="…" data-splent-feature="uploads"></script>
<script src="/notes/dist/notes.bundle.js?v=9a07…" defer integrity="sha384-…" nonce="…" data-splent-feature="notes"></script>
```

| What it draws | |
|---|---|
| The entry | The one named after the feature, or the only one, unless the second argument names it. An entry the build does not have fails the render |
| The URL | `?v=` the start of the file's sha256, the same on every replica and every install of one wheel, which the static cache keeps for a year |
| `integrity` | The file's sha384, only from a production build |
| `nonce` | The request's, `csp_nonce()` |
| How it loads | `defer` for a classic entry, `type="module"` for a module; `feature_script(feature, entry, defer=False)` keeps a blocking script for a page whose inline code calls the bundle while it parses |
| The providers first | The bundles of the features its manifest consumes from (`splent.consumes`), once per response, so a provider runs before its consumers. An entry already drawn in the response draws nothing |
| `window.SPLENT.ready(feature)` | A promise that settles once every bundle of that feature drawn on the page has run, for code that cannot wait in document order: `SPLENT.ready("uploads").then(…)`. Drawn once, before the first script |

`feature_style` draws the stylesheet the entry's build wrote, `assets/dist/<entry>.css`, with its version, integrity and nonce. A feature the product does not have draws nothing, so a template can name an optional one. A feature without a manifest (a legacy build) gets the tag it had: `<feature>/dist/<entry>.bundle.js` with `?v=<mtime>` and no integrity. Every feature drawn this way counts as drawn in the page, for its [Content-Security-Policy](/framework/configuration#content-security-policy-per-page).

The asset route serves `js/`, `css/`, `dist/` and `vendor/` only. `assets/meta`, the manifest, the licences and the SBOM of what the bundle ships, is never served, and neither is a source map, a `package.json` or a bundler's config wherever it is. A library the bundle imports from npm lives in the feature's `frontend/node_modules`, outside the package, and reaches the browser only inside the bundle: `assets/vendor` is for a file that is not an npm package.

## `register_asset`

A gallery that ships `gallery.css` and `gallery.js` registers them like this.

```python
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.services.service_locator import register_service

from splent_io.splent_feature_gallery.services import GalleryService

gallery_bp = create_blueprint(__name__)

def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    register_service(app, "GalleryService", GalleryService)
    register_asset("css", "gallery.assets", order=100, subfolder="css", filename="gallery.css")
    register_asset("js", "gallery.assets", order=100, subfolder="js", filename="gallery.js")
```

| Parameter  | Required | Description |
|------------|:--------:|-------------|
| `kind`     | yes | `"css"` or `"js"`. |
| `endpoint` | yes | The blueprint's asset route, for instance `"gallery.assets"`. |
| `order`    | no  | Load order, lower first. Defaults to `100`. See [Order](#order). |
| `shell`    | no  | Keyword only. The shell that loads it, `"public"` (the default), `"app"` or `"both"`. See [Assets per shell](/framework/menus-and-shells#assets-per-shell). |
| `scope`    | no  | Keyword only. `"global"` (the default), every page of its shell, or `"blueprint"`, only the pages the endpoint's blueprint serves: a library whose stylesheet styles global class names belongs only on the pages of the feature that uses it. |
| `type`     | no  | Keyword only. `"classic"` or `"module"`, for a script. Unset, a bundle takes it from its feature's manifest, and anything else is classic. |
| `integrity` | no | Keyword only. The `sha384-…` the browser checks the file against. Unset, a bundle of a production build takes it from its feature's manifest. |
| `**params` | no  | `url_for` parameters for the asset route, such as `subfolder="css"` and `filename="gallery.css"`. |

A registration is idempotent. The registry keys it by `(kind, endpoint, params)`, so registering the same asset twice emits one tag. The first registration keeps its order, and registering the asset again for the other shell makes it serve both.

Two companion functions exist, and you rarely call them yourself.

- `get_assets(kind, shell="public")` returns the URLs of one kind registered for that shell and those registered for `"both"`, deduplicated and ordered by `(order, endpoint)`, and of their blueprint's pages for a `"blueprint"` one. Each is the plain string it always was, with `.type` and `.integrity`. A bundle of `subfolder="dist"` carries `?v=` its content hash from its feature's manifest. `shell` is keyword only and takes `"public"` or `"app"`, the shell rendering the page. Each carries a `?v=<file mtime>` suffix, so an edited stylesheet is fetched again. `url_for` already adds that suffix to every asset URL, and the registry leaves such a URL as it is. A versioned asset is cached by the browser for a year (see [Versioned assets](/framework/configuration#versioned-assets)). `url_for` runs when it is called, so call it from a template, inside a request. An asset whose route cannot be resolved is skipped without an error. It is a Jinja global, and the theme uses it.
- `render_assets(kind, shell="public")` writes their tags, with what each needs: a stylesheet's `<link>`, a script deferred or of type module, the integrity of a production bundle and the request's nonce. A shell writes `{% raw %}{{ render_assets('js', shell='app') }}{% endraw %}` instead of looping over `get_assets`.
- `clear_assets()` empties the registry. The framework calls it per app (see [Cleared per app](#cleared-per-app)).

## Order

`order` decides the cascade.

| Layer | `order` | Loads |
|-------|:-------:|------|
| Theme base | about 0 | first, lowest priority |
| Features | about 100 | in the middle |
| Skins | about 200 | last, highest priority |

A skin registers its stylesheet, `skin_<name>.css` (for instance `skin_ocean.css`), with `order=200`, so it loads after every feature's CSS and can override it. Features keep the default `100`.

## In the theme

The public shell, the `public_base.html` a theme ships, renders the CSS in the `<head>`.

```html
{% raw %}{% for href in get_assets('css') %}<link rel="stylesheet" href="{{ href }}">{% endfor %}{% endraw %}
```

The JS goes just before `</body>`, deferred.

```html
{% raw %}{% for src in get_assets('js') %}<script defer src="{{ src }}"></script>{% endfor %}{% endraw %}
```

## Cleared per app

The framework's `FeatureManager` calls `clear_assets()` in `register_features()`, before it loads a product's features, as it does for the navigation registry. The registry holds only the assets of this product's installed features, so a product emits only the CSS and JS it uses.

---

## See also

- [Navigation registry](/cli/feature/nav). The same pattern for the main menu
- [Admin-configurable settings](/cli/feature/settings). Declare a feature's settings and get an admin panel
- [`hooks.py` and template hooks](/cli/feature/hooks). Inject HTML into layout slots
