---
layout: default
title: feature:attach
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/attach
nav_order: 6
---

# feature:attach
{: .no_toc }

Pins a released version of a feature in the selected product. It fetches that version into the cache when it is not there, declares `<feature>@<version>` in the product's `pyproject.toml`, links it under `features/` and installs it in the running web container, so the app picks it up without a restart or a `product:derive`.

<figure class="splent-figure">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="fatt-fig-title">
  <title id="fatt-fig-title">What feature:attach fetches and what it changes in the product</title>
  <defs>
    <marker id="fatt-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">SOURCE</text>
  <text x="260" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRODUCT</text>
  <text x="590" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">RUNNING APP</text>

  <rect x="20" y="40" width="200" height="56" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="120" y="63" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Forge</text>
  <text x="120" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the release tag</text>
  <line x1="120" y1="98" x2="120" y2="124" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fatt-arrow)"/>
  <text x="130" y="116" font-size="11.5" fill="var(--fg-muted)">cloned if missing</text>

  <rect x="20" y="128" width="200" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="120" y="152" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Feature cache</text>
  <text x="120" y="176" text-anchor="middle" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">.splent_cache/features/</text>
  <text x="120" y="194" text-anchor="middle" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">&lt;ns&gt;/&lt;feature&gt;@&lt;version&gt;/</text>
  <text x="120" y="214" text-anchor="middle" font-size="12" fill="var(--fg-muted)">read-only</text>

  <rect x="260" y="40" width="290" height="244" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="278" y="64" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">&lt;product&gt;/</text>
  <rect x="276" y="80" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="103" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="290" y="122" font-size="12" fill="var(--fg-muted)">the entry, pinned to the version</text>
  <rect x="276" y="148" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="171" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">features/&lt;ns&gt;/&lt;feature&gt;@&lt;version&gt;</text>
  <text x="290" y="190" font-size="12" fill="var(--fg-muted)">a symlink to the cached copy</text>
  <rect x="276" y="216" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="239" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent.manifest.json</text>
  <text x="290" y="258" font-size="12" fill="var(--fg-muted)">declared, mode pinned</text>

  <line x1="274" y1="176" x2="224" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fatt-arrow)"/>
  <line x1="552" y1="176" x2="586" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fatt-arrow)"/>

  <rect x="590" y="128" width="150" height="96" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="665" y="156" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Web container</text>
  <text x="665" y="180" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">pip install -e</text>
  <text x="665" y="202" text-anchor="middle" font-size="12" fill="var(--fg-muted)">then Flask reloads</text>
</svg>
<figcaption>The product links to a read-only snapshot of the release in the cache, fetched from the forge the first time.</figcaption>
</figure>

---

## Example

```bash
splent feature:attach splent-io/splent_feature_dashboard v1.2.0
```

A feature whose contract declares `env = "dev"` goes to `features_dev` on its own.

```
$ splent feature:attach drorganvidez/fake_users v0.3.1
  scope    contract declares env=dev → features_dev
  fake_users@v0.3.1 attached (dev only)
  done.
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Declare it in `features_dev`, for development only. |
| `--prod` | Declare it in `features_prod`, for production only. |

Without either, `[tool.splent.contract].env` in the feature's `pyproject.toml` decides when it is set. Otherwise a feature the product already declares keeps the list or lists it is in, so a new version of a dev-only feature stays in `features_dev`, and a new one goes to `features`, for every environment.

---

## What it does

1. **Fetches the version** with [`feature:clone`](/cli/feature/clone) when `.splent_cache` does not have it yet, printing `<feature>@<version> is not in the cache yet, fetching it.`
2. **Picks the list**, as described under [Options](#options).
3. **Writes** `<namespace>/<feature_name>@<version>` to that list in the product's `pyproject.toml`, in the namespace spelling the product already uses (`splent-io` or `splent_io`). Any other declaration of the feature, another version, spelling or list, is replaced together with its symlink. A new version takes the old one's place in a list that already declares the feature, so it stays next to its neighbours and the comment above them (CLI 1.45 and later; before, it went to the end of the list); a list the feature is new to gets it at the end.
4. **Records the PyPI name** in `[tool.splent.distributions]` when the version was published under a [PyPI name of its own](/cli/feature/release#a-pypi-name-of-your-own), so the production image knows what to install. A feature published under its own name writes nothing there.
   ```toml
   [tool.splent.distributions]
   splent_feature_notes = "splent-feature-notes-alice"
   ```
5. **Links** `<product>/features/<namespace>/<feature_name>@<version>` to the cached copy.
6. **Records** the feature in `splent.manifest.json` as `declared`, mode `pinned`.
7. **Reinstalls** it with `pip install -e` in the web container, which reloads Flask. pip runs as the image's user, root in a development image, since the image's site-packages are root's, and writes the egg-info into the snapshot. Every file root then owns under the feature's link is given to the uid and gid that own the workspace, so you can still release the feature or remove the snapshot. A workspace that root owns is left as it is, and a failure only warns.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended.

A product that keeps a deploy bundle gets `deploy/`, `splent.contracts.json` and `docker/spl/` written again for the new pin, see [After a pin changes](/cli/product/build#after-a-pin-changes).

`feature:release --attach` and `feature:install --pinned` attach the same way. [`feature:detach`](/cli/feature/detach) and [`feature:remove`](/cli/feature/remove) drop the `[tool.splent.distributions]` entry.

## Special cases

- **No such version on the forge.** It prints `<feature> has no version <version> on the forge, so there is nothing to attach.`, suggests `splent feature:versions <feature>` and exits 1 before writing anything.
- **Already attached at that version and list.** It prints `<short>@<version> already in <list>.` and changes no declaration.
- **An edit that cannot be made exactly.** It writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any symlink or manifest entry changes.

## Requirements

- A selected product (`SPLENT_APP`, see [`product:select`](/cli/product/select)).
- The version in `.splent_cache`, or tagged on the forge so it can be cloned.

## See also

- [`feature:add`](/cli/feature/add). Add the editable copy instead
- [`feature:detach`](/cli/feature/detach). Undo this command
- [`feature:status`](/cli/feature/status). Check the feature's state
- [`product:resolve`](/cli/product/resolve). Install every declared feature
