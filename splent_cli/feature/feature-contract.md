---
layout: default
title: feature:contract
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/contract
nav_order: 1
---

# feature:contract
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:contract` infers a feature's contract from its source code and compares it with the one in its `pyproject.toml`. The contract says what the feature provides, what it requires and what others may extend. Run it after you add a route, a hook slot or a dependency.

| You want | Command |
|----------|---------|
| See what would change | `splent feature:contract notes` |
| Update `pyproject.toml` | `splent feature:contract notes --write` |

```bash
splent feature:contract notes
```

```
  feature:contract · splent_feature_notes
  ────────────────────────────────────────────────────────────
  🔍 Scanning source code…
  Inferred contract:

  [tool.splent.contract]
  archetype  = "full"

  [tool.splent.contract.provides]
  routes     = ["/notes", "/notes/<int:note_id>/delete"]
  blueprints = ["notes_bp"]
  models     = ["Notes"]
  ...

  [tool.splent.contract.requires]
  features   = ["auth"]
  ...

  [tool.splent.contract.extensible]
  services   = ["NotesService"]
  ...
  routes     = True

  Changes detected:
      ~ extensible.routes: False → True
      + blueprints: notes_bp

  Dry-run, run with --write to update pyproject.toml.
```

<figure class="splent-figure">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="fcon-fig-title">
  <title id="fcon-fig-title">What feature:contract reads, and what a dry run and a write produce</title>
  <defs>
    <marker id="fcon-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">SCANNED, TESTS LEFT OUT</text>
  <rect x="20" y="40" width="190" height="244" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <g font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">
    <text x="40" y="70">__init__.py</text>
    <text x="40" y="96">routes.py</text>
    <text x="40" y="122">models.py</text>
    <text x="40" y="148">services.py</text>
    <text x="40" y="174">hooks.py</text>
    <text x="40" y="200">signals.py</text>
    <text x="40" y="226">commands.py</text>
    <text x="40" y="252">docker/</text>
  </g>
  <text x="40" y="272" font-size="11.5" fill="var(--fg-muted)">and every import</text>

  <line x1="212" y1="162" x2="246" y2="162" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fcon-arrow)"/>

  <rect x="250" y="40" width="240" height="244" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="370" y="68" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">feature:contract</text>
  <circle cx="278" cy="112" r="11" fill="var(--brand)"/>
  <text x="278" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1</text>
  <text x="298" y="108" font-size="14" font-weight="600" fill="var(--fg-strong)">Infer</text>
  <text x="298" y="126" font-size="12" fill="var(--fg-muted)">what it provides and needs</text>
  <circle cx="278" cy="180" r="11" fill="var(--brand)"/>
  <text x="278" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">2</text>
  <text x="298" y="176" font-size="14" font-weight="600" fill="var(--fg-strong)">Merge</text>
  <text x="298" y="194" font-size="12" fill="var(--fg-muted)">what you wrote by hand</text>
  <circle cx="278" cy="248" r="11" fill="var(--brand)"/>
  <text x="278" y="252" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">3</text>
  <text x="298" y="244" font-size="14" font-weight="600" fill="var(--fg-strong)">Compare</text>
  <text x="298" y="262" font-size="12" fill="var(--fg-muted)">with pyproject.toml</text>

  <line x1="492" y1="88" x2="526" y2="88" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fcon-arrow)"/>
  <line x1="492" y1="216" x2="526" y2="216" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fcon-arrow)"/>

  <text x="530" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">RESULT</text>
  <rect x="530" y="40" width="210" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="546" y="66" font-size="13" font-weight="600" fill="var(--fg-strong)">Dry run, the default</text>
  <text x="546" y="90" font-size="12" fill="var(--fg-muted)">prints the contract</text>
  <text x="546" y="108" font-size="12" fill="var(--fg-muted)">and what would change</text>
  <rect x="530" y="148" width="210" height="136" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="546" y="174" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">--write</text>
  <text x="546" y="198" font-size="12" fill="var(--fg)">rewrites it, and keeps</text>
  <text x="546" y="218" font-size="12" fill="var(--fg-muted)">description, env, category,</text>
  <text x="546" y="236" font-size="12" fill="var(--fg-muted)">tags, the _manual lists,</text>
  <text x="546" y="254" font-size="12" fill="var(--fg-muted)">features_optional and</text>
  <text x="546" y="272" font-size="12" fill="var(--fg-muted)">every other section</text>
</svg>
</figure>

---

## Writing the contract

```bash
splent feature:contract notes --write
```

The last line becomes `✅ Contract written to pyproject.toml.`

A write replaces only what the scan infers. It keeps `description`, `env`, `category`, `tags`, the lists you keep by hand, your comments, and every section outside the contract, such as `[tool.splent.config]`.

An entry of `requires.features` the code does not use is removed, unless `requires.features_manual` lists it.

---

## Declaring what the scan cannot see

```toml
[tool.splent.contract.requires]
features_manual = ["auth"]

