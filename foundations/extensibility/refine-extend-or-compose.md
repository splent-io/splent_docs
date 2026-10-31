---
layout: default
title: Refine, extend or compose
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/refine-extend-or-compose
nav_order: 0
---

# Refine, extend or compose
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

Your feature can change another feature in three ways. Compose works through what the other feature already offers, extend adds data or URLs to it, and refine replaces part of it. Pick the first that works, since each step down ties your feature closer to the other and leaves less room for a third.

```python
# hooks.py of your feature, composing with shop
from splent_framework.hooks.template_hooks import register_template_hook

register_template_hook("shop.detail.before_meta", collection_badge)
```

This fills a slot the base opens. It needs no declaration, and any number of features can do the same.

---

## Choosing one
{: #the-rule }

<figure class="splent-figure">
<svg viewBox="0 0 760 580" role="img" aria-labelledby="rec-fig1-title rec-fig1-desc">
  <title id="rec-fig1-title">Compose first, extend when you need the base's data, refine last</title>
  <desc id="rec-fig1-desc">Three questions in order. If the feature can work through the base's slots, services and signals, compose. If it needs a column on the base's model or a route on its blueprint, extend. If the base could open a slot instead, open it and compose. Only otherwise refine, replacing a template, service or hook.</desc>
  <defs>
    <marker id="rec-arrow-1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="16" width="380" height="40" rx="20" fill="var(--brand)"/>
  <text x="210" y="41" text-anchor="middle" font-size="14" font-weight="600" fill="#ffffff">Your feature has to change another feature</text>

  <line x1="210" y1="56" x2="210" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rec-arrow-1)"/>

  <rect x="20" y="84" width="380" height="72" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.5"/>
  <text x="210" y="114" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Can it work through what the base offers?</text>
  <text x="210" y="136" text-anchor="middle" font-size="12" fill="var(--fg-muted)">its hook slots, its services, its signals</text>

  <line x1="400" y1="120" x2="458" y2="120" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rec-arrow-1)"/>
  <text x="428" y="111" text-anchor="middle" font-size="12" font-weight="600" fill="var(--fg)">Yes</text>

  <rect x="460" y="68" width="270" height="104" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="595" y="90" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">no refinement</text>
  <text x="595" y="118" text-anchor="middle" font-size="22" font-weight="700" fill="var(--fg-strong)">Compose</text>
  <text x="595" y="140" text-anchor="middle" font-size="12" fill="var(--fg-muted)">Fills the base's slots, calls its</text>
  <text x="595" y="156" text-anchor="middle" font-size="12" fill="var(--fg-muted)">services. Any number can coexist.</text>

  <line x1="210" y1="156" x2="210" y2="212" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rec-arrow-1)"/>
  <text x="222" y="189" font-size="12" font-weight="600" fill="var(--fg)">No</text>

  <rect x="20" y="214" width="380" height="72" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.5"/>
  <text x="210" y="244" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Does it need the base's own data or URLs?</text>
  <text x="210" y="266" text-anchor="middle" font-size="12" fill="var(--fg-muted)">a column on its model, a route on its blueprint</text>

  <line x1="400" y1="250" x2="458" y2="250" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rec-arrow-1)"/>
  <text x="428" y="241" text-anchor="middle" font-size="12" font-weight="600" fill="var(--fg)">Yes</text>

  <rect x="460" y="198" width="270" height="104" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="595" y="220" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">refines + extends</text>
  <text x="595" y="248" text-anchor="middle" font-size="22" font-weight="700" fill="var(--fg-strong)">Extend</text>
  <text x="595" y="270" text-anchor="middle" font-size="12" fill="var(--fg-muted)">Adds a mixin or routes to the base.</text>
  <text x="595" y="286" text-anchor="middle" font-size="12" fill="var(--fg-muted)">Names must not clash.</text>

  <line x1="210" y1="286" x2="210" y2="342" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rec-arrow-1)"/>
  <text x="222" y="319" font-size="12" font-weight="600" fill="var(--fg)">No</text>

  <rect x="20" y="344" width="380" height="72" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.5"/>
  <text x="210" y="374" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Could the base open a slot for it instead?</text>
  <text x="210" y="396" text-anchor="middle" font-size="12" fill="var(--fg-muted)">a hook slot or a setting, as shop does for collections</text>

  <line x1="400" y1="380" x2="458" y2="380" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rec-arrow-1)"/>
  <text x="428" y="371" text-anchor="middle" font-size="12" font-weight="600" fill="var(--fg)">Yes</text>

  <rect x="460" y="344" width="270" height="72" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.7" stroke-dasharray="5 4"/>
  <text x="595" y="374" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Open the slot in the base</text>
  <text x="595" y="396" text-anchor="middle" font-size="12" fill="var(--fg-muted)">then compose</text>

  <path d="M 730 380 H 748 V 120 H 732" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rec-arrow-1)"/>

  <line x1="210" y1="416" x2="210" y2="454" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rec-arrow-1)"/>
  <text x="222" y="440" font-size="12" font-weight="600" fill="var(--fg)">No</text>

  <rect x="20" y="456" width="380" height="104" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="210" y="478" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">refines + overrides</text>
  <text x="210" y="506" text-anchor="middle" font-size="22" font-weight="700" fill="var(--fg-strong)">Refine</text>
  <text x="210" y="528" text-anchor="middle" font-size="12" fill="var(--fg-muted)">Replaces a template, service or hook of the base.</text>
  <text x="210" y="544" text-anchor="middle" font-size="12" fill="var(--fg-muted)">One refiner per target, so keep it rare.</text>
