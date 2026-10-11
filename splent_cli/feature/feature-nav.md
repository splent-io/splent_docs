---
layout: default
title: Navigation registry
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/nav
nav_order: 5
---

# Navigation registry
{: .no_toc }

A content feature adds one entry to the public main menu from its `init_feature(app)`, so the menu is composed from the installed features instead of written per product. Install a feature and its entry appears, remove it and re-derive the product and the entry goes.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 236" role="img" aria-labelledby="fnav-fig-title">
  <title id="fnav-fig-title">How the theme composes the main menu</title>
  <defs>
    <marker id="fnav-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FEATURES</text>
  <g font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)" text-anchor="middle">
    <rect x="20" y="40" width="140" height="40" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="90" y="64">projects</text>
    <rect x="20" y="90" width="140" height="40" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="90" y="114">team</text>
    <rect x="20" y="140" width="140" height="40" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="90" y="164">events</text>
  </g>
  <text x="20" y="204" font-size="11" fill="var(--fg-muted)">each calls register_nav_item</text>

  <path d="M 162 60 H 178 V 160 H 162 M 162 110 H 178" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <line x1="178" y1="110" x2="192" y2="110" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fnav-arrow)"/>

  <text x="196" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">THE THEME</text>
  <rect x="196" y="70" width="170" height="80" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="281" y="98" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Base menu</text>
  <text x="281" y="118" text-anchor="middle" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">get_nav_items()</text>
  <text x="281" y="136" text-anchor="middle" font-size="11" fill="var(--fg-muted)">sorted by order</text>
  <rect x="196" y="166" width="170" height="56" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="281" y="190" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Override</text>
  <text x="281" y="208" text-anchor="middle" font-size="11" fill="var(--fg-muted)">Menus editor, site_nav</text>

  <path d="M 368 110 H 386 V 120 H 398" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fnav-arrow)"/>
  <path d="M 368 194 H 386 V 134 H 398" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fnav-arrow)"/>
  <rect x="402" y="110" width="150" height="34" rx="17" fill="var(--brand)"/>
  <text x="477" y="132" text-anchor="middle" font-size="12.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="#ffffff">compose_nav()</text>
  <text x="477" y="168" text-anchor="middle" font-size="11" fill="var(--fg-muted)">drops removed features,</text>
  <text x="477" y="184" text-anchor="middle" font-size="11" fill="var(--fg-muted)">appends new ones</text>

  <line x1="554" y1="127" x2="584" y2="127" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fnav-arrow)"/>
  <rect x="588" y="86" width="152" height="82" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="664" y="122" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Main menu</text>
  <text x="664" y="142" text-anchor="middle" font-size="11" fill="var(--fg-muted)">on every render</text>
</svg>
<figcaption>The installed features make the base. The administrator's override reorders, hides, relabels and adds links on top of it, and never goes stale.</figcaption>
</figure>

---

## Registering an entry

Call `register_nav_item` from `splent_framework.nav.nav_registry` inside `init_feature(app)`.

```python
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.nav.nav_registry import register_nav_item

post_bp = create_blueprint(__name__)

def init_feature(app):
    register_nav_item(key="post", label="Blog", href="/blog", order=50)

def inject_context_vars(app):
    return {}
```

| Parameter | Required | Description |
|-----------|:--------:|-------------|
| `key`     | yes | Stable identifier, unique per feature, such as `"post"`. Deduplicates entries and matches them against the override. |
| `label`   | yes | Text in the menu, such as `"Blog"`. |
| `href`    | yes | Target URL or path, such as `"/blog"`. |
| `order`   | no  | Sort weight, lower first. Defaults to `100`. |
| `icon`    | no  | Icon identifier, for themes that render icons. Defaults to `None`. |
| `children` | no | A dropdown under the entry, as a list of `{"label", "href"}` dicts or a callable with no arguments that returns one. Defaults to `None`, a plain link. |

Registering the same `key` again replaces the entry. The entry is plain data, which the theme may reorder, relabel, hide or merge with custom links. To inject HTML into a layout slot instead, use a [template hook](/cli/feature/hooks).

### Dropdowns

An entry with children stays a link that works with the keyboard and without JavaScript. Its children open on hover, focus or the caret button, and follow it in the stacked mobile menu. A child with `"current": true` is highlighted.

A callable is resolved on every render with `resolve_children(item)`, so the dropdown can list content that changes at runtime. It never raises. Any iterable of entries works, and a lookup that fails (no database yet) or returns something else renders a plain link.

```python
def _nav_children():
    service = service_proxy("EditionsService")
    current = service.current()
    items = [{"label": current.name, "href": ..., "current": True}] if current else []
    return items + [{"label": e.name, "href": ...} for e in service.past(current)]

register_nav_item(key="editions", label="Editions", href="/editions", order=12,
                  children=_nav_children)
```

This is how `splent_feature_editions` lists every edition, the current one first, as soon as an administrator publishes it.

### Other functions

| Function | Returns or does |
|----------|-----------------|
| `get_nav_items()` | Every entry, sorted by `(order, label)`. The theme calls it when it renders |
| `resolve_children(item)` | The rendered sub-entries of an entry |
| `clear_nav_items()` | Empties the registry. `FeatureManager.register_features()` calls it before loading features, so the registry holds only this product's entries |

---

## How the theme composes the menu

The theme's `nav.py` runs `compose_nav()` on every render.

1. It starts from the base entries of `get_nav_items()`.
2. It loads the override JSON from the settings store, key `site_nav`.
3. It drops override entries whose feature is not installed.
4. It appends installed entries the override does not have yet.
5. It applies `_safe_href` to custom links.
6. It deduplicates by `key`.

| Level | When | What it controls |
|-------|------|------------------|
| **Derivation** | `product:derive` | Which features registered an entry, the base menu |
| **Runtime** | The admin **Menus** editor | Order, visibility and labels of the entries, and custom links |

The **Menus** editor of `splent_feature_theme`, at `/admin/menus`, lets an administrator reorder, hide and relabel entries and add custom links. It saves the override under `site_nav`, which layers on the base and never replaces it.

With no override and no registered entry, the theme renders the product's `app.config["SITE_NAV"]`, the `site.nav` list described in [Theme system](/framework/theme-system).

---

## See also

- [`hooks.py` and template hooks](/cli/feature/hooks). Inject HTML into layout slots
- [Feature settings](/cli/feature/settings). The same declare-then-compose pattern for admin settings
- [Feature loading](/framework/feature-loading). When `init_feature` runs and the registry is cleared
