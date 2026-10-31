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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

A feature adds its entry to the public main menu from `init_feature(app)`. The menu is built from the features the product installs, so nobody writes it per product. Install a feature and its entry appears, remove it and the entry goes.

```python
from splent_framework.nav.nav_registry import register_nav_item

def init_feature(app):
    register_nav_item(key="recipes", label="Recipes", href="/recipes", order=50)
```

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
    <text x="90" y="64">recipes</text>
    <rect x="20" y="90" width="140" height="40" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="90" y="114">shop</text>
    <rect x="20" y="140" width="140" height="40" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="90" y="164">collections</text>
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
  <text x="281" y="208" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the theme's own, if any</text>

  <path d="M 368 110 H 386 V 120 H 398" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fnav-arrow)"/>
  <path d="M 368 194 H 386 V 134 H 398" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fnav-arrow)"/>
  <rect x="402" y="110" width="150" height="34" rx="17" fill="var(--brand)"/>
  <text x="477" y="132" text-anchor="middle" font-size="12.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="#ffffff">the theme</text>
  <text x="477" y="168" text-anchor="middle" font-size="11" fill="var(--fg-muted)">drops removed features,</text>
  <text x="477" y="184" text-anchor="middle" font-size="11" fill="var(--fg-muted)">appends new ones</text>

  <line x1="554" y1="127" x2="584" y2="127" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fnav-arrow)"/>
  <rect x="588" y="86" width="152" height="82" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="664" y="122" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Main menu</text>
  <text x="664" y="142" text-anchor="middle" font-size="11" fill="var(--fg-muted)">on every render</text>
</svg>
<figcaption>The installed features make the base. The administrator's override reorders, hides, relabels and adds links on top of it, and never goes stale.</figcaption>
</figure>

{: .note }
> This is the menu of the public site. The sidebar and user menu of the signed-in shell have their own registry, see [Menus and shells](/framework/menus-and-shells).

---

## Ordering and nesting entries

```python
register_nav_item(
    key="help",
    label="Help",
    href="/help",
    order=20,
    children=[
        {"label": "FAQ", "href": "/help/faq"},
        {"label": "Contact", "href": "/help/contact"},
    ],
)
```

Lower `order` comes first, and ties sort by label. The default is `100`. Children open as a dropdown, and the entry stays a link that works without JavaScript. A child with `"current": True` is marked as current.

---

## Listing content that changes

```python
def _nav_children():
    service = service_proxy("CollectionsService")
    return [{"label": c.name, "href": f"/collections/{c.slug}"} for c in service.published()]

register_nav_item(key="collections", label="Collections", href="/collections",
                  order=12, children=_nav_children)
```

A function with no arguments runs on every render, so the dropdown follows what gets published. If it fails, or returns something that is not a list of entries, the entry renders as a plain link.

---

## How a theme uses it

The theme reads `get_nav_items()` on every render. A theme with a menu editor layers the administrator's changes on top, and the base always comes from the installed features, so the override never goes stale. For HTML in a layout slot, use a [template hook](/cli/feature/hooks).

---

## Reference

| Parameter | Required | Description |
|-----------|:--------:|-------------|
| `key` | yes | Stable identifier. Registering it again replaces the entry |
| `label` | yes | Text in the menu |
| `href` | yes | Target URL or path |
| `order` | no | Sort weight, lower first. `100` by default |
| `icon` | no | Feather icon name, for themes that draw icons |
| `children` | no | A list of `{"label", "href"}` dicts, or a function that returns one |

| Function in `splent_framework.nav.nav_registry` | Returns |
|------------------|---------|
| `get_nav_items()` | Every entry, sorted by `(order, label)` |
| `resolve_children(item)` | The entry's children as `{"label", "href", "current"}`. Never raises |
| `clear_nav_items()` | Empties the registry, as each app does before it loads its features |

Register from `init_feature`, never from a request handler.

---

## See also

- [Feature settings](/cli/feature/settings) uses the same pattern for admin settings.
- [Feature loading](/framework/feature-loading) explains when `init_feature` runs.
