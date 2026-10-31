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

Infers a feature's contract from its source code and compares it with the `[tool.splent.contract]` in its `pyproject.toml`. It is a dry run unless you pass `--write`, and it never bumps a version, tags or publishes. [`feature:release`](/cli/feature/release) writes the contract with the same `update_contract()`.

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
<figcaption>The dry run shows exactly what a write would produce. A write replaces only what the scan infers.</figcaption>
</figure>

---

## Example

```bash
splent feature:contract splent_feature_notes
```

The dry run for the notes feature, whose contract is current.

```
  feature:contract — splent_feature_notes
  ────────────────────────────────────────────────────────────
  🔍 Scanning source code…
  Inferred contract:

  [tool.splent.contract]
  archetype  = "full"

  [tool.splent.contract.provides]
  routes     = ["/notes", "/notes/<int:note_id>/delete"]
  blueprints = ["notes_bp"]
  models     = ["Notes"]
  commands   = []
  hooks      = ["layout.authenticated_sidebar"]
  services   = ["NotesService"]
  signals    = []
  translations = []
  docker     = []

  [tool.splent.contract.requires]
  features   = []
  features_optional = []
  env_vars   = []
  signals    = []

  [tool.splent.contract.extensible]
  services   = ["NotesService"]
  templates  = ["hooks/notes_sidebar.html", "notes/index.html"]
  models     = ["Notes"]
  hooks      = ["layout.authenticated_sidebar"]
  routes     = True

  ✅ Contract is already up to date.
```

When the source has changed, the changes follow the inferred contract. Here the source gained a blueprint variable and lets its routes be extended.

```
  Changes detected:
      ~ extensible.routes: False → True
      + blueprints: notes_bp

  Dry-run — run with --write to update pyproject.toml.
```

A command whose usage or help line changed, because its arguments or the first line of its docstring did, shows up the same way, field by field, since `provides.commands_help` is part of the contract.

```
      ~ provides.commands_help.greet.help: 'Greet somebody.' → 'Say hello to WHO.'
```

With `--write` the last line becomes `Contract written to pyproject.toml.`

```bash
splent feature:contract splent_feature_notes --write
```

Run it after you add a route, a hook slot or a dependency, and before [`product:validate`](/cli/product/validate), so other features and the validator read an accurate contract.

## Options

