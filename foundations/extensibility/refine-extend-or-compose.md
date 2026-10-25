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

There are three ways for your feature to change what another feature shows or does. Compose works through what the other feature already offers, extend adds data or URLs to it, and refine replaces part of it. Pick the first that works, because each step down the list ties your feature closer to the other and leaves less room for a third feature to do the same.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## The rule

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
  <text x="210" y="396" text-anchor="middle" font-size="12" fill="var(--fg-muted)">a hook slot or a setting, as events does for editions</text>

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
<figcaption>Ask the three questions in order and stop at the first yes. A feature may land on more than one box, as <code>editions</code> composes and extends at once.</figcaption>
</figure>

The three outcomes differ in what they ask of the base and in how many features can do the same thing at once.

| Outcome | Declared in | What it may do | Several features at once |
|---------|-------------|----------------|--------------------------|
| **Compose** | Nothing beyond the UVL dependency (`b => a`) | Fill the base's hook slots, call its services with `service_proxy`, listen to its signals, link to its routes | Yes, without limit |
| **Extend** | `[tool.splent.refinement]` with `refines` and `extends` | Add columns, relationships and methods to a model of the base, add routes to its blueprint | Yes, as long as no two of them add the same attribute or URL |
| **Refine** | `[tool.splent.refinement]` with `refines` and `overrides` | Replace a template, a service or the base's callbacks in a hook slot | No, one refiner per target |

Extend and refine both make your feature a **refiner** of the base. A refiner loads after its base, its declaration is checked against the base's [extension points](/foundations/extensibility/extension-points), and a refiner cannot be refined in turn. Compose leaves your feature an ordinary feature.

---

## Compose

Composition is the default. Your feature has its own models, routes and templates, and reaches the other feature only through what that feature already publishes.

- **Hook slots.** The base renders `get_template_hooks("events.detail.before_meta")` or `render_template_hooks("events.list.hero")`, and your feature registers a callback with `register_template_hook`. Hooks are additive, so any number of features can fill one slot. See [Template hooks](/foundations/extensibility/template-hooks).
- **Services.** `service_proxy("EventsService")` gives you the base's service, refined or not. Wrap the call in `try` when the other feature is optional, and the contract lists it under `features_optional`.
- **Signals.** `connect_signal` reacts to what the base emits without the base knowing who listens.
- **Registries.** The base keeps a registry in a module of its own and reads it while serving, and your feature fills it from its `init_feature`. explore's search narrows and orders by what `facets.register_facet` and `register_sort` hold, statistics' dashboard shows what `slots.register_kpi`, `register_top`, `register_section` and `register_export` hold, and in uvlhub uvl, factlabel and rating fill them, so neither base names an artifact type. Import the registry by name inside a `try` that tolerates its absence, and check for the function a release added, so your feature works with the base, without it, and with an older release of it:

  ```python
  def init_feature(app):
      try:
          slots = importlib.import_module("splent_io.splent_feature_statistics.slots")
      except ImportError:
          return  # no statistics in this product
      slots.register_kpi("feature_models", _l("Feature models"), count, home=True)
  ```

  The contract lists the base under `features_optional`, and the model needs no constraint between the two: a registry is a module, filled whichever feature loads first.

  The same goes for what an account's owner takes away. auth's `account_data.register_account_exporter(key, fn)` adds `fn(user)` to the JSON file My account hands its owner at `/account/export`, under `key`; profile adds `profile` this way, and a feature that keeps something of the person adds its own part without auth knowing it.

- **Declarations read as data.** A view can say what it is without importing whoever reads it. apidocs builds the product's OpenAPI 3.1 document from the url_map and from an `openapi` attribute on each view, an operation as a plain dict (`api_search.openapi = {"tags": ["Search"], ...}`), so a feature documents its API whether or not the product installs apidocs.

Composition needs no refinement section and cannot collide with another feature that composes the same base. `events` filling `home.section` on the `public` homepage is composition, and so is everything `editions` adds to the events pages.

---

## Extend

Extend when your feature needs the base's own records to carry something new, or the base's blueprint to answer a new URL.

- `extends.models` names a model of the base and a mixin from your feature. The framework injects the mixin's columns, relationships and methods into the model, and your feature owns the migration of those columns. See [Refinement](/foundations/extensibility/refinement#extend-model).
- `extends.routes` names a module of your feature that adds routes to the base's blueprint.

Extensions are additive, so several refiners can extend one base. What they add must not clash.

