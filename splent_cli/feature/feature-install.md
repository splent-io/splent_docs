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

## Introduction

`feature:install` is the usual way to put a feature in your product. In one step it fetches the feature, installs what it requires, registers it, merges its environment variables and starts its own services. It asks what it needs to know.

```bash
splent feature:install splent-io/splent_feature_notes
```

```
  Install as (editable, pinned) [pinned]: pinned

  installing notes (pinned)
  version  fetching available versions...

    1)  v1.3.0 (latest)
    2)  v1.2.0
    3)  v1.1.0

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
<figcaption>Pinned mode clones a tag into the cache and attaches it. Editable mode clones to the workspace root and adds it.</figcaption>
</figure>

---

## Installing a release without prompts

```bash
splent feature:install splent-io/splent_feature_notes --pinned --version v1.3.0
```

`--pinned` skips the mode prompt and `--version` the version prompt. The tag is cloned into `.splent_cache` when it is not there, with the line `clone    notes@v1.3.0`, and [`feature:attach`](/cli/feature/attach) pins it.

A tag that does not exist installs nothing.

```
  splent_feature_notes has no version v1.4.0 on the forge, so nothing was installed.
  Run 'splent feature:versions splent_feature_notes' to see the versions that exist.
```

---

## Installing a copy you will edit

```bash
splent feature:install splent-io/splent_feature_notes --editable
```

The feature is cloned to the workspace root at its latest tag, then switched to `main` with its full history, so you can commit and release. [`feature:add`](/cli/feature/add) then links it into the product.

```
  installing notes (editable)
  clone    notes (editable)
  add      notes
  env      generate + merge

  notes installed.
```

A feature already at the workspace root is installed as editable without asking, and is not cloned again.

---

## Installing for one environment

```bash
splent feature:install splent-io/splent_feature_fake_users --editable --dev
```

`--dev` declares it in `features_dev` and `--prod` in `features_prod`. Without either, the `env` of the feature's contract decides.

---

## When it requires other features
{: #dependency-resolution }

Before it registers the feature, the command reads `[tool.splent.contract.requires].features` from its `pyproject.toml`. What your product lacks, it offers to install first.

```
  notes_tags requires features not installed in my_first_app:
    - notes

  Install them first? [Y/n]: y
```

Yes runs `feature:install` for each one, so their own requirements are resolved too. No stops with `Aborted.`

Requirements match by short name, so `notes` matches `splent-io/splent_feature_notes@v1.3.0`. Every list counts, `features`, `features_dev` and `features_prod`.

A missing feature is installed from the namespace a product of your workspace declares it under. Failing that, from the namespace of its copy in `.splent_cache`, then of a copy at the workspace root, then `splent-io`.

---

## What happens after it registers

The new variables go to the product's environment, with `product:env --generate` and `product:env --merge` for the current `SPLENT_ENV`.

A feature with a compose file of its own gets its services started, with the line `docker   starting notes services`. The product is not restarted.

The product's forge workflows follow the new feature, when SPLENT wrote them and nobody edited them since. See [Keeping the workflows in step](/foundations/continuous-delivery#keeping-the-workflows-in-step).

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--pinned` | Pin a released version from the cache |
| `--editable` | Clone as an editable copy at the workspace root |
| `--version TEXT` | The version to pin, such as `v1.3.0`. Pinned mode only |
| `--dev` | Declare it in `features_dev` |
| `--prod` | Declare it in `features_prod` |

The version prompt lists the ten newest tags on the forge.

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `No versions found for <ns>/<feature>.` | 1 | Check the name, or release a first version |
| `<feature> has no version <version> on the forge` | 1 | Pick a tag `feature:versions` lists |
| `Could not clone <ns>/<feature> (tried SSH and HTTPS)` | 1 | Check your access to the forge |
| `Could not switch <short> to its main branch.` | 0 | Check out `main` in the copy before you commit |
| `Aborted.` | 1 | You declined to install its requirements |
| `Installing dependency <name> failed.` | 1 | Read the output of that install above |
| `Attach failed: ...` or `Add failed: ...` | 1 | Read the error of the inner command |
| `Env generate failed` or `Env merge failed` | 1 | Run `splent product:env --merge` and read its error |
| `Docker failed: ...` | 0 | The feature is installed. Start its services with `product:up` |

### When to use the lower-level commands

| Command | Use it when |
|---------|-------------|
| [`feature:clone`](/cli/feature/clone) | You only want a release in the cache |
| [`feature:add`](/cli/feature/add) | The copy is at the workspace root and you need no env merge or services |
| [`feature:attach`](/cli/feature/attach) | You only want to pin a release |

---

## Requirements

- A selected product (`SPLENT_APP`). `SPLENT_ENV`, `dev` by default, chooses the environment for the env merge and the services.
- Access to the forge, unless the release is already in `.splent_cache`.

---

## See also

- [`feature:remove`](/cli/feature/remove) takes a feature out of the product.
- [Env placeholders](/foundations/env-placeholders) explains `__PRODUCT__` and `__FEATURE_HOST_DIR__`, resolved during the env merge.
