---
layout: default
title: feature:upgrade
parent: Feature Release
grand_parent: SPLENT CLI
permalink: /cli/feature/upgrade
nav_order: 2
---

# feature:upgrade
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`feature:upgrade` moves your product's features to the newest versions that install together. pip makes the plan, a version that would rewrite a feature's migration history is refused, and applying changes only the pins.

```bash
splent feature:upgrade
```

```
  feature:upgrade  my_product

  Reading 4 features from the forge and from PyPI...
  Asking pip for the newest versions that install together, with splent_framework and splent_cli==1.27.1...

    Feature             Pinned   Planned
    landing             v0.10.0  v0.12.1  upgrade
    notes               v1.6.2   v1.18.0  upgrade, adds 1 migration
    shop                v1.0.2   v1.5.0   upgrade
    reports             v0.1.3   v0.1.3   up to date

  Migrations db:upgrade will apply
    notes  notes0002_visibility  Add visibility to notes (private unless the product says otherwise).

  pip resolves these 4 features together with splent_framework 1.17.0 and splent_cli 1.27.1.
  3 features to upgrade.

  Upgrade 3 features as planned? [y/N]: y

  Applying
    cache    cloning splent_io/splent_feature_notes@v1.18.0
    pin      landing v0.10.0 to v0.12.1
    pin      notes v1.6.2 to v1.18.0
    pin      shop v1.0.2 to v1.5.0
  pyproject.toml pins the new versions. Its comments and layout are untouched.

  Validating the product
    config      passed
    compat      passed
    refinement  passed

  Next steps
    splent product:derive    installs the new versions and restarts the product
    splent product:resolve   only refreshes the cache and the links
    splent db:upgrade        applies the 1 new migration listed above
```

<figure class="splent-figure">
<svg viewBox="0 0 760 292" role="img" aria-labelledby="fu-fig-title">
  <title id="fu-fig-title">How feature:upgrade plans, applies and validates</title>
  <defs>
    <marker id="fu-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">READS</text>
  <rect x="20" y="40" width="132" height="48" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="86" y="60" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="86" y="78" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the current pins</text>
  <rect x="20" y="100" width="132" height="48" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="86" y="120" text-anchor="middle" font-size="12.5" font-weight="600" fill="var(--fg-strong)">The forge</text>
  <text x="86" y="138" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the release tags</text>
  <rect x="20" y="160" width="132" height="48" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="86" y="180" text-anchor="middle" font-size="12.5" font-weight="600" fill="var(--fg-strong)">PyPI</text>
  <text x="86" y="198" text-anchor="middle" font-size="11" fill="var(--fg-muted)">what pip can install</text>

  <line x1="154" y1="64" x2="176" y2="64" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fu-arrow)"/>
  <line x1="154" y1="124" x2="176" y2="124" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fu-arrow)"/>
  <line x1="154" y1="184" x2="176" y2="184" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fu-arrow)"/>

  <rect x="180" y="40" width="172" height="168" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="204" cy="68" r="11" fill="var(--brand)"/>
  <text x="204" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1</text>
  <text x="224" y="73" font-size="14" font-weight="600" fill="var(--fg-strong)">Plan</text>
  <text x="196" y="110" font-size="11.5" fill="var(--fg)">pip resolves the set</text>
  <text x="196" y="132" font-size="11.5" fill="var(--fg)">no rewritten migrations</text>
  <text x="196" y="154" font-size="11.5" fill="var(--fg)">editables left alone</text>
  <text x="196" y="190" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">--dry-run ends here</text>

  <line x1="354" y1="124" x2="390" y2="124" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fu-arrow)"/>
  <text x="372" y="114" text-anchor="middle" font-size="10.5" fill="var(--fg-muted)">confirm</text>

  <rect x="394" y="40" width="166" height="168" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="418" cy="68" r="11" fill="var(--brand)"/>
  <text x="418" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">2</text>
  <text x="438" y="73" font-size="14" font-weight="600" fill="var(--fg-strong)">Apply</text>
  <text x="410" y="110" font-size="11.5" fill="var(--fg)">clone into the cache</text>
  <text x="410" y="132" font-size="11.5" fill="var(--fg)">edit only the pins</text>
  <text x="410" y="154" font-size="11.5" fill="var(--fg)">move the links</text>
  <text x="410" y="176" font-size="11.5" fill="var(--fg)">record as declared</text>

  <line x1="562" y1="124" x2="584" y2="124" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fu-arrow)"/>

  <rect x="588" y="40" width="152" height="168" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="612" cy="68" r="11" fill="var(--brand)"/>
  <text x="612" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">3</text>
  <text x="632" y="73" font-size="14" font-weight="600" fill="var(--fg-strong)">Validate</text>
  <text x="604" y="110" font-size="11.5" fill="var(--fg)">config</text>
  <text x="604" y="132" font-size="11.5" fill="var(--fg)">compat</text>
  <text x="604" y="154" font-size="11.5" fill="var(--fg)">refinement</text>

  <rect x="20" y="230" width="720" height="48" rx="12" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="3 6"/>
  <text x="36" y="259" font-size="12.5" fill="var(--fg)">Then product:derive installs the new versions and db:upgrade applies the migrations the plan listed.</text>
