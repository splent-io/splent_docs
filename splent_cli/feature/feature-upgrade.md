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

`feature:upgrade` moves your product's pinned features to the newest versions that install together. It shows the plan, validates the planned product and changes only the pins.

| You want | Command |
|----------|---------|
| Upgrade every pinned feature | `splent feature:upgrade` |
| See the plan and change nothing | `splent feature:upgrade --dry-run` |
| Upgrade some, and leave the rest at their pins | `splent feature:upgrade notes shop` |
| Skip the prompt, as in CI | `splent feature:upgrade --yes` |

A product that follows [a release of its line](/foundations/line-releases) goes to the newest release. To have a feature before the line does, name it.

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

Read the migrations before you run [`db:upgrade`](/cli/database/upgrade). Some [need a decision](/cli/database/upgrade#a-migration-that-needs-a-decision) from the product first.

To try an upgrade on the running product, with its migrations and tests, use [`product:upgrade`](/cli/product/upgrade).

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
</figure>

---

## Pinning an editable feature

```bash
splent feature:upgrade reports
```

Editable features are left alone unless you name them. The copy must be a git checkout with the release tag and no work after it, committed or not.

```
  Not upgraded
    reports  the editable copy has 2 commits after v0.3.0 that no release has. Pinning it to v0.3.0 would drop them, so it stays editable. Release them first with splent feature:release.
```

---

## How the versions are chosen
{: #the-plan-comes-from-pip }

pip resolves the upgraded features at or above their pins, the rest at their pins, your framework range and the newest `splent_cli`. Nothing is installed. A feature's newest version is its newest tag on the forge.

| Case | What the plan does |
|------|--------------------|
| A tag PyPI does not serve | Takes it with a note, checked through the dependencies the tag declares |
| A tag that does not install with the rest | Tries the older ones, up to three, and else keeps the pin with what pip said |
| A version on PyPI the forge has not tagged | Refuses it |
| A pin PyPI does not serve | Checks it through its tag's dependencies |
| A feature pinned differently in two lists | Leaves it alone until the pins agree |
| A version that breaks a [version requirement](/cli/feature/contract#version-floors) of a contract, such as `auth>=1.23.0` | Keeps the pin and says which requirement held it |
| A version that lacks a migration of the pinned one, or changes its parent | Refuses it, since your database would point at history the new code lacks |

With `--pypi-only`, a newer tag PyPI lacks is only reported, and a feature PyPI does not serve is left as it is.

---

## What applying changes
{: #applying-changes-only-the-pins }

1. The new versions are cloned into `.splent_cache`. If one cannot be fetched, nothing changes.
2. The planned product goes through every phase of [`product:validate`](/cli/product/validate).
3. The pins in `pyproject.toml` change, with comments and layout kept, and the links in `features/<namespace>/` move, recorded as *declared*.
4. The product's CI workflows [follow the new pins](/foundations/continuous-delivery#keeping-the-workflows-in-step).

| The planned product | What happens |
|---------------------|--------------|
| Validates | Every upgrade is applied |
| Does not validate, and the product as it is does | As many upgrades are applied as validate together, found [as `product:upgrade` does](/cli/product/upgrade#how). The others are listed with what `product:validate` said |
| Does not validate, and neither does the product as it is | Nothing changes. Fix what `product:validate` reports first |

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE` | Optional, one or more. `notes`, `splent_feature_notes` or `splent-io/splent_feature_notes` |
| `--dry-run` | Print the plan and change nothing |
| `--yes` | Skip the confirmation prompt |
| `--pypi-only` | Take only versions PyPI serves |

It exits 1 when pip cannot resolve the set, applying fails, a feature was refused or an upgrade did not validate. A dry run exits 0 unless pip cannot resolve.

| Message | What to do |
|---------|------------|
| `pip could not resolve the set.` | Read pip's explanation |
| `'<name>' is not declared in this product.` | Check the name |
| `pip is not installed in the Python the CLI runs on ...` | Run `python -m ensurepip` |
| `The forge rate limit stopped the check of <repo> (HTTP 403).` | Set [the token of its host](/cli/env/tokens#other-hosts) |
| `Could not check 1 feature on PyPI (cache, HTTP 429).` | Run again later |
| `Nothing in the product was changed.` | Fix what the line above says |

It needs a selected product (`SPLENT_APP`), and pip in the Python the CLI runs on.

---

## See also

- [`feature:outdated`](/cli/feature/outdated) shows which pinned features have newer tags.
- [`feature:attach`](/cli/feature/attach) pins a specific version.