| Option | Description |
|--------|-------------|
| `--write` | Write the inferred contract to `pyproject.toml`. Without it the command only reads. |
| `--inject-config` / `--no-inject-config` | With `--write`, run [`feature:inject-config`](/cli/feature/inject-config) when `config.py` is missing or lacks a variable, without asking, or never. Without either the command asks, and without a terminal it does not ask and does not run it (see [below](#configpy)). |

---

## What it does

1. **Resolves the feature**, see [Feature resolution](#feature-resolution).
2. **Scans the source code**, leaving the tests out, see [What is scanned](#what-is-scanned).
3. **Merges** `requires.features_manual` into `requires.features` and `provides.routes_manual` into `provides.routes`, for dependencies and routes a scan cannot see. It keeps the written `requires.features_optional` and adds what the scan infers to it. The dry run names the entries kept that the scan does not find.
4. **Prints** the inferred contract and the changes against `pyproject.toml`.
5. **With `--write`, rewrites** `[tool.splent.contract]`. An up-to-date contract is not rewritten, but the check is recorded, so [`feature:xray`](/cli/feature/xray) does not offer to refresh it. That offer appears when a source file (`.py` or `.html` outside `tests/` and `migrations/`) is newer than `pyproject.toml`.
6. **Checks the settings.** On every run it reports settings the feature reads with `os.getenv` but declares neither under `[tool.splent.config]` nor under `[tool.splent.config_schema]`, leaving out credentials and framework variables such as `SPLENT_APP`. After a write it also checks `config.py`, see [below](#configpy).
7. **Reports the parameters.** For a feature with a [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters), it says how many keys it declares, any declaration that cannot be used, and what changed since the latest release tag in a way that breaks a product that sets them, which [`feature:release`](/cli/feature/release#parameters) refuses without a major version.

A rewrite keeps what you wrote by hand in the contract (`description`, `env`, `category`, `tags`, the two `_manual` lists and `requires.features_optional`) and every section the contract does not own, such as `[tool.splent.config]`. Preserved values may hold any character, quotes and backslashes included, and are written back escaped. The comments you wrote inside the contract's tables stay too (CLI 1.45 and later), above or after the key or the sub-table they are about, such as a line that says why `requires.features_manual` lists a feature. A comment about a key the rewrite drops goes with it.

An entry of `requires.features_optional` stays until you delete it, unless the feature comes to require it, and then it moves to `requires.features`. That holds for the entries the scan added as much as for the ones you wrote. Once written, an inferred optional entry never expires, even after the code stops using that feature. To remove one, delete it from `requires.features_optional` in `pyproject.toml` and run `feature:contract --write`. While the code still uses that feature where its absence is tolerated, the write adds it back.

An entry of `requires.features` the code no longer shows goes on the next write, unless `requires.features_manual` lists it.

A feature that gates its views only with the framework's `role_required` imports nothing from the feature that owns the accounts, yet needs the `role` that feature gives every account, so it lists that feature under `requires.features_manual`.

### Version floors
{: #version-floors }

An entry of `requires.features`, `requires.features_manual` or `requires.features_optional` may carry a PEP 440 specifier after the short name, for a feature that calls an API another feature added in a given release.

```toml
[tool.splent.contract.requires]
features = ["notes>=1.20.0", "gallery"]
features_optional = ["reviews~=1.3"]
```

The scan finds names only, so you write the specifier by hand. A rewrite keeps it on that name while the name stays, and drops it with the name. An optional entry that becomes a hard requirement takes its specifier with it to `requires.features`. When the lists give the same name different specifiers, `features_manual` wins over `features`, and `features` over `features_optional`.

A specifier that is not PEP 440 (`notes>=soon`) stops the dry run and the write with exit code 1. Each such entry is reported once, under the list it is written in.

```
  ❌ These requirements are not valid, so the contract cannot be written:
     requires.features: 'notes>=soon' carries '>=soon', which is not a PEP 440 version specifier such as >=1.20.0
```

[`feature:release`](/cli/feature/release) checks the contract it would write before it asks for the version, so it stops with exit code 1 and changes nothing. Its dry run reports the same problem in its contract step.

```
  error: these requirements of the contract are not valid, so the release did not start:
    requires.features: 'notes>=soon' carries '>=soon', which is not a PEP 440 version specifier such as >=1.20.0
  Write a short name with an optional PEP 440 specifier, such as "notes>=1.20.0", in pyproject.toml.
  Nothing was changed. No version bump, no commit, no tag, no release.
```

[`product:validate`](/cli/product/validate#version-floors) checks each specifier against the version the product pins, an error when it is not met, or against an editable working copy's `[project].version`, a warning. Everything else that reads these lists (`feature:install`, `feature:remove`, `check:contracts`, `feature:info` and the marketplace index) compares the name alone. The index lists names under `requires.features` and keeps the specifiers under `requires.feature_versions`, by name.

{: .warning }
> **Release a specifier only once every reader understands it.** A CLI up to 1.35 reads `"notes>=1.20.0"` as the name of a feature, so `feature:install` looks for a feature by that name, `feature:remove` and `check:contracts` miss the dependency, and the index builder lists it as a feature nobody has. Publish a feature whose contract carries a specifier only after the workspaces that install it, the marketplace's index builder and the `splent_cli` pin under `[tool.splent.runtime]` of the products that use it run CLI 1.36.0 or later.

### `config.py`
{: #configpy }

After a write, a missing or stale `config.py` gets an offer to run [`feature:inject-config`](/cli/feature/inject-config). `--inject-config` runs it without asking and `--no-inject-config` never does. Without a terminal and without either flag it is not asked, since nobody can answer: the command says how to run it and exits 0. Up to CLI 1.44 the question aborted the command there, after the contract was written. Missing variables are found whatever style `config.py` reads them in (`os.getenv`, `os.environ.get` or `os.environ[...]`). A hand-written `config.py` is never offered for regeneration, since that would discard whatever else it does. The command names the missing variables and suggests adding them by hand or running `feature:inject-config <feature> --force`.

## Feature resolution

`notes`, `splent_feature_notes`, `splent-io/notes` and `splent_io/splent_feature_notes` name the same feature. The namespace defaults to `splent_io`, and may be written with a dash or an underscore.

| Input | Resolves to |
|-------|-------------|
| `notes` | The editable copy at the workspace root, `<workspace>/splent_feature_notes/`, when it exists |
| `notes`, without that copy | A legacy editable copy, `.splent_cache/features/splent_io/splent_feature_notes/`, then a snapshot `splent_feature_notes@<version>`. The one the selected product pins comes first, else the highest version (`v1.10.0` before `v1.9.0`) |
| `splent-io/notes` | The same, in that namespace |
| `splent-io/notes@v1.2.7` | That exact snapshot in the cache |

A copy in the cache can be read but not written, see [Special cases](#special-cases).

## What is scanned

| Field | Source |
|-------|--------|
| `provides.routes` | `@<bp>.route(...)` decorators in `routes.py` |
| `provides.blueprints` | Variables assigned a `BaseBlueprint(...)`, `Blueprint(...)` or `create_blueprint(...)` call in `__init__.py` |
| `provides.models` | `class <Name>(db.Model)` in `models.py` |
| `provides.commands` | `@click.command("name")` decorators in `commands.py` |
| `provides.commands_help` | Each command's usage and one-line description, read from `commands.py` without importing it, as the table `[tool.splent.contract.provides.commands_help]`. The marketplace shows it next to each command. The usage lists the `@click.argument` names in declaration order, in click's uppercase (`[NAME]` when optional, `NAME...` for `nargs=-1`), then `[OPTIONS]` when the command has any `@click.option`. The description is the first line of `short_help`, `help` or the docstring, in that order |
| `provides.hooks` | `register_template_hook("slot", func)` calls in `hooks.py` |
| `extensible.hooks` | The slots the feature opens: `get_template_hooks("slot")` and `render_template_hooks("slot")` in its templates and its Python (a `layout.*` slot its Python reads is the product's), and a slot a helper of the feature opens for its caller, a function of its Python or a macro of its templates that hands its first argument to one of the two: `frame.slot_of("layout.admin", sections)` in a template opens `layout.admin` |
| `provides.services` | `class <Name>(BaseService)` in `services.py`, plus every name registered with `register_service(app, "<Name>", ...)` in `__init__.py`, and every class handed to another feature's `register_<kind>_provider(app, <Class>)` there (a `register_export_provider` that a reports feature offers, say), which registers it for the caller |
| `provides.docker` | `docker-compose*.yml` and `docker-compose*.yaml` files in the feature's `docker/` |
| `provides.signals` | `define_signal()` calls in `signals.py` |
| `provides.translations` | Locale directories in `translations/` |
| `requires.features` | `import` and `from` statements of other `splent_feature_*` packages, and `importlib.import_module("<namespace>.splent_feature_<name>...")` calls, outside a `try:` that tolerates their absence and outside an `if` that asks whether the product has that feature (comments and docstrings ignored), `service_proxy("<Service>")` calls resolved to the feature that registers that service, and `ForeignKey("<table>.<column>")` targets in `models.py` resolved to the feature whose model owns the table |
| `requires.features_optional` | What the feature uses only when the product has it, see [Optional dependencies](#optional-dependencies). Added to the entries already written |
| `requires.env_vars` | `os.getenv(...)` and `os.environ[...]` calls |
| `requires.config_keys` | The keys read from `app.config` (`current_app.config.get(...)`, `app.config[...]`) and with `param("feature", "KEY")`, in Python and in templates, that the feature sets nowhere itself. A key it declares in `[tool.splent.config_schema]` is its own, and so is a key another feature sets or declares |
| `requires.signals` | `connect_signal()` calls in `signals.py` |

A `service_proxy`, `ForeignKey`, signal or slot target becomes a dependency only when exactly one feature in reach (workspace root or `.splent_cache`) provides that service, table, signal or slot. A name two features provide is dropped rather than guessed.

`requires.features`, `requires.features_optional` and `requires.env_vars` come from the feature's own code. Every `.py` file under a `tests/` directory is left out, so a test that imports another feature to build its scenario does not make it a requirement. A real dependency no import shows belongs in `requires.features_manual`.

### Optional dependencies
{: #optional-dependencies }

A feature that works without another one, and uses it when the product has it, lists it under `requires.features_optional`. The scan finds five forms of it. An import statement inside a tolerant `try:` counts as optional since CLI 1.45; before, it made the other feature a hard requirement. A link under `has_endpoint`, and an import under an `if` that asks for the feature, count since CLI 1.49.

| Form | Example | Resolved to |
|------|---------|-------------|
| A service used only where its absence is tolerated | `service_proxy("ReviewsService")` inside a tolerant `try:`, see [below](#optional-service-use) | The feature that registers the service |
| A feature imported where its absence is tolerated | `from splent_io.splent_feature_reviews.services import ReviewsService`, or `importlib.import_module("splent_io.splent_feature_gallery.forms")`, inside a `try:` that catches `ImportError`, `ModuleNotFoundError`, `Exception` or everything, or under an `if` that asks whether the product has it, see [below](#imports-under-a-guard) | The feature the module path names |
| A page of another feature a template links to only where it is served | `url_for("reviews.index")` inside `{% raw %}{% if has_endpoint("reviews.index") %}{% endraw %}`, or inside a `has_endpoint` on another page of the same blueprint | The feature the blueprint is named after |
| A signal of another feature it listens to | `@connect_signal("note-submitting", ...)` in any source file | The feature whose `define_signal` (or `provides.signals`) defines it |
| A slot of another feature it fills | `register_template_hook("shop.admin.form.fields", ...)` in any source file | The feature whose templates open the slot |

`connect_signal` never fails when the producer is absent, its handler simply never runs, and a hook in a slot nobody opens never renders, so both are optional by nature. The product's own `layout.*` slots, which its base template opens, name no feature. A slot several features open belongs to the one its first segment names (`shop.checkout.form_footer` is shop's). A feature already in `requires.features` is not listed again.

The module given to `import_module` may be a literal, a constant of the module or of the function around the call, or a name built from them at run time, as long as the feature's own segment is spelled out: `f"splent_io.splent_feature_gallery.{module}"` and `f"splent_io.{_GALLERY}"`, with `_GALLERY = "splent_feature_gallery"`, name gallery, and so does `"splent_io.splent_feature_gallery." + module`. A module whose feature is only known at run time, such as `f"splent_io.splent_feature_{name}.models"`, names none, so a dependency written that way belongs in `requires.features_manual`, or in [`[tool.splent.test] features`](/cli/feature/test#the-neutral-app) when only the tests need it. Up to CLI 1.48 only a literal or a module-level constant was read.

### Imports under a guard
{: #imports-under-a-guard }

An `import` or an `import_module` under an `if` that asks whether the product has the feature, by its package name, runs only where the feature is there, so the feature is optional.

```python
if "splent_feature_gallery" in current_app.extensions:
    gallery = importlib.import_module("splent_io.splent_feature_gallery.services")
```

The name may be spelled out or come from a constant, and the container is whatever the code asks, the app's extensions or the registry of the features the framework loaded. `not in` guards the `else`. `and` guards with both sides, `or` with neither side alone, so `if "splent_feature_gallery" in features or ready:` proves nothing. A guard on another feature proves nothing either. An `if` on `importlib.util.find_spec(...)` is not a guard: it says the package is installed, which a feature the product does not load may well be. Such an import counts as hard, and an entry you wrote for it in `requires.features_optional` moves to `requires.features`. Put it in a tolerant `try:`, or under a guard, to make it optional. One hard use of the feature anywhere still makes it required.

### Links under `has_endpoint`
{: #links-under-has_endpoint }

A template that links to another feature's page only where the product serves it works without that feature.

{% raw %}
```html
{% if has_endpoint("reviews.index") %}
  <a href="{{ url_for('reviews.index') }}">{{ _("Reviews") }}</a>
{% endif %}
```
{% endraw %}

The templates are parsed with Jinja, so the guard holds in the body of the `if`, in an `elif` after it and in the `else` of `{% raw %}{% if not has_endpoint(...) %}{% endraw %}`, and in the inline `url_for(...) if has_endpoint(...) else "#"`. A `has_endpoint` on any page of a blueprint guards every `url_for` to that blueprint, and `or` guards nothing. A blueprint is named after its feature (`create_blueprint`), so `reviews.index` is the feature reviews, when reviews is in reach (the workspace root or `.splent_cache`). A link to the feature's own pages, to the product's or to a blueprint no feature in reach is named after adds nothing, and so does a `url_for` no guard covers. A template that does not parse is left out. [`product:validate`](/cli/product/validate) needs no UVL constraint for a feature under `requires.features_optional`.

A handler that ends with `raise` tolerates nothing, unless something before that `raise` returns, breaks or continues, as the handler below does when the missing module is the one it asked for. A `break` or `continue` inside a loop of the handler only leaves that loop, so it does not count. A `return` inside one does.

```python
try:
    return importlib.import_module(_GALLERY_FORMS)
except ModuleNotFoundError as e:
    if e.name and _GALLERY_FORMS.startswith(e.name):
        return None
    raise
```

### Optional service use
{: #optional-service-use }

`service_proxy` returns a lazy proxy that never fails on creation. Using it looks the service up, and an absent service raises `KeyError` there. A use is optional only inside a `try:` whose handler catches that error and carries on.

- A bare `except:`, `except Exception`, `except BaseException`, `except LookupError` and `except KeyError` tolerate it, alone or in a tuple.
- `except ValueError`, a `try:` with only `finally:`, and a handler that ends with `raise` (`raise`, `raise e` or `raise OtherError(...) from e`) with no `return`, `break` or `continue` before it tolerate nothing, so the use is a hard requirement.
- For a proxy bound to a name (`reviews = service_proxy("ReviewsService")`), each use of the name decides. `reviews is None` and `reviews is not None` compare identities and never look the service up, so they are not uses. `if reviews:` looks it up, so it is one.
- One hard use anywhere makes the service required.

The shop of [Content features](/foundations/feature-anatomy/content-features#the-pyproject-contract) reaches `ReviewsService` only inside such blocks, after a `reviews is not None` check, so its contract lists `reviews` under `features_optional`.

---

## Special cases

- **`--write` on a copy in `.splent_cache`**, a pinned `name@version` snapshot or an unversioned clone. Products use those copies as fetched, so the command exits 1. The dry run still works.
  ```
  ❌ <dir> is a copy in .splent_cache, which products use as fetched and which is not edited in place.
     Run 'splent feature:unlock <name>' to create an editable copy at the workspace root, then write its contract there.
  ```
- **`pyproject.toml` is not valid TOML.** It stops with exit code 1 after the scan, with no diff and nothing written.
  ```
  Error: pyproject.toml is not valid TOML (<path>):
    <error>
  ```
  `feature:release` and the contract refresh that `feature:xray` and `export:puml` offer refuse the same file with `<path> is not valid TOML (<error>), so the contract was not rewritten. Fix the file and run the command again.`
- **A write that fails for another reason.** It prints `Could not write <path>: <error>` and exits 1.
- **A revision id longer than 32 characters.** `alembic_version.version_num` is `varchar(32)`: the upgrade to a longer id runs the migration and then cannot record it, and MariaDB does not roll the tables back, so no product can apply that release. The dry run and the write stop with exit code 1 before anything is written, and [`feature:release`](/cli/feature/release#migrations) refuses it too.
  ```
  ❌ These revision ids are longer than the 32 characters alembic_version.version_num holds:
     notes0011_entries_handed_over_all.py: 'notes0011_entries_handed_over_all' is 33 characters
     The upgrade would run the migration and then fail to record it.
     Shorten the revision id, and every down_revision that names it.
  ```
- **A feature in neither place.** It stops, names the feature and where it looked, and suggests `splent feature:clone`.
  ```
  ❌ Feature not found: splent_feature_ghost
     Looked for it at the workspace root and in .splent_cache/features/splent_io/.
     Run: splent feature:clone splent-io/splent_feature_ghost
  ```

## Requirements

- A selected product (`SPLENT_APP`).
- The feature at the workspace root or in `.splent_cache/features/`.

## See also

- [`feature:release`](/cli/feature/release). The release pipeline, which writes the contract too
- [`product:validate`](/cli/product/validate). Compare contracts between features
- [`feature:hooks`](/cli/feature/hooks). List registered hooks
- [`export:puml`](/cli/export/puml). Diagrams from contracts
- [Feature contract](/foundations/sources-of-truth/pyproject#in-a-feature). The contract format
