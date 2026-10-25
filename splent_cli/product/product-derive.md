---
layout: default
title: product:derive
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/derive
nav_order: 7
---

# product:derive
{: .no_toc }

Derives the product in one command. It checks that the configuration is valid, then resolves, configures, builds and starts the product, in development or in production. A product that does not pass the checks is never derived.

{: .warning }
> The first run takes several minutes. It builds the web image, pulls `mariadb`, installs every feature, runs the migrations and starts the server. Later runs reuse Docker's cache and are much faster.

<figure class="splent-figure">
<svg viewBox="0 0 760 282" role="img" aria-labelledby="pdv-fig-title">
  <title id="pdv-fig-title">The pre-flight checks, then the dev or the prod pipeline</title>
  <defs>
    <marker id="pdv-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRE-FLIGHT</text>
  <rect x="20" y="38" width="165" height="230" rx="12" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <g font-size="12.5" fill="var(--fg-strong)">
    <text x="34" y="70">pyproject sanity</text>
    <text x="34" y="108">SAT on the model</text>
    <text x="34" y="146">contracts, refiners</text>
    <text x="34" y="184">feature readiness</text>
    <text x="34" y="240">ports</text>
  </g>
  <text x="34" y="201" font-size="11" fill="var(--fg-muted)">with --prod only</text>

  <path d="M 187 153 H 199 V 70 H 211" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <path d="M 187 153 H 199 V 220 H 211" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>

  <text x="215" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">WITH --dev</text>
  <g text-anchor="middle">
    <rect x="215" y="38" width="95" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="262" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">resolve</text>
    <text x="262" y="86" font-size="11" fill="var(--fg-muted)">link features</text>
    <rect x="324" y="38" width="95" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="371" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">env</text>
    <text x="371" y="86" font-size="11" fill="var(--fg-muted)">write the .env</text>
    <rect x="433" y="38" width="95" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="480" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">up</text>
    <text x="480" y="86" font-size="11" fill="var(--fg-muted)">start stacks</text>
    <rect x="542" y="38" width="95" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="589" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">run</text>
    <text x="589" y="86" font-size="11" fill="var(--fg-muted)">entrypoint</text>
    <rect x="651" y="38" width="95" height="64" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="698" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">port</text>
    <text x="698" y="86" font-size="11" fill="var(--fg-muted)">print the URL</text>
  </g>
  <line x1="312" y1="70" x2="321" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <line x1="421" y1="70" x2="430" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <line x1="530" y1="70" x2="539" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <line x1="639" y1="70" x2="648" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>

  <text x="215" y="176" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">WITH --prod</text>
  <g text-anchor="middle">
    <rect x="215" y="188" width="168" height="64" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="299" y="216" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">resolve --prod</text>
    <text x="299" y="236" font-size="11" fill="var(--fg-muted)">the pinned releases</text>
    <rect x="397" y="188" width="168" height="64" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="481" y="216" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">build</text>
    <text x="481" y="236" font-size="11" fill="var(--fg-muted)">bundle and image</text>
    <rect x="579" y="188" width="168" height="64" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="663" y="216" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">deploy</text>
    <text x="663" y="236" font-size="11" fill="var(--fg-muted)">the image just built</text>
  </g>
  <line x1="385" y1="220" x2="393" y2="220" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <line x1="567" y1="220" x2="575" y2="220" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
</svg>
<figcaption>Each box on the right is a product command. A failed check or step stops the derivation.</figcaption>
</figure>

---

## Example

```bash
splent product:derive --dev
```

