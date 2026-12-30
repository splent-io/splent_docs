---
layout: default
title: product:validate
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/validate
nav_order: 3
---

# product:validate
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:validate` checks that your product is a valid configuration of its SPL. Run it before you derive, build or release, and in CI.

```bash
splent product:validate
```

```
  Validating my_first_app...

  1. Configuration
     ✅ Feature selection is satisfiable (9 features)

  2. Compatibility
     ✅ No collisions detected

  3. Dependencies
     ✅ All imports respect UVL constraints (12 checks)

  4. Refinement
     ✅ No refiners in this product
     ✅ The SPL has no refiners

  5. Menus
     ✅ [tool.splent.layout.menu] names no keys

  6. Parameters
     ✅ Every value checked fits its feature's schema (3 values)

  7. Frontend
     ✅ No feature of this product has frontend/

  8. Security
     ✅ No SQL or XSS sink in the features' code and templates (9 features)

  9. Templates
     ✅ The product has no templates of its own

  ✅ Product is valid.
```

It exits 0 when the product is valid and 2 when it is not.

## The nine phases

<figure class="splent-figure">
<svg viewBox="0 0 940 168" role="img" aria-labelledby="pv-fig-title">
  <title id="pv-fig-title">The nine phases of product:validate and its verdict</title>
  <defs>
    <marker id="pv-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">NINE PHASES, ONE VERDICT</text>
  <g text-anchor="middle">
    <rect x="20" y="38" width="82" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <circle cx="61" cy="60" r="10" fill="var(--brand)"/>
    <text x="61" y="64" font-size="11" font-weight="700" fill="#ffffff">1</text>
    <text x="61" y="88" font-size="11" font-weight="600" fill="var(--fg-strong)">Configuration</text>
    <text x="61" y="108" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">config</text>

    <rect x="110" y="38" width="82" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <circle cx="151" cy="60" r="10" fill="var(--brand)"/>
    <text x="151" y="64" font-size="11" font-weight="700" fill="#ffffff">2</text>
    <text x="151" y="88" font-size="11" font-weight="600" fill="var(--fg-strong)">Compatibility</text>
    <text x="151" y="108" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">compat</text>

    <rect x="200" y="38" width="82" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <circle cx="241" cy="60" r="10" fill="var(--brand)"/>
    <text x="241" y="64" font-size="11" font-weight="700" fill="#ffffff">3</text>
    <text x="241" y="88" font-size="11" font-weight="600" fill="var(--fg-strong)">Dependencies</text>
    <text x="241" y="108" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">deps</text>

    <rect x="290" y="38" width="82" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <circle cx="331" cy="60" r="10" fill="var(--brand)"/>
    <text x="331" y="64" font-size="11" font-weight="700" fill="#ffffff">4</text>
    <text x="331" y="88" font-size="11" font-weight="600" fill="var(--fg-strong)">Refinement</text>
    <text x="331" y="108" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">refinement</text>

    <rect x="380" y="38" width="82" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.6" stroke-dasharray="4 4"/>
    <circle cx="421" cy="60" r="10" fill="var(--brand)"/>
    <text x="421" y="64" font-size="11" font-weight="700" fill="#ffffff">5</text>
    <text x="421" y="88" font-size="11" font-weight="600" fill="var(--fg-strong)">Menus</text>
    <text x="421" y="108" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">menus</text>

    <rect x="470" y="38" width="82" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <circle cx="511" cy="60" r="10" fill="var(--brand)"/>
    <text x="511" y="64" font-size="11" font-weight="700" fill="#ffffff">6</text>
    <text x="511" y="88" font-size="11" font-weight="600" fill="var(--fg-strong)">Parameters</text>
    <text x="511" y="108" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">params</text>

    <rect x="560" y="38" width="82" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <circle cx="601" cy="60" r="10" fill="var(--brand)"/>
    <text x="601" y="64" font-size="11" font-weight="700" fill="#ffffff">7</text>
    <text x="601" y="88" font-size="11" font-weight="600" fill="var(--fg-strong)">Frontend</text>
    <text x="601" y="108" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">frontend</text>

    <rect x="650" y="38" width="82" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <circle cx="691" cy="60" r="10" fill="var(--brand)"/>
    <text x="691" y="64" font-size="11" font-weight="700" fill="#ffffff">8</text>
    <text x="691" y="88" font-size="11" font-weight="600" fill="var(--fg-strong)">Security</text>
    <text x="691" y="108" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">security</text>

    <rect x="740" y="38" width="82" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <circle cx="781" cy="60" r="10" fill="var(--brand)"/>
    <text x="781" y="64" font-size="11" font-weight="700" fill="#ffffff">9</text>
    <text x="781" y="88" font-size="11" font-weight="600" fill="var(--fg-strong)">Templates</text>
    <text x="781" y="108" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">templates</text>

    <rect x="838" y="38" width="82" height="84" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="879" y="68" font-size="12" font-weight="600" fill="var(--fg-strong)">Verdict</text>
    <text x="879" y="90" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">exit 0</text>
    <text x="879" y="108" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">or 2</text>

    <text x="421" y="144" font-size="10.5" fill="var(--fg-muted)">warns, fails with --strict</text>
  </g>
  <line x1="824" y1="80" x2="835" y2="80" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
</svg>
</figure>

| Phase | `--only` | Checks that |
|-------|----------|-------------|
| [1. Configuration](#phase-1-configuration) | `config` | The feature selection satisfies the UVL model |
| [2. Compatibility](#phase-2-compatibility) | `compat` | The features' contracts do not collide, and every version floor holds |
| [3. Dependencies](#phase-3-dependencies) | `deps` | A feature imports another only when the model says it depends on it |
| [4. Refinement](#phase-4-refinement) | `refinement` | The refiners agree with each other and with their bases |
| [5. Menus](#phase-5-menus) | `menus` | Every key of `[tool.splent.layout.menu]` has a menu entry |
| [6. Parameters](#phase-6-parameters) | `params` | Every value of `[tool.splent.config]` fits its feature's schema, and every scheduled job can run |
| [7. Frontend](#phase-7-frontend) | `frontend` | Each feature's bundle finds on the page what it needs, and ships only what it may |
| [8. Security](#phase-8-security) | `security` | No feature builds SQL or markup from a variable string, or has a template that runs inline code |
| [9. Templates](#phase-9-templates) | `templates` | The product's own templates run on the framework it pins, and follow the originals they were copied from |

Phase 5 only warns, unless you pass `--strict` or the app would refuse the menu table.

---

## Variants

| You want | Run |
|----------|-----|
| One phase, while you fix it | `splent product:validate --only params` |
| To fail on menu warnings, as in CI | `splent product:validate --strict` |
| To try another selection | `splent product:validate --only config --features auth,profile,notes --print-config` |

`product:derive`, `product:build` and `product:release` already run phases 1 and 2, the product part of phase 4 and the errors of phases 6 and 7. They stop on an error.

### A candidate pyproject or model
{: #a-candidate-pyproject-or-model }

```bash
splent product:validate --pyproject <candidate.toml>
splent product:validate --model <candidate.uvl>
```

`--pyproject` validates another `pyproject.toml`, such as your next pins, in every phase. The releases it pins must already be in the cache.

`--model` validates against another UVL model, such as the next version of the line, in phases 1, 3, 4 and 6. The model's working copy is left alone.

---

## Fixing what it reports

### Fixing an unsatisfiable selection

```
     ❌ Configuration is NOT satisfiable under UVL constraints
        the constraint notes_most_tagged => notes_tags does not hold: notes_most_tagged is selected, notes_tags is not