</svg>
<figcaption>Nothing in the product changes until the plan holds and you confirm it. Applying is all or nothing.</figcaption>
</figure>

---

## Previewing the plan

```bash
splent feature:upgrade --dry-run
```

It prints the plan and changes nothing, not even `.splent_cache`.

---

## Upgrading some features

```bash
splent feature:upgrade notes shop
```

Only the features you name move, and the rest stay at their pins. A name can be `notes`, `splent_feature_notes` or `splent-io/splent_feature_notes`.

---

## Pinning an editable feature

```bash
splent feature:upgrade reports
```

A whole-product upgrade leaves editable features alone and lists them under `Editable, left as they are`. Name one to pin it to its newest release.

It is pinned only when the copy has no commits after the release tag and no uncommitted changes, so no work is dropped.

```
  Not upgraded
    reports  the editable copy has 2 commits after v0.3.0 that no release has. Pinning it to v0.3.0 would drop them, so it stays editable. Release them first with splent feature:release.
```

A copy that is not a git checkout, or lacks the tag, is refused too. Run `git fetch --tags` in it to bring the tags.

---

## Running it in CI

```bash
splent feature:upgrade --yes
```

`--yes` skips the confirmation prompt.

---

## How the plan is made
{: #the-plan-comes-from-pip }

pip resolves the set against PyPI without installing anything. It gets the features being upgraded at or above their pins, the others at exactly their pins, your framework range and the newest `splent_cli`, as the production image installs it. The plan says when it does not take the newest tag.

| Case | What the plan does |
|------|--------------------|
| A tag PyPI does not serve | Takes the newest version PyPI serves, and says the tag could only come through the git fallback |
| A version that does not install with the rest | Takes an older one, and says why |
| A version on PyPI that the forge has not tagged | Refuses it, since the cache is cloned from the tag |
| A feature or pin PyPI does not serve | Leaves it as it is |
| A feature pinned differently in two lists | Leaves it alone. Make the pins agree and run again |

---

## Keeping the migration history
{: #every-upgrade-continues-the-migration-history }

The new version must ship every migration of the pinned one, each with the same parent. Otherwise it is refused, since your database would point at history the new code lacks. That feature stays at its pin and pip plans the rest around it.

The plan lists the migrations each upgrade adds. Read them before you run `db:upgrade`, since some need a decision from the product first (see [A migration that needs a decision](/cli/database/upgrade#a-migration-that-needs-a-decision)).

---

## What applying changes
{: #applying-changes-only-the-pins }

1. The new versions are cloned into `.splent_cache`. If one cannot be fetched, nothing in the product changes.
2. Only the pins in `pyproject.toml` change. Comments, order, layout and quote style stay, and the result is checked against the plan before it is written.
3. The links in `features/<namespace>/` move to the new versions, recorded as *declared* until the product installs them.

Then the command runs the config, compat and refinement phases of [`product:validate`](/cli/product/validate). A failure is not rolled back, so fix what it reports or restore the previous pins.

{: .note }
> Once the upgrade succeeds, the product's CI workflows are written again to match the new pins (see [Keeping the workflows in step](/foundations/continuous-delivery#keeping-the-workflows-in-step)).

---

## Reference

### Options

| Argument / Option | Description |
|-------------------|-------------|
| `FEATURE` | Optional, one or more. Upgrade only these. Without it, every pinned feature is planned |
| `--dry-run` | Print the plan and change nothing |
| `--yes` | Skip the confirmation prompt |

### Exit codes

| Code | When |
|------|------|
| 0 | Upgraded, nothing to upgrade, cancelled at the prompt, or any dry run pip could resolve |
| 1 | pip cannot resolve the set, applying fails, a feature was refused, or validation fails |

### Errors

| Message | What to do |
|---------|------------|
| `pip could not resolve the set. This is what it said.` | Read pip's explanation. Nothing was changed |
| `'<name>' is not declared in this product.` | Check the name, or add the feature first |
| `pip is not installed in the Python the CLI runs on ...` | Run `python -m ensurepip`, or reinstall the CLI with `uv tool install --with pip splent_cli` |
| `The forge rate limit stopped the check of <repo> (HTTP 403).` | Set `SPLENT_FORGE_TOKEN` |
| `Could not check 1 feature on PyPI (cache, HTTP 429).` | PyPI was asked twice. That feature is left alone, so run again later |
| `Nothing in the product was changed.` | A release could not be fetched or a pin could not be edited. Fix what the line above says |

---

## Requirements

- A selected product (`SPLENT_APP`).
- pip in the Python the CLI runs on.
- `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) raises the forge's rate limit for reading tags.

---

## See also

- [`feature:outdated`](/cli/feature/outdated) shows which pinned features have newer tags.
- [`feature:attach`](/cli/feature/attach) pins a specific version.
- [`product:derive`](/cli/product/derive) installs the new versions.
- [`db:upgrade`](/cli/database/upgrade) applies the migrations the plan listed.
- [`feature:pull`](/cli/feature/pull) updates editable features with `git pull`.
