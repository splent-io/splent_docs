---
layout: default
title: product:env
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/env
nav_order: 6
---

# product:env
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:env` writes your product's `.env` for one environment. [`product:derive`](/cli/product/derive) runs it for you.

```bash
splent product:env --generate --all --dev
splent product:env --merge --dev
```

```
  product .env created from .env.dev.example
  ...
  declared 3 default(s) from feature pyprojects
  ports    adjusted 1 feature port(s) (+591)
  merged   4 feature .env file(s) into product .env
```

| Command | Does |
|---------|------|
| `--generate` | Copies `docker/.env.<env>.example`, or `docker/.env.example`, to `docker/.env`. An existing `docker/.env` is left alone |
| `--generate --all` | Also creates the env file of every declared feature, as `splent feature:env <feature> --generate` does |
| `--merge --dev` | Rebuilds `docker/.env` from the template and the features |
| `--merge --prod` | Writes `deploy/.env` and keeps the values you set there |

With `--all`, when a feature fails the command prints `<n> created, <m> failed` and exits 1.

---

## Merging

<figure class="splent-figure">
<svg viewBox="0 0 760 270" role="img" aria-labelledby="pe-fig-title">
  <title id="pe-fig-title">The layers product:env --merge combines, and the file it writes</title>
  <defs>
    <marker id="pe-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="40" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">LAYERS, THE STRONGEST ON TOP</text>
    <rect x="40" y="38" width="420" height="36" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="56" y="61" font-size="12.5" font-weight="600" fill="var(--fg-strong)">Set by the CLI</text>
    <text x="236" y="61" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">SPLENT_ENV, SPLENT_NETWORK</text>
    <rect x="40" y="82" width="420" height="36" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="56" y="105" font-size="12.5" font-weight="600" fill="var(--fg-strong)">Product env template</text>
    <text x="236" y="105" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">.env.&lt;env&gt;.example</text>
    <rect x="40" y="126" width="420" height="36" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="56" y="149" font-size="12.5" font-weight="600" fill="var(--fg-strong)">Product config</text>
    <text x="236" y="149" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">[tool.splent.config]</text>
    <rect x="40" y="170" width="420" height="36" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="56" y="193" font-size="12.5" font-weight="600" fill="var(--fg-strong)">Feature config</text>
    <text x="236" y="193" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">[tool.splent.config]</text>
    <rect x="40" y="214" width="420" height="36" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="56" y="237" font-size="12.5" font-weight="600" fill="var(--fg-strong)">Feature env templates</text>
    <text x="236" y="237" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">docker/.env.example</text>

  <path d="M 462 144 H 486 V 90 H 506" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pe-arrow)"/>
  <path d="M 462 144 H 486 V 198 H 506" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pe-arrow)"/>

  <text x="510" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">WRITES</text>
  <g text-anchor="middle">
    <rect x="510" y="60" width="230" height="60" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="625" y="86" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">docker/.env</text>
    <text x="625" y="106" font-size="12" fill="var(--fg-muted)">with --dev, rebuilt each time</text>
    <rect x="510" y="168" width="230" height="60" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="625" y="194" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">deploy/.env</text>
    <text x="625" y="214" font-size="12" fill="var(--fg-muted)">with --prod, your values kept</text>
  </g>
</svg>
</figure>

A key set in the product's env template wins over every feature, and only the two keys the CLI sets win over the template. The features' port variables are shifted by the product's [port offset](/foundations/port-offset).

{: .warning }
> `--merge --dev` replaces what you edited by hand in `docker/.env`. Change the template or `[tool.splent.config]` instead.

Values are checked against the feature's [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters). One the schema refuses stops the merge and names the key and the file. So does a table no schema declares.

---

## Merging for production

```bash
splent product:env --merge --prod
```

This writes `deploy/.env`, the settings of the [deploy bundle](/cli/product/deploy#the-deploy-bundle), and never touches `docker/.env`.

- Values you set are kept, and values you never touched follow the template, as in [`product:deploy`](/cli/product/deploy#environment-sync-strategy).
- The previous file is saved as `deploy/.env.bak`. The files are written with mode 0600.
- Optional settings the file does not set, such as `GUNICORN_WORKERS` or `SPLENT_TRUSTED_PROXIES`, are added commented out (see [Environment files](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv)).
- A secret written as `<SET>` stays `<SET>` until you fill it in.

---

## Reference

| Option | Description |
|--------|-------------|
| `--generate` | Create `docker/.env` from the template, when it does not exist |
| `--all` | With `--generate`, also create the env file of every declared feature |
| `--merge` | Rebuild the env file from the template and the features |
| `--dev`, `--prod` | The environment. One is required |

One of `--generate` and `--merge` is required. The command needs a selected product (`SPLENT_APP`) with `pyproject.toml` and a `docker/` directory.

| Message | What to do |
|---------|------------|
| `product  no .env template found in <dir>` | Add `docker/.env.<env>.example`. Nothing was created |
| `No .env template found for <product> (<env>)` | The merge has no template and no `.env` to start from |
| `pyproject.toml not found at <path>` | Run it on a product |
| `You must specify --dev or --prod.` | Pass one |

### Quoted values
{: #values-the-shell-would-misread-are-quoted }

```
ABOUT_NAV_LABEL="Quiénes somos"
AUTODEPLOY_SECRET="<SET>"
```

The merge writes a value in double quotes when it has whitespace, `#`, a quote at either end, or one of `<`, `>`, `|`, `&`, `;`, `(` and `)`. Do the same in a file you write by hand. `product:restart` reads it with bash, which would drop every variable after an unquoted one.
