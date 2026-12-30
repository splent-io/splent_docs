---
layout: default
title: Feature settings
parent: Foundations
permalink: /foundations/feature-settings
nav_order: 12
---

# Feature settings
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A feature declares the settings it reads, with their defaults, in its own `pyproject.toml`. Your product writes only the ones it decides differently.

```toml
# splent_feature_notes/pyproject.toml

[tool.splent.config]
# Notes listed on each page.
NOTES_PAGE_SIZE = 20
```

```toml
# my_product/pyproject.toml

[tool.splent.config]
NOTES_PAGE_SIZE = 50
```

Your product now lists fifty notes a page. Every other product of the line keeps twenty.

## How a value reaches your app
{: #from-declaration-to-value }

<figure class="splent-figure">
<svg viewBox="0 0 760 214" role="img" aria-labelledby="fs-fig-title">
  <title id="fs-fig-title">Where the value of a feature setting comes from</title>
  <defs>
    <marker id="fs-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">DECLARED</text>
  <text x="290" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">MERGED</text>
  <text x="520" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">READ, IF EDITABLE</text>

  <rect x="20" y="40" width="220" height="68" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="62" font-size="11" letter-spacing="1" fill="var(--fg-muted)">FEATURE</text>
  <text x="36" y="80" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">[tool.splent.config]</text>
  <text x="36" y="98" font-size="12" fill="var(--fg-muted)">every setting and its default</text>

  <rect x="20" y="128" width="220" height="68" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="36" y="150" font-size="11" letter-spacing="1" fill="var(--fg-muted)">PRODUCT</text>
  <text x="36" y="168" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">[tool.splent.config]</text>
  <text x="36" y="186" font-size="12" fill="var(--fg-muted)">only what it decides</text>

  <path d="M 242 74 C 266 74, 266 112, 286 112" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fs-arrow)"/>
  <path d="M 242 162 C 266 162, 266 124, 286 124" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fs-arrow)"/>

  <rect x="290" y="70" width="190" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="385" y="98" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">The environment</text>
  <text x="385" y="120" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">app.config</text>
  <text x="385" y="142" text-anchor="middle" font-size="11" fill="var(--fg-muted)">written by product:env</text>
  <text x="385" y="157" text-anchor="middle" font-size="11" fill="var(--fg-muted)">and product:build</text>

  <line x1="482" y1="118" x2="516" y2="118" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fs-arrow)"/>

  <rect x="520" y="40" width="220" height="156" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="542" cy="70" r="10" fill="var(--brand)"/>
  <text x="542" y="74" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">1</text>
  <text x="560" y="68" font-size="13" font-weight="600" fill="var(--fg-strong)">Stored in the panel</text>
  <text x="560" y="84" font-size="11" fill="var(--fg-muted)">typed after the app started</text>
  <circle cx="542" cy="118" r="10" fill="var(--brand)"/>
  <text x="542" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">2</text>
  <text x="560" y="116" font-size="13" font-weight="600" fill="var(--fg-strong)">app.config</text>
  <text x="560" y="132" font-size="11" fill="var(--fg-muted)">set before the app started</text>
  <circle cx="542" cy="166" r="10" fill="var(--brand)"/>
  <text x="542" y="170" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">3</text>
  <text x="560" y="164" font-size="13" font-weight="600" fill="var(--fg-strong)">Schema default</text>
  <text x="560" y="180" font-size="11" fill="var(--fg-muted)">nobody decided</text>
</svg>
</figure>

`product:env --merge` writes the declared values into your `docker/.env`, and `product:build` writes the same ones into `deploy/.env.example`.

