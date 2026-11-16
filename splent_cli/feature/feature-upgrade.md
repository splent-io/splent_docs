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

`feature:upgrade` moves your product's features to the newest versions that install together and that the features' contracts accept. pip makes the plan, a version that would rewrite a feature's migration history is refused, the planned product is validated before anything changes, and applying changes only the pins.

```bash
splent feature:upgrade
```

```
  feature:upgrade  my_product

    Feature             Pinned   Planned
    notes               v1.6.2   v1.18.0  upgrade, adds 1 migration
    shop                v1.0.2   v1.5.0   upgrade

  Migrations db:upgrade will apply
    notes  notes0002_visibility  Add visibility to notes (private unless the product says otherwise).

  Upgrade 2 features as planned? [y/N]: y

  Validating the planned product
    the whole plan validates

  Applying
    pin      notes v1.6.2 to v1.18.0
    pin      shop v1.0.2 to v1.5.0
  ...
  Next steps
    splent product:derive    installs the new versions and restarts the product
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

It prints the plan and writes nothing. In CI, pass `--yes` instead to skip the prompt.

---

## Upgrading some features

```bash
splent feature:upgrade notes shop
```

The rest stay at their pins. A name can be `notes`, `splent_feature_notes` or `splent-io/splent_feature_notes`.

---

## Pinning an editable feature

```bash
splent feature:upgrade reports
```

A whole-product upgrade leaves editable features alone, so name one to pin it. The copy must be a git checkout with the release tag and nothing after it, committed or not.

```
  Not upgraded
    reports  the editable copy has 2 commits after v0.3.0 that no release has. Pinning it to v0.3.0 would drop them, so it stays editable. Release them first with splent feature:release.
```

---

## How the plan is made
{: #the-plan-comes-from-pip }

pip resolves without installing anything. It gets the upgraded features at or above their pins, the rest at their pins, your framework range and the newest `splent_cli`, as the production image installs it.

A feature's newest version is its newest tag on the forge. When PyPI serves that version, pip gets the package. When it does not, pip gets the dependencies that tag declares instead, read from the forge, so the version is checked all the same: development installs tags, and [`product:build`](/cli/product/build) falls back to the tag for a version PyPI lacks.

| Case | What the plan does |
|------|--------------------|
| A tag PyPI does not serve | Takes it, checked through its dependencies, with a note |
| A tag that does not install with the rest | Tries the older ones, up to three, and else keeps the pin with what pip said |
| A version on PyPI the forge has not tagged | Refuses it |
| A pin PyPI does not serve | Checks it through its tag's dependencies |
| A feature pinned differently in two lists | Leaves it alone until the pins agree |

With `--pypi-only` the plan takes only what PyPI serves, as it did before: a newer tag is reported, and a feature PyPI does not serve is left as it is.

### What the contracts require
{: #contract-requirements }

A contract may require a version of another feature, as in `features = ["auth>=1.23.0"]`. Every version the plan takes must meet the requirements of the other features at their planned versions. An upgrade that needs more than the plan has, or that another feature does not accept, stays at its pin and the plan says which requirement held it.

---

## Keeping the migration history
{: #every-upgrade-continues-the-migration-history }

The new version must ship every migration of the pinned one, each with the same parent. Otherwise it is refused and stays at its pin, since your database would point at history the new code lacks.

Read the migrations the plan lists before you run `db:upgrade`. Some need a decision from the product first (see [A migration that needs a decision](/cli/database/upgrade#a-migration-that-needs-a-decision)).

---

## What applying changes
{: #applying-changes-only-the-pins }

The new versions are cloned into `.splent_cache`, then only the pins in `pyproject.toml` change, with comments and layout kept. The links in `features/<namespace>/` move, recorded as *declared*. If a release cannot be fetched, nothing changes.

Before that, the planned `pyproject.toml` goes through every phase of [`product:validate`](/cli/product/validate), with `--pyproject`, which reads the new versions from the cache and writes nothing.

| The planned product | What happens |
|---------------------|--------------|
| Validates | Every upgrade is applied |
| Does not validate, and the product as it is does | As many upgrades are kept as validate together, trying them in halves in the dependency order, the way [`product:upgrade`](/cli/product/upgrade#how) does. The others are listed with what `product:validate` said |
| Does not validate, and neither does the product as it is | Nothing changes. Fix what `product:validate` reports first |

On success the product's CI workflows follow the new pins (see [Keeping the workflows in step](/foundations/continuous-delivery#keeping-the-workflows-in-step)).

To prove an upgrade on the running product, with its migrations and its tests, use [`product:upgrade`](/cli/product/upgrade).

---

## Reference

| Argument / Option | Description |
|-------------------|-------------|
| `FEATURE` | Optional, one or more. Upgrade only these |
| `--dry-run` | Print the plan and change nothing |
| `--yes` | Skip the confirmation prompt |
| `--pypi-only` | Take only versions PyPI serves |

It exits 1 when pip cannot resolve the set, applying fails, a feature was refused or an upgrade did not validate. A dry run exits 0 unless pip cannot resolve.

| Message | What to do |
|---------|------------|
| `pip could not resolve the set.` | Read pip's explanation |
| `'<name>' is not declared in this product.` | Check the name |
| `pip is not installed in the Python the CLI runs on ...` | Run `python -m ensurepip` |
| `The forge rate limit stopped the check of <repo> (HTTP 403).` | Set `SPLENT_FORGE_TOKEN` |
| `Could not check 1 feature on PyPI (cache, HTTP 429).` | Run again later |
| `Nothing in the product was changed.` | Fix what the line above says |

---

## Requirements

- A selected product (`SPLENT_APP`).
- pip in the Python the CLI runs on.
- `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) raises the forge's rate limit.

---

## See also

- [`feature:outdated`](/cli/feature/outdated) shows which pinned features have newer tags.
- [`feature:attach`](/cli/feature/attach) pins a specific version.
- [`db:upgrade`](/cli/database/upgrade) applies the migrations the plan listed.