</svg>
<figcaption>Ask the three questions in order and stop at the first yes. A feature may land on more than one box, as <code>collections</code> composes and extends at once.</figcaption>
</figure>

| Outcome | Declared in | What it may do | Several at once |
|---------|-------------|----------------|-----------------|
| **Compose** | Only the UVL dependency (`b => a`) | Fill the base's slots, call its services, listen to its signals, link to its routes | Yes, without limit |
| **Extend** | `refines` and `extends` | Add columns and methods to a base model, add routes to its blueprint | Yes, if no two add the same name or URL |
| **Refine** | `refines` and `overrides` | Replace a template, a service or the base's callbacks in a slot | No, one refiner per target |

Extend and refine both make your feature a refiner of the base, declared in `[tool.splent.refinement]`. A refiner loads after its base and is checked against the base's [extension points](/foundations/extensibility/extension-points).

---

## Composing with a feature
{: #compose }

Composition is the default. Your feature keeps its own models, routes and templates, and reaches the other one only through what it publishes.

- **Hook slots.** Register a callback with `register_template_hook`. Hooks add up. See [Template hooks](/foundations/extensibility/template-hooks).
- **Services.** `service_proxy("ShopService")` gives you the base's service, refined or not.
- **Signals.** `connect_signal` reacts to what the base emits, without the base knowing who listens.
- **Registries.** A base keeps a registry module and your feature fills it from `init_feature`.

```python
import importlib

def init_feature(app):
    try:
        slots = importlib.import_module("splent_io.splent_feature_reports.slots")
    except ImportError:
        return  # no reports in this product
    slots.register_kpi("notes", _l("Notes"), count, home=True)
```

Wrap the import in `try` when the other feature is optional. The contract then lists it under `features_optional`, and the model needs no constraint between the two.

---

## Extending a feature
{: #extend }

Extend when the base's records must carry something new, or its blueprint must answer a new URL.

```toml
[tool.splent.refinement]
refines = "splent_feature_shop"

[tool.splent.refinement.extends]
models = [{ target = "Item", mixin = "ItemCollectionMixin" }]
```

`extends.models` injects a mixin's columns and methods into a base model, and your feature owns their migration. `extends.routes` adds routes to the base's blueprint. See [Refinement](/foundations/extensibility/refinement#extend-model).

Several refiners can extend one base, as long as no two add the same attribute or URL, and none reuses a name the base model defines. A method marked `@typing.override` is the only exception.

---

## Refining a feature
{: #refine }

Refine only when something the base does has to be replaced, and the base cannot offer a slot or a setting instead.

- `overrides.templates` replaces a template with your copy.
- `overrides.services` replaces a service with a class merged from yours and the base's.
- `overrides.hooks` swaps the base's own callbacks in a slot for yours.

An override is exclusive. Two refiners claiming the same target collide, so keep it in one of them, or declare them incompatible with a UVL constraint such as `!(collections & sales)`.

{: .warning }
> A template override costs upkeep. Your copy must follow every change the base makes, and it hides every slot the base opens there. Ask the base for a slot first. A slot serves every later feature, and an override serves only yours.

---

## Keeping refinement shallow
{: #keep-refinement-shallow }

- **One level.** A refiner refines a base that refines nothing. Chains are refused at boot, by `product:validate` and by the `feature:refine` wizard.
- **Few targets.** Declare only what you replace. Each override is a claim no other refiner can make.
- **Additive first.** A column, a route or a filled slot leaves room for the next feature.

The same rules run in [`feature:refine`](/cli/feature/refine), in [`product:validate`](/cli/product/validate) and at boot. [Validation](/foundations/extensibility/validation#collisions-between-refiners) lists them.

---

## A full example
{: #worked-example-of-shop-and-collections }

`collections` groups the items of a shop into collections. Asked in order, the three questions sort it out.

1. **Can it work through what `shop` offers?** Its own model, archive and admin screens need nothing from `shop`, so they compose. So does what it shows on the shop pages, through the slots `shop` opens.
2. **Does it need the data of `shop`?** Yes. An item must know its collection, so `collections` extends `Item` with `collection_id`.
3. **Could `shop` open slots instead of being overridden?** Yes, so nothing is overridden.

| Page of `shop` | Slot | What `collections` puts there |
|----------------|------|-------------------------------|
| `shop/list.html` | `shop.list.title`, `shop.list.hero`, `shop.list.content` | A featured collection, or nothing so `shop` renders its own page |
| `shop/detail.html` | `shop.detail.before_meta` | The item's collection |
| `shop/admin/list.html` | `shop.admin.list.actions`, `shop.admin.list.item_meta` | Buttons to its screens, and each item's collection |
| `shop/admin/form.html` | `shop.admin.form.fields` | The collection selector |

`collections` claims no template of `shop`, so another feature can use the same slots, and a change to the shop templates needs nothing from `collections`.

---

## See also

- [Refinement](/foundations/extensibility/refinement), declaring and writing a refiner
- [Template hooks](/foundations/extensibility/template-hooks), slots and hook replacement
- [Validation](/foundations/extensibility/validation), the rules and where they run
