---
layout: default
title: feature:install
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/install
nav_order: 1
---

# feature:install
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:install` puts a feature in your product. It fetches the feature and what it requires, registers it, merges its environment variables and starts its services.

| Mode | You get | Command |
|------|---------|---------|
| Pinned | A release, in `.splent_cache` | `splent feature:install splent-io/splent_feature_notes --pinned` |
| Editable | A copy you can change, at the workspace root | `splent feature:install splent-io/splent_feature_notes --editable` |

Without either option, it asks.

```bash
splent feature:install splent-io/splent_feature_notes
```

```
  Install as (editable, pinned) [pinned]: pinned

  installing notes (pinned)
  version  fetching available versions...

    1)  v1.3.0 (latest)
    2)  v1.2.0

  Select version [1]: 1
  version  selected v1.3.0
  cache    notes@v1.3.0 already cached
  attach   notes@v1.3.0
  env      generate + merge

  notes installed.
```

<figure class="splent-figure">
<svg viewBox="0 0 760 146" role="img" aria-labelledby="fi-fig-title">
  <title id="fi-fig-title">The steps feature:install runs</title>
  <defs>
    <marker id="fi-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <g text-anchor="middle">
    <rect x="20" y="20" width="128" height="72" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="84" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Fetch</text>
    <text x="84" y="72" font-size="11" fill="var(--fg-muted)">version and clone</text>
    <rect x="168" y="20" width="128" height="72" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="232" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Dependencies</text>
    <text x="232" y="72" font-size="11" fill="var(--fg-muted)">missing ones first</text>
    <rect x="316" y="20" width="128" height="72" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="380" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Register</text>
    <text x="380" y="72" font-size="11" fill="var(--fg-muted)">attach or add</text>
    <rect x="464" y="20" width="128" height="72" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="528" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Env merge</text>
    <text x="528" y="72" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">product:env</text>
    <rect x="612" y="20" width="128" height="72" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="676" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Services</text>
    <text x="676" y="72" font-size="11" fill="var(--fg-muted)">the feature's own</text>
  </g>

  <line x1="150" y1="56" x2="164" y2="56" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fi-arrow)"/>
  <line x1="298" y1="56" x2="312" y2="56" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fi-arrow)"/>
  <line x1="446" y1="56" x2="460" y2="56" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fi-arrow)"/>
  <line x1="594" y1="56" x2="608" y2="56" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fi-arrow)"/>

  <path d="M 232 94 V 120 H 84 V 98" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#fi-arrow)"/>
  <text x="248" y="124" font-size="11.5" fill="var(--fg-muted)">each missing dependency goes through the same steps first</text>
</svg>
</figure>

---

## Pinned

```bash
splent feature:install splent-io/splent_feature_notes --pinned --version v1.3.0
```

With both options it asks nothing about the mode or the version. The tag is cloned into `.splent_cache` when it is not there, and [`feature:attach`](/cli/feature/attach) pins it. A tag that does not exist installs nothing.

---

## Editable

```bash
splent feature:install splent-io/splent_feature_notes --editable
```

The feature is cloned to the workspace root at its latest tag and switched to `main`, so you can commit and release. [`feature:add`](/cli/feature/add) then links it. A feature already at the workspace root is installed as editable without asking.

---

## When it requires other features
{: #dependency-resolution }

```
  notes_tags requires features not installed in my_first_app:
    - notes

  Install them first? [Y/n]: y
```

It offers to install the features in `[tool.splent.contract.requires].features` that your product lacks, each one with its own requirements. Requirements match by short name, in any of the three feature lists.

A missing feature comes from the first of these that applies.

1. The namespace a product of your workspace declares it under.
2. The namespace of its copy in `.splent_cache` or at the workspace root.
3. `splent-io`.

---

## What else changes

- The new variables reach the product's environment through `product:env --generate` and `--merge`, for the current `SPLENT_ENV` (`dev` by default). See [Env placeholders](/foundations/env-placeholders).
- When the feature has a compose file, its services start. The product is not restarted.
- The product's forge workflows are updated. See [Keeping the workflows in step](/foundations/continuous-delivery#keeping-the-workflows-in-step).

---

## Reference

| Option | Description |
|--------|-------------|
| `--pinned` | Pin a released version. The prompt lists the ten newest tags |
| `--editable` | Clone as an editable copy at the workspace root |
| `--version TEXT` | The version to pin, such as `v1.3.0`. Pinned mode only |
| `--dev` | Declare it in `features_dev` |
| `--prod` | Declare it in `features_prod` |

Without `--dev` or `--prod`, the `env` of the feature's contract decides.

| Message | Exit | What to do |
|---------|------|------------|
| `<feature> has no version <version> on the forge` | 1 | Pick a tag `feature:versions` lists |
| `Could not clone <ns>/<feature> (tried SSH and HTTPS)` | 1 | Check your access to the forge |
| `Could not switch <short> to its main branch.` | 0 | Check out `main` before you commit |
| `Aborted.` | 1 | You declined to install its requirements |
| `Attach failed`, `Add failed`, `Env merge failed` | 1 | Read the error of that inner step |
| `Docker failed: ...` | 0 | The feature is installed. Start its services with `product:up` |

It needs a selected product (`SPLENT_APP`), and access to the forge unless the release is already in `.splent_cache`.

To take a feature out, use [`feature:remove`](/cli/feature/remove). [`feature:clone`](/cli/feature/clone) only downloads one.
