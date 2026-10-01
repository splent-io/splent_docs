---
layout: default
title: Feature settings
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/settings
nav_order: 7
---

# Feature settings
{: .no_toc }

How a feature declares its admin-editable settings, so **every feature that
injects UI becomes configurable from the admin**, without writing a single
per-feature settings panel.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## What it is

Feature settings live in a framework module
(`splent_framework.settings.settings_schema`) that lets each feature declare a
**typed schema** of its admin-editable settings from inside its
`init_feature(app)`. The `settings` feature then renders **one** generic admin
panel for every declared schema and persists the values through
`SettingsService`. There is no per-feature panel code and no ad-hoc config
module. Declare the schema, get a panel plus typed reads.

This is the SPL way to make any feature that injects UI configurable. The slider
declares `scope`, `autoplay`, `interval`, `overlay`, and `caption_color` and
gets a settings panel for free; its `layout.hero` hook reads `get_config("slider")`
to decide *whether* to render (e.g. `scope=home` → homepage only) and *how* to
style the carousel.

---

## SPL rationale. Configurability is derived, not hand-built

In a Software Product Line the admin's configuration surface is a point of
**variability** resolved at **derivation time** from the set of installed
features.

- Install a feature that registers a schema → its panel appears under
  `/admin/settings`.
- Remove it and re-derive the product → its panel disappears.

Two products built from different feature selections expose different settings
panels *for free*, because the admin surface is exactly the union of the schemas
its installed features registered. Nobody writes (or maintains) a settings form
per feature, and nobody wires a config table by hand.

---

## The `register_settings` API

Import it from `splent_framework.settings.settings_schema` and call it inside
`init_feature(app)`. This is the slider's full schema.

```python
def init_feature(app):
    from splent_framework.settings.settings_schema import register_settings

    register_settings(
        "slider",
        "Slider",
        [
            {
                "key": "scope",
                "type": "select",
                "default": "home",
                "label": "Show on",
                "options": [("home", "Home page only"), ("all", "All pages")],
                "help": "Where the carousel appears.",
            },
            {"key": "autoplay", "type": "bool", "default": "1", "label": "Autoplay"},
            {"key": "interval", "type": "int", "default": "6", "label": "Interval (seconds)"},
            {
                "key": "overlay",
                "type": "bool",
                "default": "1",
                "label": "Shade the bottom half",
                "help": "Darkens the lower half so the white caption stays legible.",
            },
            {"key": "caption_color", "type": "color", "default": "#ffffff", "label": "Caption colour"},
        ],
        icon="image",
    )
```

| Parameter | Required | Description |
|-----------|:--------:|-------------|
| `feature` | yes | Stable key, e.g. `"slider"`. Also the panel URL segment and the setting-key namespace. |
| `title`   | yes | Human title shown in the panel and sidebar, e.g. `"Slider"`. |
| `fields`  | yes | List of field dicts (see below). |
| `icon`    | no  | Feather icon name for the sidebar entry. Defaults to `"sliders"`. |

### Field dicts

Each field is a dict `{key, type, default, label, help?, options?, env?}`.

| Field key | Required | Description |
|-----------|:--------:|-------------|
| `key`     | yes | Short field key, e.g. `"autoplay"`. Namespaced automatically (see below). |
| `type`    | yes | One of `bool`, `int`, `text`, `color`, `select`. |
| `default` | yes | Default value, used until the admin saves one. |
| `label`   | yes | Field label in the form. |
| `help`    | no  | Help text shown under the field. |
| `options` | for `select` | List of `(value, label)` pairs. |
| `env`     | no  | The environment variable (and `app.config` key) this field shadows. Defaults to `<FEATURE>_<KEY>` uppercased (`SLIDER_INTERVAL`). Set it when the variable is not named after the feature, e.g. the theme's `site_name` shadows `SITE_NAME`. Declare the same variable under `[tool.splent.config]` in the feature's `pyproject.toml`. |

### Field types

| Type     | Renders as | Stored / cast to |
|----------|------------|------------------|
| `bool`   | checkbox | `True` / `False` |
| `int`    | number input | `int` (falls back to the default, else `0`) |
| `text`   | text input | string |
| `color`  | colour picker | validated `#rgb` to `#rrggbbaa` hex string (else the default, else `#000000`) |
| `select` | dropdown from `options` | the chosen `value` string |

---

## Reading values (`get_config`)

A feature reads its current, typed settings with `get_config(feature)`. It
returns a dict keyed by the **short** field key (not the namespaced key), with
each value already cast to its type. Each value comes from the first of these
that has one:

1. the stored setting, what an administrator saved in the panel;
2. `app.config[<env key>]`, the variable the product set in its environment
   (see `env` above), so the panel starts from what the `.env` says;
3. the default declared in the schema.

`setting_value(feature, key)` returns one value resolved the same way, for a
template that would otherwise read `config.SOMETHING` and miss what the panel
changed.

```python
from splent_framework.settings.settings_schema import get_config

cfg = get_config("slider")
# {"scope": "home", "autoplay": True, "interval": 6,
#  "overlay": True, "caption_color": "#ffffff"}
```

The slider's `layout.hero` hook uses exactly this to stay scope-aware (it bails
out unless `cfg["scope"] == "all"` or the request is the homepage) and passes
`cfg` straight into the carousel template for styling. No per-feature config
module is involved.

`get_config` reads through `SettingsService`; if the service is somehow
unavailable it still returns the declared defaults, so a feature is never left
without a usable config.

---

## Key namespacing

Setting keys are namespaced as `<feature>_<field>` automatically, so two
features can both have an `interval` field without colliding. The slider's
`interval` is stored under `slider_interval` in `SettingsService`; you only ever
use the short `"interval"` key in your schema and when reading `get_config`. The
namespacing is the framework's concern, not yours.

---

## The generic admin panel

The `settings` feature renders the whole admin surface from the registered
schemas. There is **no per-feature panel code**.

- `/admin/settings`. Lists every configurable feature (each declared schema),
  using its `title` and `icon`.
- `/admin/settings/<feature>`. An auto-generated form for one feature, built
  from its `fields`. Submitting it persists the namespaced values through
  `SettingsService`.

Companion functions on the schema module.

- `get_schemas()`. All declared schemas, sorted by title (used to render the
  list page).
- `get_schema(feature)`. One schema (used to render its form).
- `clear_settings_schemas()`. Empties the registry.

Like the nav and asset registries, the schema registry is **cleared per app** at
feature-load, so `/admin/settings` only lists the features actually installed in
this product.

---

## See also

- [Asset registry](/cli/feature/assets). Declare CSS/JS files and have the shell compose them
- [Navigation registry](/cli/feature/nav). The same declare-then-compose pattern for the main menu
- [`hooks.py` & template hooks](/cli/feature/hooks). Inject HTML into layout slots (config read with `get_config` decides what to render)
