---
layout: default
title: Feature settings
parent: Foundations
permalink: /foundations/feature-settings
nav_order: 12
---

# Feature settings
{: .no_toc }

A feature declares the variables it reads, with their defaults, in its own `pyproject.toml`. A product declares only the ones it decides differently. Neither writes them into a `.env`, so the product's env file stays about infrastructure and a feature without a container still has a place for its defaults.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## From declaration to value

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
<figcaption>The merge turns declarations into the environment. A setting the admin panel can edit is then read in the order on the right.</figcaption>
</figure>

---

## A feature declares

```toml
# splent_feature_search/pyproject.toml

[tool.splent.config]
# The word the search is served under.
SEARCH_PATH = "search"
# Candidates taken from each source, per source rather than in total.
SEARCH_LIMIT = 20
# Whether the header carries a search box.
SEARCH_NAV = true
# What the empty box invites a reader to do. Empty means the feature's own
# translated default.
SEARCH_PLACEHOLDER = ""
```

- The value is the default, so the block is also the list of what the feature reads. Keep it in step with `config.py`, or the setting behaves differently depending on whether the merge has run.
- Declare a variable even when its default is empty. It tells a reader the setting exists.
- The comment right above a key documents it. [`marketplace:index`](/cli/marketplace/index) copies each key into the feature's index entry with its default and that comment as help, and the marketplace shows them on the feature's page. Write it for someone deciding whether to change the value, and keep it touching the key, since a blank line in between leaves the key without help.
- A value of `"<SET>"` means only the deployment can supply it, and the index marks the setting as required. With a [schema](#typed-parameters), `required = true` says it, and `"<SET>"` only means "no default".
- What a value may be (a bool, a size, one of a few words) goes in the sibling table `[tool.splent.config_schema]`, see [Typed parameters](#typed-parameters).

---

## A product decides

```toml
# egc_wiki/pyproject.toml

[tool.splent.config]
SITE_NAME = "egc.us.es"
SEARCH_PLACEHOLDER = "es:Buscar en esta wiki|en:Search this wiki"
AUTH_LOGIN_LAYOUT = "public_base.html"
COURSES_NAME_PREFIX = "EGC"
```

Only the differences. A product that agrees with a default says nothing, so its file reads as a statement of what it decided.

---

## Precedence

Weakest first.

| Source | Owned by |
|--------|----------|
| Feature `docker/.env.example` | The feature, for settings next to its compose file |
| Feature `[tool.splent.config]` | The feature |
| Product `[tool.splent.config]` | The product |
| Product `.env.<env>.example` | The deployment |

- A feature that states a default in both of its files is saying it twice. The `pyproject.toml` wins.
- When two features declare the same key, the one declared later wins within each layer, and any feature's `[tool.splent.config]` beats every feature's `docker/.env.example`.
- The product's env file is the last word. `product:env --merge` rebuilds `.env` from `.env.<env>.example` on every run, so that template is where a deployment forces a value whatever any `pyproject.toml` says.

`product:env --merge` (writing `docker/.env`) and `product:build` (writing `deploy/.env.example`) share these rules, so a deploy template never disagrees with development. See [Merge flow](/foundations/sources-of-truth/env-files#merge-flow).

---

## Types

An env file has no types, so values become strings.

| TOML | Reaches the environment as |
|------|----------------------------|
| `"cursos"` | `cursos` |
| `20` | `20` |
| `true` | `true` |
| `false` | `false` |
| `["Teoría", "Prácticas"]` | `Teoría,Prácticas` |

`true` and `false` are the words every SPLENT `config.py` parses (`splent_feature_mail` from v1.4.4).

A table, a list of tables and a list item with a comma stop the merge, since no environment variable can carry them. A key the feature declares as a `list` or a `map` in its [schema](#typed-parameters) is carried as JSON instead (`["a, b", "c"]`, `{"upload": 10}`), which the framework reads back typed.

---

## Ports

A key ending in `_HOST_PORT` gets the product's [port offset](/foundations/port-offset), as it would from a `.env.example`.

---

## Checking what a product decided

```bash
splent product:env --merge --dev
```

```
  product  resolved __PRODUCT__ in 1 variable(s) → egc_wiki
  declared 19 default(s) from feature pyprojects
  product  9 value(s) this product decides
  ports    adjusted 1 feature port(s) (+281)
```

A product that decides forty things about its features has usually copied defaults it agrees with.

For the keys a feature declares in its schema, [`product:params`](/cli/product/params) shows the value each one resolves to and whether the default, the product or the environment decided it, without building the app.

---

## Typed parameters
{: #typed-parameters }

`[tool.splent.config]` says what a feature reads and what it falls back to, not what a value may be. A product that wrote `MEDIA_MAX_UPLOAD_SIZE = "20Q"` found out from a feature that quietly kept its default. A feature declares the type and the limits of each key in a sibling table, and the values stay where they were.

```toml
# splent_feature_media/pyproject.toml

[tool.splent.config]
MEDIA_PUBLIC_GALLERY = true
MEDIA_MAX_UPLOAD_SIZE = "100M"

[tool.splent.config_schema]
MEDIA_PUBLIC_GALLERY = { type = "bool", bind = "runtime", label = "Public gallery" }
MEDIA_MAX_UPLOAD_SIZE = { type = "size", bind = "deploy" }
```

The table is read without building the app, by the framework at boot and by the CLI in [`product:validate`](/cli/product/validate#phase-6-parameters), [`product:env`](/cli/product/env), [`product:build`](/cli/product/build) and [`feature:release`](/cli/feature/release#parameters). It needs splent_framework 1.22.0 and splent_cli 1.39.0. An older framework ignores the table, and a feature without one behaves exactly as before.

### Fields

| Field | Means |
|-------|-------|
| `type` | Required. One of the types below |
| `default` | The value when nobody decides one. Left out, it is the key's value in `[tool.splent.config]` |
| `choices` | The words an `enum` may be, or the items a `list` may hold |
| `min`, `max` | The range of an `int`, a `float` or a `size` (`max = "1G"`) |
| `pattern` | A regular expression a string, or each item of a list of strings, must match whole. An empty string is not held to it |
| `required` | `true` when a value has to be supplied. It has no default then, and `"<SET>"` in `[tool.splent.config]` reads as none |
| `bind` | When the value is decided: `derivation` (the default), `deploy` (the default of a `secret`) or `runtime` |
| `items` | What the items of a `list` or the values of a `map` are: `str` (the default), `int`, `float`, `bool` or `url` |
| `uvl` | `true` for a `bool`, an `enum` or a `list` whose value constrains other features, so the SPL's model reflects it, see [In the feature model](#in-the-feature-model). A `list` without `choices` takes it since splent_framework 1.27 |
| `label`, `help` | What the settings panel shows |

A field the table does not know, a type that does not exist, `choices` on an `int` or a default the type refuses stops the boot and fails `product:validate`, naming the key.

### Types

| Type | A value | Read from the environment |
|------|---------|---------------------------|
| `bool` | `true`, `false` | `true`, `yes`, `on`, `1` and their opposites, in any case |
| `int`, `float` | A number, never a bool | The number written out |
| `str` | Any string | As is |
| `text` | A string a reader sees, which may be [per language](/framework/i18n), `es:Hola\|en:Hello` | As is |
| `enum` | One of `choices` | As is |
| `list` | A list | Comma separated, or a JSON array |
| `map` | A table | A JSON object |
| `url` | `http` or `https` with a host, or a path from `/` | As is |
| `template` | A path under `templates/`, without `..` | As is. `product:validate` checks that the product or a feature ships it |
| `endpoint` | `blueprint.view` | As is |
| `size` | `100M`, `1G`, `524288` | The same. The app reads bytes, and `0`, `none` or `unlimited` as None, no limit |
| `secret` | A credential | As is. Never in a committed file, see [Secrets](#secrets) |

### Bind

| `bind` | Decided by | When the environment changes it |
|--------|-----------|---------------------------------|
| `derivation` | The product, in its `[tool.splent.config]`, when it picks its features | Accepted, and marked as drift in the trace |
| `deploy` | The deployment, in its `.env` | Normal |
| `runtime` | An administrator, in the settings panel | Normal, and the panel wins over it |

### At boot

Right after a feature's `inject_config`, the framework resolves each key it declares and puts the typed value in `app.config`, whatever `inject_config` wrote for it. Weakest first:

1. The default.
2. A value another feature set before this one loaded, as a provider handing over a setting it used to own.
3. The product, its `[tool.splent.config]`, else its `config.py`.
4. The environment. One equal to the product's value is the product's, and one equal to the default is the default `product:env --merge` wrote, which the product's value beats.
5. The settings panel, for a `runtime` key, read on every call of `param()`.

Each key is traced with the layer that decided it (`splent product:config`), and a value the environment changed against a `derivation` key carries `drift`. A value the parameter refuses stops the start, naming the key, where the value came from, what was expected and what came, in strict and lenient mode alike.

```
splent_feature_media cannot start with these values:
  - MEDIA_MAX_UPLOAD_SIZE: the environment: expected a size (100M, 1G or a number of bytes), got '20Q'
```

Only a `runtime` key's environment value is logged and passed over instead, since the panel can still correct it. A `required` key that nobody sets stops the start too, except a `runtime` one. In a built image the schema comes from [`splent.contracts.json`](/cli/product/build#splentcontractsjson).

### Adding a schema to a feature
{: #adding-a-schema-to-a-feature }

Since the boot puts the resolved value in `app.config` after `inject_config`, three things in a feature's own code change meaning once it has a schema.

- **A value worked out from another.** `inject_config` reads the environment, and the product's value may differ from it (a `docker/.env` merged before the product changed). Work the second value out in `init_feature`, from `app.config`: media raises `MAX_CONTENT_LENGTH` to the resolved `MEDIA_MAX_UPLOAD_SIZE` there, and auth sets `REMEMBER_COOKIE_DURATION` from `AUTH_REMEMBER_DAYS`. A framework without schemas runs `init_feature` after `inject_config` too, so the same code serves both.
- **Every key is in `app.config`.** A key `inject_config` set only when the environment had it is now there with its default, so `config.get('KEY', 'both')` gets the default, not `'both'`. Write the real default in `[tool.splent.config]` (theme's `SITE_BRAND_MODE = "both"`), or read it with `or` (`config.get('KEY') or 'both'`). An empty string is not a valid `enum`, `int` or `bool`, so a key whose empty value meant "the default" gets that default written out.
- **The value is the one the product wrote.** A trailing slash `inject_config` used to strip, or a word it used to lower, reaches `app.config` as written. Normalise where it is read (identities strips the slash of `OAUTH_REDIRECT_BASE_URL` when it builds a link), or let a `pattern` refuse it.

A key whose unset value means something no default can say, such as auth's `AUTH_REQUIRE_VERIFIED_EMAIL` (unset: ask whether a feature that confirms addresses is installed), is declared in the schema alone, without a line in `[tool.splent.config]`. A `bool` has no default then, and `app.config` holds None until the product or the environment sets it.

### Reading a parameter

```python
from splent_framework.params import param

if param("media", "MEDIA_PUBLIC_GALLERY"):
    ...
```

```jinja
{% raw %}{% if param('media', 'MEDIA_PUBLIC_GALLERY') %}…{% endif %}{% endraw %}
```

The feature is its short name or its package name. `param()` returns the value the boot resolved, typed, and for a `runtime` key what an administrator stored, when it holds something valid. A key the feature does not declare raises `LookupError`, so a misspelt parameter fails where it is read. `config.MEDIA_PUBLIC_GALLERY` and `app.config` keep working and hold the same value, without the panel.

A `runtime` value reaches `SettingsService` two ways, and `param()` reads it whichever stored it, in this order:

| Stored by | Under | Example |
|-----------|-------|---------|
| The settings panel, for a schema registered with `register_settings` | `<feature>_<field>`, the panel's key for the field that shadows the parameter | media's `MEDIA_PUBLIC_GALLERY`, field `public_gallery`: `media_public_gallery` |
| An editor of the feature's own, through `SettingsService` | The parameter's key in small letters | The theme's Appearance editor keeps `SITE_NAME` as `site_name` |

A field derived from the parameter is its key without the feature's prefix, so for a key that starts with its feature's name the two are one key. A feature with an editor of its own stores its parameters under their keys in small letters, and `param()` sees them without the feature registering a schema. Nothing stored, or an empty value, is the boot's value; a value the parameter refuses is logged and passed over.

`register_settings("media", "Media", icon="folder")`, without fields, builds the panel from the `runtime` parameters: one field per key, named after it without the feature's prefix (`MEDIA_PUBLIC_GALLERY` is `public_gallery`), shadowing it, with its label, help and default. A `bool` is a switch, an `int` a number, an `enum` a select and the rest a line of text. Lists and maps have no field.

### Secrets

A key of `type = "secret"` is a credential whatever it is called.

- Its default is empty. A non-empty one fails the declaration.
- A product that writes one in its `[tool.splent.config]` fails `product:validate`, and the app refuses to start with it. Set it in the deployment's `.env`.
- It cannot be bound at `runtime`, where the panel would show it.
- [`product:config`](/cli/product/config#secrets) masks it like a key whose name says `SECRET` or `TOKEN`, and `splent.contracts.json` carries its declaration without a default.

### In the feature model
{: #in-the-feature-model }

Most parameters are the product's business alone. A few constrain the rest of the line: captcha on the sign-up form needs a product with a sign-up. A feature marks those with `uvl = true`, and the SPL's model gets nodes without a package that stand for their values. The nodes are matched by two attributes, never by their names, so the model's author names them for the reader.

| Attribute | On | Means |
|-----------|----|-------|
| `param 'KEY'` | Any node without a package | The node belongs to the parameter KEY. For a `bool` it stands for `true`. For an `enum` or a `list`, a node with `param` and no `value` holds the choices, which are its children. For a `list` without `choices` it stands for the list, and is selected when the list is not empty |
| `value 'C'` | A node with `param`, or a child of one | The node is the choice C of that parameter |

```uvl
captcha {org 'splent-io', package 'splent_feature_captcha'}
    alternative
        recaptcha {org 'splent-io', package 'splent_feature_recaptcha'}
        captcha_image {org 'splent-io', package 'splent_feature_captcha_image'}
    or
        captcha_on_signup {param 'CAPTCHA_PROTECTED_FORMS', value 'signup'}
        captcha_on_login {param 'CAPTCHA_PROTECTED_FORMS', value 'login'}
dataset {org 'splent-io', package 'splent_feature_dataset'}
    mandatory
        dataset_home_order {param 'DATASET_HOME_ORDER'}
            alternative
                home_newest {value 'newest'}
                home_most_items {value 'items'}
                home_most_rated {value 'rating'}

constraints
    captcha_on_signup => signup
    home_most_rated => rating
```

A `list` is usually an `or` group, at least one of its choices, or an `optional` one; an `enum` is an `alternative`, exactly one; a `bool` is an `optional` child. A choice the line has no feature for can be left out of the model: a product naming it is not constrained by the model, and `product:validate` says so. An enum needs a node for every choice, since a product that chooses one without a node selects nothing in its alternative.

Before the solver runs, [`product:validate`](/cli/product/validate#phase-1-configuration) (and the pre-flight of `product:derive` and `product:build`) selects the nodes the product's values select, from its `[tool.splent.config]`, else the feature's default:

- a `bool`'s node when the value is `true`;
- the `enum` choice that is the value, and the node that holds the choices with it;
- each `list` choice the list holds;
- the node of a `list` without `choices`, when the list is not empty (CLI 1.45 and splent_framework 1.27 and later). openhubs_spl's `generic_files {param 'HUBFILE_FILE_EXTENSIONS'}`, in the or-group of the kinds of file a hub takes, is selected by a hub whose hubfile takes any extension.

A parameter of a feature the product does not select selects nothing, and neither does a value the schema refuses, which phase 6 reports. Phase 6 also says where the model and the schemas disagree: a `uvl = true` parameter with no node, a node for a key or a value no schema declares.

[`product:missing`](/cli/product/missing), [`product:auto-require`](/cli/product/auto-require) and [`product:configure`](/cli/product/configure) select them the same way. None of them offers a parameter node as a feature: one that a constraint asks for is a value to set in `[tool.splent.config]`, and they say which. [`product:params`](/cli/product/params) shows the values in force and where each one comes from.

{: .important }
> A CLI that does not read these nodes (up to 1.39) selects packages only and leaves every parameter node at 0, which makes a product with captcha unsatisfiable under the model above. Release splent_cli 1.40.0 before publishing a model with parameter nodes, and pin it in the products only after that.

Strings, numbers and sizes stay out of the model. The SAT solver the CLI uses drops arithmetic constraints, so a range belongs in the schema, where phase 6 checks it.

### Changing a schema

A product that sets a parameter breaks when a release removes the key, changes its type or its items, narrows its choices or range, adds or changes a pattern, or makes it required. [`feature:release`](/cli/feature/release#parameters) refuses such a release unless it bumps the major version, or the minor below 1.0.0. Adding a key, widening a range and adding choices are compatible.

---

## Editable from the admin

Some settings are deployment facts, such as a hostname, a port, a path tied to a volume or a credential. Others are editorial decisions that whoever runs the site revisits without asking a developer, such as what the search box says. A feature marks the second kind by registering a schema, and the `settings` feature renders a panel for it. There is no per-feature panel code.

```python
# In init_feature(app)
from splent_framework.settings.settings_schema import register_settings

register_settings(
    "search",
    "Search",
    [
        {
            "key": "placeholder",
            "env": "SEARCH_PLACEHOLDER",   # the variable this field shadows
            "type": "text",
            "default": "",
            "label": "Placeholder",
            "help": "What the empty box says.",
        },
    ],
    icon="search",
)
```

`env` names the variable the field shadows. Left out, it is `<FEATURE>_<KEY>` uppercased, so state it whenever the variable is named otherwise. The theme's `site_name` field shadows `SITE_NAME`, not `THEME_SITE_NAME`.

A feature that declares its parameters in a [schema](#typed-parameters) can leave the fields out, `register_settings("search", "Search", icon="search")`, and gets one field per `bind = "runtime"` parameter. A value the panel cannot read as its type now says so in the log instead of falling back without a word.

### Which value wins

| Source | When it was decided |
|--------|---------------------|
| The stored setting | Somebody typed it into the panel, after the app started |
| `app.config` | The product set the variable, before the app started |
| The schema default | Nobody decided |

Thanks to the middle step, a product that sets `SITE_NAME` in its environment sees that value in the panel. A field saved unchanged is stored empty, meaning "follow the environment", so pressing Save does not freeze the current values into the database.

### Reading it back

Read through the resolver, or a value typed into the panel does nothing.

```python
from splent_framework.settings.settings_schema import setting_value, get_config

setting_value("search", "limit")   # one field
get_config("search")               # the whole schema, typed
```

```jinja
{% raw %}{{ feature_setting('search', 'placeholder') }}{% endraw %}
```

{: .warning }
> `config.SEARCH_PLACEHOLDER` in a template reads the environment alone. For an editable setting, that is the value before anybody changed it.

The store is read once per request and memoised, so a schema with six fields costs one query. Without the `settings` feature, every read falls back to the environment.

### What not to make editable

A URL segment, a path, a port, or anything read while the app starts. Routes are built from `SEARCH_PATH` at registration time, so a value typed into the panel would change nothing until a restart. Credentials never belong in a form either, because a panel that can read a password back shows it to whoever gets in.

---

## What stays in the env file

{: .important }
> Secrets, hostnames, ports, paths tied to a volume, and anything that differs between machines. `pyproject.toml` is committed, and `docker/.env` is not.

- A URL segment such as `COURSES_PAGE_SEGMENT` must match the links already written in the content, or every one of them returns 404 while the site looks healthy.
- `ARCHIVE_DIR` is a plain path in development and belongs in the product's `[tool.splent.config]`. In production it is also the mount target of a named volume declared in `docker-compose.prod.yml`, so it stays in `.env.prod.example` next to the volume it must match, and wins there.
