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

A feature declares a typed schema of its admin-editable settings from `init_feature(app)`, and the feature that provides the settings panel renders one generic form for every schema. The feature then reads typed values with `get_config`, with no panel or config module of its own.
{: .fs-4 .fw-300 }

The admin surface follows the features. Install a feature that registers a schema and its form appears in the panel, remove it and re-derive the product and the form goes. Two products with different features get different panels, and nobody writes a settings form per feature.

---

## Declaring a schema

Call `register_settings` from `splent_framework.settings.settings_schema` inside `init_feature(app)`. This is the full schema of a gallery's carousel.

```python
def init_feature(app):
    from splent_framework.settings.settings_schema import register_settings

    register_settings(
        "gallery",
        "Gallery",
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
| `feature` | yes | Stable key, such as `"gallery"`. Also the panel's URL segment and the prefix of its setting keys. |
| `title`   | yes | Title in the panel and the sidebar, such as `"Gallery"`. |
| `fields`  | yes | A list of field dicts. |
| `icon`    | no  | Feather icon name for the sidebar entry. Defaults to `"sliders"`. |

### Fields

| Field key | Required | Description |
|-----------|:--------:|-------------|
| `key`     | yes | Short key, such as `"autoplay"`. Stored as `<feature>_<key>`, so `interval` in two features never collides. You only use the short key. |
| `type`    | yes | `bool`, `int`, `text`, `color` or `select`. |
| `default` | yes | Used until an administrator saves a value. |
| `label`   | yes | Label in the form. |
| `help`    | no  | Help text under the field. |
| `options` | for `select` | A list of `(value, label)` pairs. |
| `env`     | no  | The environment variable, and `app.config` key, the field shadows. Defaults to `<FEATURE>_<KEY>` in uppercase (`GALLERY_INTERVAL`). Set it when the variable is named otherwise, as a field `site_title` that shadows `SITE_TITLE` does. Declare the same variable under `[tool.splent.config]` in the feature's `pyproject.toml`. |

| Type     | Renders as | Read as |
|----------|------------|---------|
| `bool`   | checkbox | `True` or `False` |
| `int`    | number input | `int`, else the default, else `0` |
| `text`   | text input | string |
| `color`  | colour picker | a `#rgb` to `#rrggbbaa` hex string, else the default, else `#000000` |
| `select` | dropdown from `options` | the chosen `value` |

---

## Reading values

`get_config(feature)` returns a dict keyed by the short field keys, each value cast to its type. Each value comes from the first of these that has one.

1. The stored setting, what an administrator saved in the panel.
2. `app.config[<env key>]`, what the product's environment sets (see `env` above).
3. The schema's default.

```python
from splent_framework.settings.settings_schema import get_config

cfg = get_config("gallery")
# {"scope": "home", "autoplay": True, "interval": 6,
#  "overlay": True, "caption_color": "#ffffff"}
```

The gallery's `layout.hero` hook renders only when `cfg["scope"] == "all"` or the request is the home page, and passes `cfg` to the carousel template for its styling.

`setting_value(feature, key)` returns one value resolved the same way, for a template that would otherwise read `config.SOMETHING` and miss what the panel changed. When `SettingsService` is unavailable, `get_config` returns the declared defaults.

---

## The admin panel

The panel belongs to the feature that provides `SettingsService`, the service the framework reads the stored values through. It lists every feature with a schema, by `title` and `icon`, and builds a form from each one's `fields`, reading the registry with these functions.

| Function | Returns or does |
|----------|-----------------|
| `get_schemas()` | Every schema, sorted by title |
| `get_schema(feature)` | One schema |
| `clear_settings_schemas()` | Empties the registry |

The registry is cleared for each app when features load, as the [navigation registry](/cli/feature/nav) is, so the panel lists only the features installed in this product.

---

## See also

- [Asset registry](/cli/feature/assets). Declare CSS and JS files and let the shell compose them
- [Navigation registry](/cli/feature/nav). The same pattern for the main menu
- [`hooks.py` and template hooks](/cli/feature/hooks). Inject HTML into layout slots, deciding what to render with `get_config`