[tool.splent.contract.provides]
routes_manual = ["/reports/<slug>"]
```

| List | For |
|------|-----|
| `requires.features_manual` | Dependencies no import shows, such as the feature that gives every account the `role` your `role_required` views check |
| `provides.routes_manual` | Routes built from configuration when the feature registers |

Each joins its inferred list on every write.

---

## Declaring an optional dependency
{: #optional-dependencies }

```toml
[tool.splent.contract.requires]
features_optional = ["reviews"]
```

List here a feature yours uses when the product has it and works without. `product:validate` needs no UVL constraint for it.

The scan adds the ones it finds, in five forms.

| Form | Example | Resolved to |
|------|---------|-------------|
| A service used only where its absence is tolerated | `service_proxy("ReviewsService")` inside a tolerant `try:`, see [below](#optional-service-use) | The feature that registers the service |
| A feature imported where its absence is tolerated | An `import` or `importlib.import_module(...)` inside a `try:` that catches `ImportError`, `ModuleNotFoundError`, `Exception` or everything, or under a [guard](#imports-under-a-guard) | The feature the module path names |
| A page linked only where it is served | `url_for("reviews.index")` under a [`has_endpoint`](#links-under-has_endpoint) | The feature the blueprint is named after |
| A signal of another feature it listens to | `@connect_signal("note-submitting", ...)` | The feature that defines the signal |
| A slot of another feature it fills | `register_template_hook("shop.admin.form.fields", ...)` | The feature whose templates open the slot |

One hard use anywhere makes the feature required, and moves it to `requires.features`. Otherwise an entry stays until you delete it, and the next write adds it back if the code still uses it.

### Imports under a guard
{: #imports-under-a-guard }

```python
if "splent_feature_gallery" in current_app.extensions:
    gallery = importlib.import_module("splent_io.splent_feature_gallery.services")
```

An import is optional under an `if` that asks whether the product has the feature, by its package name.

| Condition | Guards |
|-----------|--------|
| `in` | The `if` body |
| `not in` | The `else` |
| With `and` | Yes, with either side |
| With `or` | Nothing |
| `importlib.util.find_spec(...)` | Nothing. It only says the package is installed |

The module must spell out the feature's own segment, as a literal, a constant or an f-string such as `f"splent_io.splent_feature_gallery.{module}"`. A dependency only known at run time goes in `requires.features_manual`, or in [`[tool.splent.test] features`](/cli/feature/test#the-neutral-app) when only the tests need it.

### Links under `has_endpoint`
{: #links-under-has_endpoint }

{% raw %}
```html
{% if has_endpoint("reviews.index") %}
  <a href="{{ url_for('reviews.index') }}">{{ _("Reviews") }}</a>
{% endif %}
```
{% endraw %}

The guard also holds in an `elif`, in the `else` of {% raw %}`{% if not has_endpoint(...) %}`{% endraw %} and in `url_for(...) if has_endpoint(...) else "#"`. A `has_endpoint` on one page of a blueprint guards every link to that blueprint. `or` guards nothing.

### Optional service use
{: #optional-service-use }

```python
reviews = service_proxy("ReviewsService")
try:
    stars = reviews.average_for(product_id)
except KeyError:
    stars = None
```

Using the proxy of an absent service raises `KeyError`. The use is optional when the handler catches it (bare `except:`, `Exception`, `BaseException`, `LookupError` or `KeyError`) and carries on. A handler that ends with `raise`, with no `return`, `break` or `continue` before it, tolerates nothing. `reviews is None` is not a use, `if reviews:` is.

---

## Requiring a minimum release
{: #version-floors }

```toml
[tool.splent.contract.requires]
features = ["notes>=1.20.0", "gallery"]
features_optional = ["reviews~=1.3"]
```

When your feature calls an API another feature added in a given release, write a PEP 440 specifier after its name, in any of the three lists. Writes keep it. When two lists disagree, `features_manual` wins over `features`, and `features` over `features_optional`.

[`product:validate`](/cli/product/validate#version-floors) checks each specifier against the release the product pins. A specifier that is not PEP 440 stops the command.

```
  ❌ These requirements are not valid, so the contract cannot be written:
     requires.features: 'notes>=soon' carries '>=soon', which is not a PEP 440 version specifier such as >=1.20.0
     Write a short name with an optional PEP 440 specifier, such as "notes>=1.20.0".
```

---

## Keeping `config.py` and the settings in step
{: #configpy }

After a write, when `config.py` is missing or lacks a variable the feature reads, the command offers to run [`feature:inject-config`](/cli/feature/inject-config).

| Option | Effect |
|--------|--------|
| `--inject-config` | Runs it without asking |
| `--no-inject-config` | Never runs it |
| Neither, and no terminal | Only says how to run it |

A hand-written `config.py` is never regenerated. Add the variables yourself, or run `feature:inject-config <feature> --force`.

These lines may follow the contract on any run.

```
  ⚠  1 setting(s) read but not declared in [tool.splent.config]: NOTES_PAGE_SIZE
  ℹ  1 setting(s) read from app.config that no feature sets (requires.config_keys): SITE_NAV
  ℹ  3 parameters declared in [tool.splent.config_schema]