```
  Deriving my_first_app (dev)

  validate UVL configuration is satisfiable
  contract no conflicts detected
  refiners no collisions detected (0 refiners)
  ports    no conflicts detected

  sync     resolving feature symlinks...
  ...
  env      generating .env files
  env      merging .env files
  up       starting containers
  run      launching application
  ...

  Product:  my_first_app
  Env:      dev
  Port:     5591 -> 5000

  URL: http://localhost:5591

  my_first_app (dev) derived successfully.
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Derive for development. |
| `--prod` | Derive for production, with `product:resolve --prod`, `product:build` and `product:deploy --image <product>:latest`. |
| `--skip-validate` | With `--dev` only: derive although pre-flight phases 1 and 2 fail (see [below](#deriving-past-a-failed-pre-flight)). Refused with `--prod`. |

`--dev` or `--prod` is required.

---

## What it does

1. **Runs the pre-flight checks** (see [below](#pre-flight-checks)). Errors stop the derivation, warnings and info findings do not.
2. **Checks the ports** (see [below](#port-check)).
3. **Runs the pipeline** of the mode, one product command per step. A failed step prints `Derivation stopped: <command> failed.` and exits with that step's code.

| Step | `--dev` | `--prod` |
|------|---------|----------|
| 1 | `product:resolve --dev --strict` links the base and `features_dev` features, cloning a pinned one that is not cached | `product:resolve --prod --strict` clones the pinned releases into the cache and links them |
| 2 | `product:env --generate --all --dev` writes the `.env` files of the product and its features | [`product:build`](/cli/product/build) writes the bundle and builds the image, with its pre-flight skipped since the derive just ran it |
| 3 | `product:env --merge --dev` merges them into the product's `.env` | [`product:deploy --image <product>:latest`](/cli/product/deploy#running-a-published-image) starts production on the image the build just made, even when the bundle names a published one |
| 4 | `product:up --dev` starts every stack | |
| 5 | `product:run --dev` runs the entrypoint in the main container | |
| 6 | `product:port` prints the ports and the URL | |

`product:resolve` fails when a pinned feature cannot be cloned or an editable one is not found. In prod it comes before the build because the build [refuses releases that are not resolved](/cli/product/build#pre-flight-checks).

### Pre-flight checks
{: #pre-flight-checks }

| Phase | Checks | Runs |
|-------|--------|------|
| 0. pyproject sanity | No feature twice across `features`, `features_dev` and `features_prod`, consistent namespaces (`splent_io` against `splent-io`), and an SPL named by `[tool.splent].spl` or `[tool.splent.uvl]`. A failure here skips the other phases | Always |
| 1. SAT | The selection of the mode (base plus `features_dev` or `features_prod`) satisfies the UVL model | Always |
| 2. Contracts and refiners | No ERROR-level collision between the features' contracts (routes, blueprint names), then the product part of the [refinement phase](/cli/product/validate#phase-4-refinement) of `product:validate`, since colliding refiners would stop the app at boot | Always |
| 3. Feature readiness | Every prod feature is versioned, and on PyPI or tagged on the forge | `--prod` |

`splent product:validate` shows the same checks without deriving.

### Deriving past a failed pre-flight
{: #deriving-past-a-failed-pre-flight }

A product that needs a change of its line's model, before the model is published, fails the pre-flight, and up to CLI 1.44 the only way on was to run each step of the pipeline by hand. `--dev --skip-validate` derives it all the same: the checks run and print their findings, a warning says the product is not a valid product of its line as it stands, and the pipeline goes on. The port check still stops it. A production derivation is always a valid product, so `--prod --skip-validate` is refused. Check the change of the model first with [`product:validate --model`](/cli/product/validate#a-candidate-pyproject-or-model), and publish it before any release: the product's CI runs the same validation.

```
  WARNING  --skip-validate: the checks above failed and the derivation goes on.
           filehub_splent is NOT a valid product of its line as it stands. Development only:
           fix the selection or publish the model before any release, as its CI will refuse it.
```

### Port check
{: #port-check }

When a port is taken by another container, the command lists the blocking containers, tags each as `dev` or `prod`, suggests a fix (such as `run 'splent product:down --prod' to stop the production deployment first`) and offers to stop and remove them. Declining stops the derivation.

| Mode | Ports read from | Not a conflict |
|------|-----------------|----------------|
| `--dev` | The product's dev stacks | The product's own `<product>_dev` project and its feature projects, which Compose reuses, so re-deriving a running or half-derived product works |
| `--prod` | `deploy/docker-compose.yml` with `deploy/.env`, or `docker/docker-compose.prod.yml` while the bundle does not exist | The product's own `<product>_deploy` project, which a redeploy replaces |

With neither compose file the check prints `ports    no compose file yet, product:build will generate it` and moves on.

---

## Special cases

- **A failed pre-flight.**
  ```
    validate UVL configuration is NOT satisfiable
             run 'splent product:validate' to inspect

    Pre-flight checks failed. Fix the issues above before deriving.
  ```
- **Colliding refiners.** One line per conflict, with its code.
  ```
    refiners [attribute-twice] splent_feature_editions and splent_feature_seasons both add edition_id to the model Event of splent_feature_events. Rename it in one of the mixins, or declare them incompatible in the UVL with !(editions & seasons).
             run 'splent product:validate' to inspect
  ```
  A refinement declaration the boot would reject prints `  refiners <error>` the same way.
- **A feature with no local copy** is not checked, and named in `  refiners not checked, no local copy of <names>`, which does not stop the derivation.
- **The refiner check crashes.** It prints `  refiners check crashed: <error>` and the derivation stops.

## Requirements

- A selected product (`SPLENT_APP`) with `pyproject.toml` and a `docker/` directory.
- Docker.
- The product's SPL model, in a working copy (`splent_spl_<name>/`), in the cache (`.splent_cache/spls/`), or pinned by DOI in `[tool.splent.spl_model]`, from which the pre-flight downloads it (see [`spl:pin`](/cli/spl/pin)). `[tool.splent.uvl]` is accepted too.

## See also

- [`product:validate`](/cli/product/validate) runs the checks without deriving.
- Each step can be run on its own for finer control.