```

Add the feature the rule asks for, or remove the one that needs it. [`product:missing`](/cli/product/missing) lists what the model requires and your product lacks.

### Fixing a version floor

```
     ❌ [requires] reports requires notes>=1.20.0, but the product pins notes at v1.19.0. Pin a release of notes that satisfies it.
```

Pin a newer release of the required feature.

### Fixing colliding refiners

```
     ❌ [duplicate-override] splent_feature_bundles and splent_feature_sales both override the template shop/list.html of splent_feature_shop. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(bundles & sales).
```

Do one of the two things the message says.

### Fixing a menu key with no entry

```
     ⚠️  noets (hide) has no entry: no feature of the product registers it
```

The key in `[tool.splent.layout.menu]` is misspelt or belongs to a feature that left the product, and [hides nothing](/framework/menus-and-shells#the-products-hide-and-order). Fix it or remove it.

Phase 5 builds your app to find the entries. When the CLI container lacks a package your features need, it uses the product's web container, so start it with `splent product:up --dev`.

### Fixing a parameter value

```
     ❌ NOTES_MAX_ATTACHMENT_SIZE (notes): expected a size (100M, 1G or a number of bytes), got '20 megas'
```

Make the value fit the feature's [schema](/foundations/feature-settings#typed-parameters). Never put a secret in `pyproject.toml`. Set it in the deployment's `.env`.

### Fixing a frontend finding

```
     ❌ [F-PEER-RANGE] wizard needs bootstrap ^5.3.0 (peerDependency); my_first_app provides 5.2.0.