```

| Line | What to do |
|------|------------|
| `read but not declared` | Add each variable to `[tool.splent.config]` with its default, so a product can override it. Credentials and framework variables are never listed |
| `no feature sets` | A product sets them in its `config.py`. To make a scalar one a parameter, read it with `os.getenv` in the feature's `config.py` |
| `parameters declared` | Below it come unusable declarations, and changes since the latest release that break a product. For those, [`feature:release`](/cli/feature/release#parameters) needs a major version (a minor one below 1.0.0) |

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | The feature, as in the next table |
| `--write` | Write the inferred contract to `pyproject.toml` |
| `--inject-config` / `--no-inject-config` | With `--write`, run `feature:inject-config` without asking, or never |

It needs a selected product (`SPLENT_APP`). A dry run, a write and an up-to-date contract exit 0. Every error exits 1.

### Which copy it reads
{: #feature-resolution }

| You give | It reads |
|----------|----------|
| `notes` | The working copy at the workspace root, `<workspace>/splent_feature_notes/` |
| `notes`, with no working copy | An unversioned copy in `.splent_cache/features/splent_io/`, then the snapshot the selected product pins, else the highest version |
| `splent-io/notes@v1.2.7` | That exact snapshot in the cache |

`splent_feature_notes` and `splent_io/splent_feature_notes` work too. The namespace defaults to `splent_io`. A cached copy can be read but not written, so run [`feature:unlock`](/cli/feature/unlock) first.

### What is scanned
{: #what-is-scanned }

| Field | Source |
|-------|--------|
| `archetype` | `full` with models or migrations, `light` with routes, `service` with services, else `config` |
| `provides.routes` | `@<bp>.route(...)`, `.get(...)` and `.post(...)` in `routes.py`, with the path of their [group](/framework/middleware#groups) |
| `provides.blueprints` | `BaseBlueprint(...)`, `Blueprint(...)` or `create_blueprint(...)` assigned in `__init__.py` |
| `provides.models` | `class <Name>(db.Model)` in `models.py` |
| `provides.commands` | `@click.command("name")` in `commands.py` |
| `provides.commands_help` | Each command's usage and the first line of its `short_help`, `help` or docstring |
| `provides.hooks` | `register_template_hook("slot", func)` in `hooks.py` |
| `provides.services` | `BaseService` classes in `services.py`, and `register_service(...)` or `register_<kind>_provider(...)` in `__init__.py` |
| `provides.docker` | `docker-compose*.yml` and `*.yaml` in `docker/` |
| `provides.signals` | `define_signal()` in `signals.py` |
| `provides.translations` | Locale directories in `translations/` |
| `requires.features` | Imports of other features that do not tolerate their absence, `service_proxy(...)` calls and `ForeignKey(...)` targets resolved to their feature |
| `requires.features_optional` | The [five optional forms](#optional-dependencies) |
| `requires.env_vars` | `os.getenv(...)` and `os.environ[...]` |
| `requires.config_keys` | Keys read from `app.config` or with `param(...)` that no feature sets or declares |
| `requires.signals` | `connect_signal()` in `signals.py` |
| `front.*` | The addresses of the views marked [`@long_request` or `@guarded_form`](/foundations/feature-settings#server-in-front) |
| `extensible.*` | Its services, models and templates, the slots it opens, and `routes = True` when it has a blueprint |

A service, table, signal or slot becomes a dependency only when exactly one feature in reach provides it. Files under `tests/` are not scanned.

### Errors
{: #special-cases }

| Message | What to do |
|---------|------------|
| `<dir> is a copy in .splent_cache, which products use as fetched and which is not edited in place.` | Run `splent feature:unlock <name>` and write the working copy's contract |
| `Feature not found: <name>` | Run the `splent feature:clone` the message suggests |
| `Error: pyproject.toml is not valid TOML (<path>)` | Fix the file. Nothing was written |
| `These requirements are not valid, so the contract cannot be written` | Fix the [specifier](#version-floors) |
| `These revision ids are longer than the 32 characters alembic_version.version_num holds` | Shorten the revision id and every `down_revision` that names it. Otherwise the upgrade runs the migration and fails to record it. `feature:release` [refuses it too](/cli/feature/release#migrations) |
| `Could not write <path>: <error>` | Check the file's permissions |

---

## See also

- [Feature contract](/foundations/sources-of-truth/pyproject#in-a-feature) describes the format.
- [`product:validate`](/cli/product/validate) checks the contracts of a whole product.
- [`feature:xray`](/cli/feature/xray) shows how they fit together, and [`product:diagram`](/cli/product/diagram) draws them.