### Which value wins
{: #precedence }

Weakest first.

| Source | Owned by |
|--------|----------|
| Feature `docker/.env.example` | The feature, for settings next to its compose file |
| Feature `[tool.splent.config]` | The feature |
| Product `[tool.splent.config]` | The product |
| Product `.env.<env>.example` | The deployment |

When two features declare the same key, the one that [requires](/foundations/feature-anatomy/contract) the other wins within each layer. With no requirement between them, the later one in your product does. The tests of your product and of [`spl:test`](/cli/spl/test) run on the winning value. Your product's env template has the last word. See [Merge flow](/foundations/sources-of-truth/env-files#merge-flow).

### How values look in the environment
{: #types }

An env file has no types, so every value becomes a string.

| TOML | In the environment |
|------|--------------------|
| `20`, `true` | `20`, `true` |
| `["Draft", "Review"]` | `Draft,Review` |

A table, or a list item with a comma, stops the merge. A `list` or `map` the feature types in its [schema](#typed-parameters) travels as JSON instead.

A key ending in `_HOST_PORT` gets your product's [port offset](/foundations/port-offset).

---

## Declaring a setting in a feature
{: #a-feature-declares }

```toml
# splent_feature_notes/pyproject.toml

[tool.splent.config]
# The word the notes are served under.
NOTES_PATH = "notes"
# What the empty editor says. Empty means the feature's own default.
NOTES_PLACEHOLDER = ""
```

The value is the default. Declare a key even when its default is empty, and keep the block in step with the feature's `config.py`. A value of `"<SET>"` means only the deployment can supply it.

The comment right above a key is its help. [`marketplace:index`](/cli/marketplace/index) copies it to the marketplace, so keep it touching the key.

---

## Deciding a value in your product
{: #a-product-decides }

```toml
# my_product/pyproject.toml

[tool.splent.config]
NOTES_PLACEHOLDER = "es:Escribe una nota|en:Write a note"
NOTES_PAGE_SIZE = 50
```

Write only what differs from the defaults.

The jobs a feature runs on a schedule are decided the same way, in `[tool.splent.schedule]`, by the job's id. You can give another time, another timeout, or `off`. See [Scheduled jobs](/framework/schedule#changing-a-job-in-your-product).

### Checking what your product decided
{: #checking-what-a-product-decided }

```bash
splent product:env --merge --dev
```

```
  declared 19 default(s) from feature pyprojects
  product  9 value(s) this product decides
  ports    adjusted 1 feature port(s) (+281)
  merged   4 feature .env file(s) into product .env
```

For the keys a feature types in its schema, [`product:params`](/cli/product/params) shows each value and the layer that decided it, without building the app.

### What stays in the env file

Secrets, hostnames, ports, paths tied to a volume, and anything that differs between machines. `pyproject.toml` is committed, and `docker/.env` is not.

A path that is also the mount target of a production volume stays in `.env.prod.example`, next to the volume it must match.

---

## Typing a setting
{: #typed-parameters }

Add a sibling table, `[tool.splent.config_schema]`, to say what a value may be. A wrong value then stops the app with a clear message.

```toml
# splent_feature_notes/pyproject.toml

[tool.splent.config]
NOTES_PUBLIC_INDEX = true
NOTES_MAX_ATTACHMENT_SIZE = "100M"

[tool.splent.config_schema]
NOTES_PUBLIC_INDEX = { type = "bool", bind = "runtime", label = "Public index" }
NOTES_MAX_ATTACHMENT_SIZE = { type = "size", bind = "deploy" }
```

The framework checks the values at boot, and [`product:validate`](/cli/product/validate#phase-6-parameters), [`product:env`](/cli/product/env), [`product:build`](/cli/product/build) and [`feature:release`](/cli/feature/release#parameters) check them too. The [reference](#schema-reference) lists every field and type.

### What the app does at boot
{: #at-boot }

Right after a feature's `inject_config`, the framework writes each typed key to `app.config`. Weakest first, it takes

1. the default,
2. a value a feature that loaded earlier set in its `inject_config` or `init_feature`,
3. your product's `[tool.splent.config]`, else its `config.py`,
4. the environment, unless that only repeats what `product:env --merge` copied.

A value the type refuses stops the start, and so does a `required` key nobody sets.

```
splent_feature_notes cannot start with these values:
  - NOTES_MAX_ATTACHMENT_SIZE: the environment: expected a size (100M, 1G or a number of bytes), got '20Q'
```

A `runtime` key only logs, since an administrator can still fix it in the panel. `product:config` marks `drift` when the environment changed a `derivation` key.

### Reading a parameter
{: #reading-a-parameter }

```python
from splent_framework.params import param

if param("notes", "NOTES_PUBLIC_INDEX"):
    ...
```

```jinja
{% raw %}{% if param('notes', 'NOTES_PUBLIC_INDEX') %}…{% endif %}{% endraw %}
```

The first argument is the feature's short name or its package name. You get the typed value, and for a `runtime` key whatever valid value an administrator stored. A key the feature does not declare raises `LookupError`. `app.config` holds the same value, without the panel.

### Keeping a secret
{: #secrets }

A key with `type = "secret"` is a credential, whatever its name. Its default is empty, and it cannot be bound at `runtime`. A product that writes one in `[tool.splent.config]` fails `product:validate` and does not start, so set it in the deployment's `.env`. [`product:config`](/cli/product/config#secrets) masks it.

### Letting a value select features
{: #in-the-feature-model }

A value can require other features. A shop that sells subscriptions needs billing, for example. Mark such a setting with `uvl = true`, and give the model nodes without a package that stand for its values.

```uvl
shop {org 'splent-io', package 'splent_feature_shop'}
    mandatory
        shop_sells {param 'SHOP_SELLS'}
            alternative
                sells_items {value 'items'}
                sells_subscriptions {value 'subscriptions'}

constraints
    sells_subscriptions => billing
```

Nodes are matched by their `param` and `value` attributes, never by name. A node with `param` and no `value` holds the choices of an `enum` or a `list`.

| Type | Write it as | Its node stands for |
|------|-------------|---------------------|
| `enum` | An `alternative` with a node per choice | One choice |
| `list` | An `or` or `optional` group | One item, or a non-empty list when it has no `choices` |
| `bool` | An `optional` child | `true` |
| `int`, `size` | An `Integer` child | The number, a size in megabytes |

[`product:validate`](/cli/product/validate#phase-1-configuration), `product:derive` and `product:build` select the nodes your values select before solving. [`product:missing`](/cli/product/missing) and [`product:configure`](/cli/product/configure) tell you which value to set instead of offering such a node as a feature.

Rules can compare numbers.

```uvl
features
    shop
        mandatory
            Integer shop_max_items {param 'SHOP_MAX_ITEMS'}
            Integer shop_page_size {param 'SHOP_PAGE_SIZE'}

constraints
    shop_max_items >= shop_page_size
```

A size without limit is not compared.

### Publishing the model with the feature
{: #feature-model }

Put the nodes of your settings in `feature.uvl`, at the root of the repository, and every line gets them from you.

```uvl
features
    shop {org 'splent-io', package 'splent_feature_shop'}
        mandatory
            Integer shop_max_items {param 'SHOP_MAX_ITEMS'}
```

The tree starts at the feature, and the name of every node starts with it. It names no other feature. [`feature:contract`](/cli/feature/contract) and [`feature:release`](/cli/feature/release) check it.

[`spl:release`](/cli/spl/release#models) copies the model of the version it takes into the line.

### Asking the server in front
{: #server-in-front }

nginx cuts a request that is too large or takes too long. Your feature says what it needs, and never which server gives it.

```python
from splent_framework.front import guarded_form, long_request

@notes_bp.route("/notes/<int:note_id>/export")
@long_request
def export(note_id):
    ...

@notes_bp.route("/notes/join", methods=["GET", "POST"])
@guarded_form
def join():
    ...
```

```toml
[tool.splent.config_schema]
NOTES_MAX_ATTACHMENT_SIZE = { type = "size", bind = "deploy", front = "request_size" }
```

| You write | What you get |
|-----------|--------------|
| `@long_request` on a view | The server waits minutes for it, not seconds |
| `@guarded_form` on a view | The server slows down a client that insists |
| `front = "request_size"` on a size | The server accepts a request that large |

[`feature:contract`](/cli/feature/contract) writes the addresses of the marked views in the contract. [`product:env`](/cli/product/env) and [`product:build`](/cli/product/build) add up what every feature of the product asks, and [`product:params`](/cli/product/params#worked-out) shows who asked for what.

The feature that runs the server receives the answers in the settings it declares with the matching word.

| `front` | Type | Filled with |
|---------|------|-------------|
| `request_limit` | `size` | The largest `request_size`, plus 1 MB for the form around it |
| `long_request` | `list` | The paths of the views marked `@long_request` |
| `guarded_form` | `list` | The paths of the views marked `@guarded_form` |

Set one of them in your product to decide it yourself. A limit under what a feature accepts is refused, and paths you write are added to the ones found.

### Changing a schema
{: #changing-a-schema }

These changes can break a product that sets the parameter.

- Removing the key, or making it required.
- Changing its type or items.
- Narrowing its choices or range.
- Adding or changing a pattern.

[`feature:release`](/cli/feature/release#parameters) refuses such a release unless it bumps the major version, or the minor below 1.0.0. Adding a key, widening a range and adding choices are safe.

---

## Making a setting editable in the admin
{: #editable-from-the-admin }

Register a schema in `init_feature`, and the feature that provides the settings panel renders a form for it.

```python
from splent_framework.settings.settings_schema import register_settings

register_settings("notes", "Notes", [
    {"key": "placeholder", "env": "NOTES_PLACEHOLDER", "type": "text",
     "default": "", "label": "Placeholder", "help": "What the empty editor says."},
], icon="folder")
```

`env` names the variable the field shadows. Left out, it is `<FEATURE>_<KEY>` in capitals. If the feature already types its settings, leave the fields out. `register_settings("notes", "Notes", icon="folder")` builds one field per `bind = "runtime"` parameter.

{: .warning }
> Never put a credential in a form. Leave out too a URL segment, a path, a port, or anything read while the app starts, since a new value would change nothing until a restart.

### Which value the panel shows
{: #which-value-wins }

Strongest first.

| Source | When it was decided |
|--------|---------------------|
| The stored setting | Somebody typed it into the panel |
| `app.config` | The product set it before the app started |
| The schema default | Nobody decided |

A field saved unchanged is stored empty, meaning "follow the environment".

### Reading it back
{: #reading-it-back }

```python
from splent_framework.settings.settings_schema import setting_value, get_config

setting_value("notes", "placeholder")   # one field
get_config("notes")                     # the whole schema, typed
```

```jinja
{% raw %}{{ feature_setting('notes', 'placeholder') }}{% endraw %}
```

{: .warning }
> `config.NOTES_PLACEHOLDER` in a template reads the environment alone, so it misses what an administrator typed.

---

## Advanced

### Adding a schema to a feature that already has settings
{: #adding-a-schema-to-a-feature }

The boot overwrites `app.config` after `inject_config`, so work out derived values (such as `MAX_CONTENT_LENGTH` from `NOTES_MAX_ATTACHMENT_SIZE`) in `init_feature`. Every typed key is in `app.config`, so `config.get("KEY", "both")` gets the declared default, not `"both"`. Values arrive as the product wrote them, so normalise them where you read them, or refuse them with a `pattern`.

A key whose unset value means something no default can say goes in the schema alone, and `app.config` holds None until someone sets it.

### Values a feature's own editor stores

`param()` also reads a `runtime` value a feature's own editor stored through `SettingsService` under the key in small letters (`SHOP_NAME` as `shop_name`). The panel stores under `<feature>_<field>`.

{: .note }
> In a built image, the schema comes from [`splent.contracts.json`](/cli/product/build#splentcontractsjson).

---

## Reference
{: #schema-reference }

### Fields
{: #fields }

| Field | Means |
|-------|-------|
| `type` | Required. One of the [types](#schema-types) |
| `default` | Left out, the key's value in `[tool.splent.config]` |
| `choices` | The words an `enum` may be, or the items a `list` may hold |
| `min`, `max` | The range of an `int`, `float` or `size` (`max = "1G"`) |
| `pattern` | A regular expression a string, or each string of a list, must match whole |
| `required` | `true` when a value must be supplied. It has no default then |
| `bind` | When the value is decided. See [Bind](#bind) |
| `items` | A `list`'s items or a `map`'s values, `str` (default), `int`, `float`, `bool` or `url` |
| `uvl` | `true` when the value [selects features](#in-the-feature-model) |
| `front` | What the setting has to do with the [server in front](#server-in-front) |
| `label`, `help` | What the settings panel shows |

An unknown field or type, `choices` on an `int`, or a default the type refuses stops the boot and fails `product:validate`, naming the key.

### Types
{: #schema-types }

| Type | A value |
|------|---------|
| `bool` | `true`, `false`. The environment also takes `yes`, `on`, `1` and their opposites |
| `int`, `float` | A number |
| `str` | Any string |
| `text` | A string a reader sees, may be [per language](/framework/i18n) (`es:Hola\|en:Hello`) |
| `enum` | One of `choices` |
| `list` | A list. The environment writes it comma separated or as a JSON array |
| `map` | A table. The environment writes it as a JSON object |
| `url` | `http` or `https` with a host, or a path from `/` |
| `template` | A path under `templates/`, without `..`. `product:validate` checks it exists |
| `endpoint` | `blueprint.view` |
| `size` | `100M`, `1G`, `524288`. `0`, `none` or `unlimited` mean no limit |
| `secret` | A credential. See [Keeping a secret](#secrets) |

In the panel a `bool` is a switch, an `int` a number, an `enum` a select and the rest a line of text. Lists and maps get no field.

### Bind
{: #bind }

| `bind` | Decided by | When the environment changes it |
|--------|-----------|---------------------------------|
| `derivation` (default) | The product, in `[tool.splent.config]` | Accepted, and marked as drift |
| `deploy` (default of a `secret`) | The deployment, in its `.env` | Normal |
| `runtime` | An administrator, in the settings panel | Normal, and the panel wins |