```

A feature with [`frontend/`](/cli/feature/compile#a-feature-with-frontend) needs something your page does not provide. Declare what your shell provides in your product's `package.json`. Without it, the shell is read from `src/<product>/static/js/app.js`.

```json
{
  "name": "my_first_app",
  "splent": {
    "schema": 1,
    "provides": {
      "bootstrap":     { "kind": "lib",   "global": "bootstrap", "version": "5.2.0" },
      "bootstrap-css": { "kind": "css",   "version": "5.2.0" },
      "icons":         { "kind": "icons", "set": "feather" }
    }
  }
}
```

The other codes are in [Phase 7](#phase-7-frontend).

### Fixing a security finding

```
     ❌ notes  routes.py:42 [sql-from-string] text() takes SQL built with an f-string
        Bind the values, text("... WHERE id = :id").bindparams(id=value), or use the ORM.
```

The fix is printed under each finding.

```python
# Refused
db.session.execute(text(f"SELECT id FROM notes WHERE title = '{title}'"))
return Markup(f'<a href="{url}">{name}</a>')

# Fine
db.session.execute(
    text("SELECT id FROM notes WHERE title = :title"), {"title": title}
)
return Markup('<a href="{}">{}</a>').format(url, name)
```

To sort by a column the request names, map the names it may use to columns.

```python
from splent_framework.security import sort_by

