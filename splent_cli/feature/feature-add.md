---
layout: default
title: feature:add
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/add
nav_order: 4
---

# feature:add
{: .no_toc }

Links a feature you are developing, the editable copy at the workspace root, into the selected product. It declares the feature in the product's `pyproject.toml`, links it under `features/` and installs it in the running web container, so the app picks it up without a restart or a `product:derive`.

<figure class="splent-figure">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="fadd-fig-title">
  <title id="fadd-fig-title">What feature:add changes in the product</title>
  <defs>
    <marker id="fadd-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">SOURCE</text>
  <text x="260" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRODUCT</text>
  <text x="590" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">RUNNING APP</text>

  <rect x="20" y="128" width="200" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="120" y="156" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Workspace root</text>
  <text x="120" y="180" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">&lt;feature&gt;/</text>
  <text x="120" y="202" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the copy you edit</text>

  <rect x="260" y="40" width="290" height="244" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="278" y="64" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">&lt;product&gt;/</text>
  <rect x="276" y="80" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="103" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="290" y="122" font-size="12" fill="var(--fg-muted)">the entry, in a features list</text>
  <rect x="276" y="148" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="171" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">features/&lt;ns&gt;/&lt;feature&gt;</text>
  <text x="290" y="190" font-size="12" fill="var(--fg-muted)">a symlink to the copy</text>
  <rect x="276" y="216" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="239" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent.manifest.json</text>
  <text x="290" y="258" font-size="12" fill="var(--fg-muted)">declared, mode editable</text>

  <line x1="274" y1="176" x2="224" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fadd-arrow)"/>
  <line x1="552" y1="176" x2="586" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fadd-arrow)"/>

  <rect x="590" y="128" width="150" height="96" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="665" y="156" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Web container</text>
  <text x="665" y="180" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">pip install -e</text>
  <text x="665" y="202" text-anchor="middle" font-size="12" fill="var(--fg-muted)">then Flask reloads</text>
</svg>
<figcaption>The product links to the copy at the workspace root, so every edit you make there is what the app runs.</figcaption>
</figure>

---

## Example

```bash
splent feature:add splent-io/splent_feature_dashboard
```

A feature whose contract declares `env = "dev"` goes to `features_dev` on its own.

```
$ splent feature:add drorganvidez/fake_users
  scope    contract declares env=dev → features_dev
  fake_users added to features_dev (dev only)
  done.
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Declare it in `features_dev`, for development only. |
| `--prod` | Declare it in `features_prod`, for production only. |

Without either, `[tool.splent.contract].env` in the feature's `pyproject.toml` decides when it is set. Otherwise a feature the product already declares keeps the list or lists it is in, and a new one goes to `features`, for every environment.

---

## What it does

1. Checks that the feature exists at the workspace root, `<workspace>/<feature_name>/`.
2. Picks the list, as described under [Options](#options).
3. Writes `<namespace>/<feature_name>` to that list in the product's `pyproject.toml`, in the namespace spelling the product already uses (`splent-io` or `splent_io`). Any other declaration of the feature, a pinned version or another list, is replaced together with its symlink and manifest entry.
4. Links `<product>/features/<namespace>/<feature_name>` to the copy at the workspace root, with a relative symlink.
5. Records the feature in `splent.manifest.json` as `declared`, mode `editable`.
6. Reinstalls it with `pip install -e` in the web container, which reloads Flask.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended.

## Special cases

- **Already declared in that list.** It prints `<short> already in <list>.` and changes nothing.
- **An edit that cannot be made exactly.** It writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any symlink or manifest entry changes.

## Requirements

- A selected product (`SPLENT_APP`, see [`product:select`](/cli/product/select)).
- The feature at the workspace root. Create it first with [`feature:create`](/cli/feature/create).

## See also

- [`feature:attach`](/cli/feature/attach). Add a released version instead
- [`feature:remove`](/cli/feature/remove). Undo this command
- [`feature:status`](/cli/feature/status). Check the feature's state
- [`product:resolve`](/cli/product/resolve). Recreate every symlink of the product
