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
- A value of `"<SET>"` means only the deployment can supply it, and the index marks the setting as required.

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
