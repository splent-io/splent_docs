---
layout: default
title: States
parent: Feature lifecycle
grand_parent: Foundations
permalink: /foundations/feature-lifecycle/states
nav_order: 1
---

# Feature states
{: .no_toc }

Each state is a checkpoint in a feature's integration with a product, from code on disk to routes the app serves.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## State machine

<figure class="splent-figure">
<svg viewBox="0 0 760 454" role="img" aria-labelledby="fst-fig-title">
  <title id="fst-fig-title">The states of a feature and the commands that move it between them</title>
  <defs>
    <marker id="fst-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>
  <rect x="300" y="20" width="160" height="34" rx="17" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.6" stroke-dasharray="4 4"/>
  <text x="380" y="42" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">(absent)</text>
  <rect x="300" y="84" width="160" height="34" rx="17" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.6"/>
  <text x="380" y="106" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">cached</text>
  <rect x="300" y="148" width="160" height="34" rx="17" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="380" y="170" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">declared</text>
  <rect x="300" y="212" width="160" height="34" rx="17" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="380" y="234" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">installed</text>
  <rect x="300" y="276" width="160" height="34" rx="17" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5"/>
  <text x="380" y="298" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">migrated</text>
  <rect x="300" y="340" width="160" height="34" rx="17" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.8"/>
  <text x="380" y="362" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">active</text>
  <rect x="300" y="404" width="160" height="34" rx="17" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.6" stroke-dasharray="4 4"/>
  <text x="380" y="426" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">disabled</text>
  <line x1="380" y1="56" x2="380" y2="80" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fst-arrow)"/>
  <text x="396" y="72" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">feature:create, feature:clone, feature:fork</text>
  <line x1="380" y1="120" x2="380" y2="144" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fst-arrow)"/>
  <text x="396" y="136" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">feature:add, feature:attach</text>
  <line x1="380" y1="184" x2="380" y2="208" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fst-arrow)"/>
  <text x="396" y="200" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">00_install_features.sh, pip install -e</text>
  <line x1="380" y1="248" x2="380" y2="272" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fst-arrow)"/>
  <text x="396" y="264" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">db:upgrade, db:reset</text>
  <line x1="380" y1="312" x2="380" y2="336" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fst-arrow)"/>
  <text x="396" y="328" font-size="11" fill="var(--fg)">the app starts (FeatureManager)</text>
  <line x1="380" y1="376" x2="380" y2="402" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="2 4"/>
  <text x="396" y="393" font-size="11" fill="var(--fg-muted)">reserved, nothing sets it</text>
  <path d="M 298 101 C 260 101, 260 37, 294 37" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fst-arrow)"/>
  <text x="256" y="73" text-anchor="end" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">feature:discard, feature:delete</text>
  <path d="M 298 165 C 260 165, 260 101, 294 101" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fst-arrow)"/>
  <text x="256" y="137" text-anchor="end" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">feature:remove</text>
  <path d="M 298 293 C 260 293, 260 229, 294 229" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fst-arrow)"/>
  <text x="256" y="265" text-anchor="end" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">db:rollback</text>
</svg>
<figcaption>Forward moves on the right, the commands that undo them on the left. A feature without a <code>migrations/</code> directory can become active from any earlier state.</figcaption>
</figure>

`feature:discard` and `feature:delete` only remove files, the working copy and one cache snapshot. Neither touches a product's `pyproject.toml`. Undeclaring is `feature:remove`. `feature:detach` keeps the declaration and drops its version, so the entry becomes editable.

---

## absent

The feature is not in the workspace. No cache entry, no product reference.

---

## cached

The feature's code is on disk and no product declares it. An editable working copy lives at the workspace root (`<workspace>/<name>/`), and a versioned snapshot in `.splent_cache/features/<namespace>/<name>@<version>/`.

| Reached by | Gives |
|------------|-------|
| `splent feature:create <ns>/<name>` | A working copy at the workspace root |
| `splent feature:clone <ns>/<name>@<version>` | A snapshot in the cache |
| `splent feature:fork <name>` | A snapshot in the cache, made writable |

Left by `splent feature:discard <name>` (the working copy) and `splent feature:delete <ns>/<name> <version>` (one snapshot), which delete files and nothing else.

---

## declared

The feature is in the product's `pyproject.toml` and a symlink exists under `features/`. Nothing is installed or imported yet, and the manifest records `state: declared`.

| Reached by | Note |
|------------|------|
| `splent feature:add <ns>/<name>` | Editable |
| `splent feature:attach <ns>/<name> <version>` | Pinned |
| `splent feature:install` | Clones and declares in one step |
| `splent product:resolve` | Gives every declared feature at least this state |

Reversed by `feature:remove`, back to *cached*, and by `feature:detach`, which returns the snapshot to *cached* and leaves the entry in `pyproject.toml` without its version, as an editable declaration.

---

## installed

The feature's package and its dependencies are installed, so models, services and forms import. No Flask app context exists yet.

Reached through the `00_install_features.sh` startup script (`pip install -e`) or a manual `pip install -e .`. `product:resolve` does not reach it. It clones and links the features and records them as *declared*, and the install happens when the product's container starts.

---

## migrated

The feature's schema is applied, and every model has its table.

Reached by `splent db:upgrade`, `splent db:reset` (drops every table and applies again) and the `04_handle_migrations.sh` startup script, which runs `splent db:upgrade`. `splent db:migrate` does not reach it, since it only writes a revision file.

A feature can go straight from *declared* to *migrated*. A feature added to a running product is installed in the container without the manifest recording *installed*, and a successful `db:upgrade` proves it imports. `db:upgrade` also records a linked feature without a `migrations/` directory as *migrated*, since it has nothing to apply.

Reversed by `splent db:rollback`, back to *installed*.

{: .warning }
Removing a *migrated* feature needs `splent db:rollback <feature> --steps 999` first. `feature:remove` and `feature:detach` refuse in that state and accept `--force`. `feature:upgrade` does not refuse, it checks that the new version continues the migration history. See [State guards](/foundations/feature-lifecycle/state-guards).

---

## active

The feature runs inside Flask, with its blueprints registered, its routes served and its templates and hooks connected. It is the only state users can observe.

`FeatureManager(app).register_features()` advances each feature at start. A feature that ships migrations becomes *active* only once it is *migrated*. A feature without a `migrations/` directory can become *active* from any earlier state.

---

## disabled

Meant for a feature that is installed, and possibly migrated, but not activated, for gradual rollout or feature flags.

{: .warning }
`disabled` is reserved. The manifest accepts it, but no command sets it, and `FeatureManager` loads every feature declared in `pyproject.toml` whatever its recorded state. To keep a feature out of a product, remove it from `pyproject.toml`, or move it to `features_dev` or `features_prod`.

---

## See also

- [State guards](/foundations/feature-lifecycle/state-guards). Blocked operations and automatic transitions
- [Feature state](/foundations/sources-of-truth/feature-state). The manifest's format and when it changes
