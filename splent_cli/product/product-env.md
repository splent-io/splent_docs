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

Writes the active product's `.env` for one environment. `--generate` creates it from the product's template, and `--merge` rebuilds it with the variables of every feature. [`product:derive`](/cli/product/derive) runs both.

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
<figcaption>A key the product's env template states wins over every feature. Only the two keys the CLI sets win over the template.</figcaption>
</figure>

---

## Example

```bash
splent product:env --generate --all --dev
splent product:env --merge --dev
```

## Options

| Option | Description |
|--------|-------------|
| `--generate` | Create `docker/.env` from the template when it does not exist. An existing one is left alone. |
| `--all` | With `--generate`, also create the env file of every declared feature, with `splent feature:env <feature> --generate`. |
| `--merge` | Rebuild the product's env file from the template and the features. |
| `--dev`, `--prod` | The environment. One is required. |

One of `--generate` and `--merge` is required.

---

## Generate

The template is `docker/.env.<env>.example`, or `docker/.env.example`. Both environments write the same `docker/.env`. Without a template the command prints `product  no .env template found in <docker dir>` and creates nothing.

With `--all`, a feature whose env file cannot be created makes the command print `<n> created, <m> failed` and exit 1, so `product:derive` stops.

## Merge

1. Reads `pyproject.toml` first, so an invalid one leaves the env file as it was.
2. Starts from the product template, `.env.<env>.example`, else `.env.example`, else the existing `.env`. Values edited by hand in `docker/.env` are replaced, so change the template instead.
3. For each declared feature, creates its `docker/.env` from its template when missing, and replaces `__FEATURE_HOST_DIR__` in it with the real host path, for the bind mounts.
4. Adds the feature variables the product's file does not have, shifting port variables by the product's [port offset](/foundations/port-offset).
5. Applies the features' `[tool.splent.config]`, then the product's. A key a feature declares in its [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters) is checked against it and written the way the framework reads it back: a list item with a comma, or a map, as JSON. A value the schema refuses stops the merge, naming the key and the file. A table, a list of tables or a list item with a comma that no schema declares stops it too.
6. Sets `SPLENT_ENV` to the environment and `SPLENT_NETWORK` to the product's own Docker network, derived from its name.
7. Replaces `__PRODUCT__` with the product name, and writes the file.

Steps 5 to 7 apply even when the product declares no features.

### With `--prod`

The merge writes `<product>/deploy/.env`, the settings of the [deploy bundle](/cli/product/deploy#the-deploy-bundle), so it never overwrites the development `docker/.env`.

- An existing `deploy/.env` is merged the way `product:deploy` merges it. Every value you set is kept, and a value you never touched follows the template (see [How deploy/.env is kept](/cli/product/deploy#environment-sync-strategy)). The previous file is saved as `deploy/.env.bak`, the merged template is recorded in `deploy/.env.base`, and the three files are written with mode 0600.
- The optional production settings the file does not set (`SPLENT_TRUSTED_PROXIES`, `GUNICORN_WORKERS`, `GUNICORN_TIMEOUT`, `SPLENT_COOKIE_SECURE`, `SPLENT_IMAGE`, `SPLENT_WEB_PORT`, `SPLENT_DB_PORT`, `MAX_CONTENT_LENGTH`) are appended commented out, with their explanation, as `product:build` and `product:deploy` write them. One you uncommented is kept. See [Environment files](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv).
- The template is the product's `.env.prod.example` merged with the features, not the `deploy/.env.example` that `product:build` writes. A secret written as `<SET>` stays `<SET>` until you, or `product:deploy`, fill it in.
- When `docker/.env.deploy` exists and `deploy/.env` does not, it is moved to `deploy/.env` first, with every value, as `product:deploy` does.

### Values the shell would misread are quoted

A value with whitespace, `#` or a character the shell reads as syntax (`<`, `>`, `|`, `&`, `;`, `(` or `)`) is written double-quoted, as in `ABOUT_NAV_LABEL="Quiénes somos"` or `AUTODEPLOY_SECRET="<SET>"`. Unquoted, a shell sourcing the file would drop every variable after that line, and `product:restart` sources it with bash before it starts the app. docker compose and python-dotenv strip the quotes as the shell does. Plain values stay bare.

A value that starts or ends with a quote is quoted too. Inside the quotes, backslashes and double quotes are escaped (`\\` and `\"`), and reading the file back undoes exactly that, so a value survives any number of rewrites.

---

## Requirements

- A selected product (`SPLENT_APP`) with `pyproject.toml` and a `docker/` directory.