notes = sort_by(
    Note.query,
    request.args.get("sort"),
    {"title": Note.title, "created": Note.created_at},
)
```

In a template, bind events and run code from the feature's JavaScript. A `<script>` that must stay inline takes the request's nonce.

{% raw %}
```html
<script nonce="{{ csp_nonce() }}">window.notes = {{ notes | tojson }};</script>
```
{% endraw %}

When you have reviewed a line and know it is safe, allow the rule on it.

{% raw %}
```python
conn.execute(text(f"DROP TABLE {quote(name)}"))  # splent: allow sql-from-string
```

```html
<a href="javascript:history.back()">Back</a>{# splent: allow javascript-url #}
```
{% endraw %}

[`feature:security`](/cli/feature/security) lists the findings of one feature.

---

## Reference

| Option | Description |
|--------|-------------|
| `--only PHASE` | Run one phase |
| `--strict` | Fail on what phase 5 warns about |
| `--pyproject PATH` | Validate this `pyproject.toml`, in every phase |
| `--model FILE` | Validate against this UVL model, in phases 1, 3, 4 and 6 |
| `--features "a,b"` | Check this list in phase 1, instead of your `pyproject.toml` |
| `--print-config` | Print the 0/1 assignment the solver received in phase 1, parameter nodes included |

It needs a selected product (`SPLENT_APP`). Phase 5 needs an app that builds here or in the product's web container, when the menu table names keys. Phase 7 needs no Node or network.

Each feature is read from the copy the app would load, the editable checkout or the snapshot of the pinned release. A feature with no local copy is reported as not checked, so a CI job runs `product:resolve` first.

### Phase 1. Configuration
{: #phase-1-configuration }

A feature is selected when your product lists it in `features`, or in `features_dev` or `features_prod` for the current `SPLENT_ENV` (`dev` when unset). A node without a package is also selected when a [parameter](/foundations/feature-settings#in-the-feature-model) selects it from your value, or when it is the ancestor of a selected one.

| Line under the verdict | When |
|------------------------|------|
| `the constraint <c> does not hold: ...` | A cross-tree constraint is broken. When it compares numbers, their values are said |
| `<child> is mandatory under <parent> and is not selected` | A mandatory feature is missing |
| `<child> is selected and its parent <parent> is not` | A feature is listed without its parent |
| `<group> (alternative group: ...) has ...` | None, or more than one, is selected |
| `<group> (or-group: ...) has no selected child` | None is selected |

### Phase 2. Compatibility
{: #phase-2-compatibility }

| Finding | Result |
|---------|--------|
| Two features register the same route or blueprint name | Error |
| A pinned release below a [version floor](#version-floors) | Error |
| A feature with `env = "dev"` in `features` or `features_prod`, or `env = "prod"` in `features_dev` | Error |
| A feature's services on `splent_network` instead of `${SPLENT_NETWORK:-splent_network}` | Error |
| A feature named after a product, such as `auth_acmehub` | Warning |

#### Version floors
{: #version-floors }

A contract may require `notes>=1.20.0` (see [Version floors in a contract](/cli/feature/contract#version-floors)). The specifier must be PEP 440. A leading `v` is dropped, and pre-releases count.

| The required feature is | Result |
|-------------------------|--------|
| Pinned at a version that meets it | Nothing |
| Pinned at a version that does not | Error |
| Pinned at a branch, such as `main` | Warning |
| Editable, below the floor or with no version | Warning |
| Missing | Reported as missing, if required |

### Phase 3. Dependencies
{: #phase-3-dependencies }

A feature that uses another without a UVL dependency on it is an error.

| Where | What counts as a use |
|-------|-------------|
| `.py` files | `from splent_io.splent_feature_<x> ...` or `import splent_io.splent_feature_<x>` |
| `.html` templates | `url_for('<x>.endpoint', ...)`, where `<x>` is another feature's short name |

These are allowed without a dependency.

- An import under a `try` that tolerates `ImportError`, or under an `if` that asks whether the product has the feature.
- Any use of a feature listed in the contract's `requires.features_optional`.
- Anything in a feature's `tests/` folders.

| Verdict | Meaning | What to do |
|---------|---------|------------|
| `UNDECLARED` | The model has no constraint between the two | Add `A => B` with [`spl:add-constraints`](/cli/spl/add-constraints), or remove the use |
| `INVERTED` | The model says the opposite, `B => A` | Move the code to the feature that may depend on the other |

### Phase 4. Refinement
{: #phase-4-refinement }

This phase applies the [rules the app applies at start](/foundations/extensibility/validation#collisions-between-refiners) without running any feature.

| Finding | Result |
|---------|--------|
| A collision between your product's refiners | Error |
| A declaration the app would refuse | Error |
| Two refiners of the SPL that collide and that the model allows together | Warning, with the constraint to add |

An attribute a mixin adds only under a runtime condition can show as a collision the app would not raise.

### Phase 5. Menus
{: #phase-5-menus }

| Finding | Default | `--strict` |
|---------|---------|------------|
| A key no feature registers | Warning | Error |
| A key not checked, since a feature that may register it has no local copy | Warning | Error |
| The app could not be built | Warning | Error |
| A key only `features_dev` or `features_prod` registers | Note | Note |
| A table the app refuses | Error | Error |

The app is built for the current `SPLENT_ENV`, and a build over five minutes is given up.

### Phase 6. Parameters
{: #phase-6-parameters }

| Finding | Result |
|---------|--------|
| A value the schema refuses, or a `template` nobody ships | Error |
| A `required` key bound at `derivation` that the product does not set | Error |
| A `required` key bound at `deploy` that no `docker/.env.*.example` sets | Warning |
| A `secret` in `pyproject.toml` | Error |
| A schema that cannot be used | Error |
| A key no selected feature declares | Error when every feature has a schema, else a warning |
| A key of a feature's own `[tool.splent.config]` that its schema leaves out | Warning |
| A key of a feature without a schema | Note |
| A `uvl = true` parameter, or one of its choices, with no node in the model | Warning |
| A model node for a key or value no schema declares | Warning |
| A [scheduled job](/framework/schedule) whose command its feature lacks, or whose cron cannot be read | Error |
| An entry of the product's `[tool.splent.schedule]` that names no job, or cannot be read | Error |

### Phase 7. Frontend
{: #phase-7-frontend }

| Code | Result | When |
|------|--------|------|
| `F-PEER-MISSING` | Error | A peer or a shell capability nothing provides |
| `F-PEER-RANGE` | Error | A peer provided out of its range |
| `F-CONSUMES-RANGE` | Error | A consumed API its provider does not provide in range |
| `F-PROVIDER-DUP` | Error | Two providers of one name |
| `F-SINGLETON-BUNDLED` | Error | A bundle ships a singleton the shell or another bundle ships |
| `F-LICENSE` | Error | A licence the feature may not ship, unless [excepted](/cli/feature/release#licences-and-audit) |
| `F-LICENSE-REVIEW` | Warning | A licence to review |
| `F-DIST-MISSING`, `F-DIST-STALE` | Error | A release whose bundle is missing or does not match its manifest |
| `F-DIST-STALE` | Warning | A working copy built before its sources changed |
| `F-GLOBAL-UNDECLARED` | Error | A template uses a page global its feature does not declare |
| `F-LEGACY` | Warning | A feature without `frontend/`. `splent feature:frontend-init` moves it |
| `F-CDN` | Error | A feature with `frontend/` loads from another origin. Ship it as an npm dependency or in `splent.vendored`. A host the feature asks for in `splent.csp` is fine. A warning in legacy features and product templates |
| `F-CSP-UNAPPROVED` | Warning | A [CSP source](/framework/configuration#content-security-policy-per-page) asked for and not approved, or approved for a feature the product does not have |
| `F-CSP-ASKED-IN-CODE` | Info | A source approved for a feature whose `splent.csp` does not ask for it. The page gets it when the feature asks from its code with `csp.ask` |
| `F-CSP-FORBIDDEN` | Error | A CSP source the policy never takes, or a malformed `[tool.splent.csp]` |

### Phase 8. Security
{: #phase-8-security }

| The feature is | A finding is |
|----------------|--------------|
| Editable | An error |
| Pinned to a release | A warning, because only a later release fixes it |

[`feature:release`](/cli/feature/release#security) refuses a feature with any finding. The phase reads each feature's Python and its `.html`, `.j2`, `.xml` and `.svg` files under `templates/`, and leaves its tests out.

{% raw %}
| Rule | Finding |
|------|---------|
| `sql-from-string` | The SQL of `text()`, `execute()`, `exec_driver_sql()` or `literal_column()`, or a string given to `filter()`, `where()`, `order_by()` or `having()`, built with an f-string, `%`, `+` or `format()` from a value that is not a literal |
| `markup-from-string` | `Markup()` of a string built that way from a value not wrapped in `escape()`. `Markup("...").format()` escapes, so it is fine |
| `template-from-string` | `render_template_string()` of a template that is not a literal |
| `autoescape-off` | `{% autoescape false %}` |
| `inline-handler` | An event handler attribute, such as `onclick=` |
| `inline-script` | A `<script>` with code and no `src` or `nonce`. A data block, such as `type="application/json"`, is fine |
| `javascript-url` | An `href`, `src`, `action` or `formaction` that starts with `javascript:` |
{% endraw %}

A module-level constant, a pick from a constant mapping and a local name only ever bound to a literal or one of those count as literals.

{% raw %}
| Exception | Holds on |
|-----------|----------|
| `# splent: allow <rule>` | Any line of the Python statement |
| `{# splent: allow <rule> #}` | The template line, or the line its tag starts on |
{% endraw %}

### Phase 9. Templates
{: #phase-9-templates }

It reads the templates under `src/<product>/templates/`.

| Finding | Is |
|---------|----|
| A template calls a function that the `splent_framework` pinned in `[tool.splent.runtime]` does not have, such as `feature_style()` before 1.28.0 | An error. That page answers 500 on the server, even if it works in development |
| A copy whose original [has changed since](/cli/product/override#when-the-original-changes) | A warning |
| A copy that does not say which version it came from | A warning. Compare it with the original and run [`product:override --reviewed`](/cli/product/override) |

A name the template sets itself, or tests with `is defined`, is not reported. A build or a deploy stops on the error too.