- Two refiners may not add an attribute of the same name to the same model, nor two columns that map to the same table column.
- A refiner may not reuse the name of something the base model defines. The only exception is a method (or property, classmethod or staticmethod) marked with `@typing.override`, meant to replace the base's method. A column or relationship of the base can never be replaced.
- A route may not repeat a URL the base or another refiner already serves for the same HTTP method.

`editions` extends `Event` with a nullable `edition_id`, and `edition_staff` extends the same model with `created_by`. Both coexist because the names differ.

---

## Refine

Refine only when something the base does has to be **replaced**, and the base cannot offer a slot or a setting for the change.

- `overrides.templates` replaces a template of the base with your copy.
- `overrides.services` replaces a service with a class merged from yours and the base's.
- `overrides.hooks` takes the base's own callbacks out of a slot and puts yours in their place. Callbacks other features put there stay.

An override is exclusive. A template path or a service name has one replacement for the whole product, and a hook slot has one replacement among the refiners of the same base. Two refiners claiming the same target collide. Keep the override in one of them, or tell the SPL that they never go together with a UVL constraint such as `!(editions & seasons)`.

A template override also costs upkeep. Your copy must follow every change the base makes to its template, and it hides every slot the base opens there. That is why the third question asks whether the base could open a slot instead. A slot is a small change to the base that every later feature can use, while an override serves only yours.

---

## Keep refinement shallow

- **One level.** A refiner refines a base that refines nothing. If you need to change a refiner, refine its base instead, or move the change into the refiner itself. Chains of refiners are refused at boot, by `product:validate` and by the `feature:refine` wizard.
- **Few targets.** Declare only what you replace. Every declared override is a claim that no other refiner of the product can make.
- **Additive first.** A mixin column, a route or a filled slot leaves room for the next feature. A replaced template, service or hook does not.

---

## How SPLENT keeps it safe

The same rules run in [`feature:refine`](/cli/feature/refine) while you configure a refiner, in [`product:validate`](/cli/product/validate) before boot, and at boot, from the shared module `splent_framework.refinement.conflicts`. A collision makes the wizard refuse the target, fails validation, and stops the app from starting. [Validation](/foundations/extensibility/validation#collisions-between-refiners) lists the rules and their messages.

---

## Worked example of events and editions

`editions` turns a recurring event into editions, each with its own programme. Asked in order, the three questions sort out what it does.

1. **Can it work through what `events` offers?** Its own `Edition` model, public archive and admin screens need nothing from `events`, so they are composition. So is what it shows on the events pages, once `events` opens slots there.
2. **Does it need the data of `events`?** Yes. An event has to know its edition, so `editions` extends `Event` with `edition_id` through `EventEditionMixin`.
3. **Could `events` open slots instead of being overridden?** Yes. `events` opens seven slots on `events/list.html`, `events/detail.html`, `events/admin/list.html` and `events/admin/form.html`, and `editions` fills them from its `hooks.py`.

| Page of `events` | Slot | What `editions` puts there |
|------------------|------|----------------------------|
| `events/list.html` | `events.list.title`, `events.list.hero`, `events.list.content` | With a current edition, the page title, the hero and the programme day by day. Without one it returns nothing and `events` renders its own page |
| `events/detail.html` | `events.detail.before_meta` (called with the event) | The edition the event belongs to |
| `events/admin/list.html` | `events.admin.list.actions` | Buttons to the editions screens |
| `events/admin/list.html` | `events.admin.list.event_meta` (called with each event) | The edition of each event as a badge |
| `events/admin/form.html` | `events.admin.form.fields` (called with the event, `None` on create) | The edition selector |

Its refinement section holds only the extension.

```toml
[tool.splent.refinement]
refines = "splent_feature_events"

[tool.splent.refinement.extends]
models = [{ target = "Event", mixin = "EventEditionMixin" }]
```

`editions` claims no template of `events`, so another feature can add to the same pages through the same slots, and a change to the events templates needs nothing from `editions`.

---

## See also

- [Template hooks](/foundations/extensibility/template-hooks). Slots, fallback slots and hook replacement
- [Refinement](/foundations/extensibility/refinement). Declaring and writing a refiner
- [Extension points](/foundations/extensibility/extension-points). What a base lets refiners touch
- [Validation](/foundations/extensibility/validation). The rules and where they run
- [`feature:refine`](/cli/feature/refine). The wizard that writes a refinement
