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

Upgrades the active product's features to the newest versions that install together. pip's resolver makes the plan, a version that would rewrite a feature's migration history is refused, and applying changes only the pins.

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

## Example

```bash
splent feature:upgrade --dry-run      # print the plan only
splent feature:upgrade                # every pinned feature, after you confirm
splent feature:upgrade notes shop     # these two, the rest stay at their pins
splent feature:upgrade reports        # pin an editable feature to its newest release
splent feature:upgrade --yes          # no prompt, for CI and scripts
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

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `FEATURE` | Optional, one or more. Upgrade only these (`splent_feature_notes`, `notes` or `splent-io/splent_feature_notes`). The others stay at their pins. Without it, every pinned feature is planned. |
| `--dry-run` | Print the plan and change nothing. |
| `--yes` | Skip the confirmation prompt. |

---

## What it does

1. **Reads** every list of the product, `features`, `features_dev` and `features_prod`, and the tags of each feature on the forge.
2. **Asks pip** which versions install together (see [The plan](#the-plan-comes-from-pip)).
3. **Checks the migrations** of every planned version (see [Migration history](#every-upgrade-continues-the-migration-history)).
4. **Prints the plan** and asks you to confirm it.
5. **Applies it** (see [Applying](#applying-changes-only-the-pins)).
6. **Validates the product** and prints the next steps.

### The plan comes from pip

pip's own resolver answers, against PyPI, with `pip install --dry-run --ignore-installed --report`, which installs nothing. The command asks it for

- every feature being upgraded at or above its pin, never below,
- every other feature at exactly its pin, when you name only some,
- the framework range the product declares,
- the newest `splent_cli` on PyPI, which is what the production image installs.

Features are asked for by their PyPI name, the one in `[tool.splent.distributions]` when the product records one. When pip finds no set, the command prints `pip could not resolve the set. This is what it said.`, pip's explanation and `Nothing was changed.`, and exits 1.

The plan says when it does not take the newest tag.

| Case | What the plan does |
|------|--------------------|
| A tag PyPI does not serve | Takes the newest version PyPI serves, noting `v1.19.0 is tagged on the forge and not on PyPI, so a production image could only get it through the git fallback.` |
| A version that does not install with the rest | Leaves it out and says so |
| A version PyPI serves and the forge has not tagged | Refuses it, since the cache is cloned from the tag |
| A feature PyPI does not serve, or whose pin it does not serve | Lists it, and it stays as it is |
| PyPI cannot be read | Asks once more after an HTTP 429 or a server error, then reports it, as in `Could not check 1 feature on PyPI (cache, HTTP 429).` |
| A feature pinned differently in two lists | Leaves it alone. Make the pins agree and run again |

### Every upgrade continues the migration history

The new version must ship every migration revision of the pinned one, each with the same parent. A version that drops a revision or changes its parent is refused, since a database migrated with the old version would point at revisions the new code does not have. The feature stays at its pin and pip is asked again with it held there, so the rest of the plan still installs together.

The plan lists the migrations each upgrade adds, under `Migrations db:upgrade will apply`. They are read from the cache, otherwise from the wheel PyPI serves, otherwise from the tag cloned into a temporary directory. A dry run writes nothing, not even to `.splent_cache`. Since continuity protects the database, the lifecycle state *migrated* does not block an upgrade.

Read the listed migrations before running `db:upgrade`. Some need a decision from the product first. `notes0002_visibility`, in the example, stops on a database that holds notes until the product declares `NOTES_MIGRATION_LEGACY_VISIBILITY`. See [A migration that needs a decision](/cli/database/upgrade#a-migration-that-needs-a-decision).

### Editable features stay editable unless you name them

Pinning an editable feature drops whatever its copy has that the release does not. An upgrade of the whole product leaves editable features alone and lists them under `Editable, left as they are`.

Name one to pin it. The command reads the copy's git history, without fetching, and pins it only when the copy has no commits after the release tag and no uncommitted changes. The plan shows it as `pin to release`.

```
  Not upgraded
    reports  the editable copy has 2 commits after v0.3.0 that no release has. Pinning it to v0.3.0 would drop them, so it stays editable. Release them first with splent feature:release.
```

A copy that is not a git checkout, or whose history lacks the tag (`git fetch --tags` in the copy brings it), is refused too. So are migrations the copy has and the release does not.

### Applying changes only the pins

1. The new versions are cloned into `.splent_cache`. If one cannot be fetched, the command prints `Nothing in the product was changed.` and exits 1.
2. `pyproject.toml` is edited in place. Only the characters of each pin change, so comments, order, layout and quote style stay, and the same text elsewhere in the file is left alone. The edited file is parsed again and compared with the plan before it is written.
3. The links in `<product>/features/<namespace>/` move to the new versions, and the manifest records each one as *declared* until the product installs it.

### Validation

The command then runs the product phases of [`product:validate`](/cli/product/validate), config, compat and refinement, one line each. A failing phase shows its problems, and the command ends with `The upgrade is applied and the product does not validate.` and exits 1. Nothing is rolled back, so fix what it reports or restore the previous pins.

---

## Special cases

- **A feature no list declares.** `'<name>' is not declared in this product.`, exit 1.
- **A `SPLENT_APP` with no folder in the workspace.** `There is no product <name> in <workspace>.`, exit 1.
- **A CLI without pip** (a CLI installed with uv may lack it). The command says so and how to add it, before reading anything.
- **A forge rate limit.** `The forge rate limit stopped the check of <repo> (HTTP 403).`, with the variable that raises it.
- **Exit codes.** 1 when pip cannot resolve the set, when applying fails, when a feature was refused (migration history, unreleased work in an editable copy, or differing pins) or when validation fails. A dry run exits 0 unless pip cannot resolve the set.
- **Another platform.** pip resolves with the Python and platform the CLI runs on. The production image is Linux, so only a dependency with platform markers could resolve differently there.

## Requirements

- A selected product (`SPLENT_APP`).
- pip in the Python the CLI runs on.
- `SPLENT_FORGE_TOKEN` to read the forge (`GITHUB_TOKEN` is read as a fallback).

## See also

- [`feature:outdated`](/cli/feature/outdated). Which pinned features have newer tags, and `--upgrade` to run this command on them
- [`feature:attach`](/cli/feature/attach). Pin a specific version instead of the newest
- [`product:derive`](/cli/product/derive). Install the new versions
- [`db:upgrade`](/cli/database/upgrade). Apply the migrations the plan listed
- [`feature:pull`](/cli/feature/pull). Update editable features with `git pull`
