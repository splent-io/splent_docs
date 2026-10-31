---
layout: default
title: db:seed
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/seed
nav_order: 8
---

# db:seed
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`db:seed` fills the database from the seeders of the features and of the product. Each feature seeds after the features it depends on, and the product's seeders run last. Run it after migrating, or with `--reset` to start over on the same schema.

```bash
splent db:seed
```

```
🌱 Seeding all features...
✔ NotesSeeder completed.
✔ ReportsSeeder completed.
✅ Database successfully populated.
```

It stops at the first seeder that fails and exits 1.

---

## Seeding one feature

```bash
splent db:seed notes
```

`notes`, `splent_feature_notes` and `splent-io/splent_feature_notes@v1.2.0` all work. The match is exact, so `notes` never also seeds `splent_feature_notes_tags`. The product's name seeds only the product's own seeders.

---

## Starting over with fresh data

```bash
splent db:seed --reset -y
```

`--reset` deletes every row and then seeds. Tables, migrations and schema stay, unlike [`db:reset`](/cli/database/reset), which drops the tables. `-y` skips the confirmation.

Without `--reset`, a seeder that inserts a row that is already there stops the run with `duplicate data detected`.

---

## Writing a seeder

A feature's `seeders.py` holds a class that extends `BaseSeeder` and implements `run()`.

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_notes.models import Notes

class NotesSeeder(BaseSeeder):

    def run(self):
        self.seed([
            Notes(title="Welcome", content="Your first note."),
        ])
```

`self.seed(data)` inserts a list of instances of one model and returns them with their ids. It raises `SeederError` on an integrity violation.

There is no priority to set. The order comes from [`feature:order`](/cli/feature/order), the UVL constraints with every refiner after its base, or the `pyproject.toml` order when there is no model. A feature without `seeders.py` is skipped.

---

## Seeding a product's own content

<figure class="splent-figure">
<svg viewBox="0 0 760 170" role="img" aria-labelledby="ds-fig-title">
  <title id="ds-fig-title">Feature seeders run in UVL order, then the product's seeders</title>
  <defs>
    <marker id="ds-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FEATURE SEEDERS, IN UVL ORDER</text>
  <text x="520" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRODUCT SEEDERS, LAST</text>

  <rect x="20" y="40" width="140" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <rect x="180" y="40" width="140" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <rect x="340" y="40" width="140" height="60" rx="10" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.5" stroke-dasharray="5 4"/>
  <rect x="520" y="40" width="220" height="60" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>

  <g font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" text-anchor="middle">
    <text x="90" y="64" fill="var(--fg-strong)">notes</text>
    <text x="250" y="64" fill="var(--fg-strong)">reports</text>
    <text x="410" y="64" fill="var(--fg-muted)">landing</text>
    <text x="630" y="64" font-size="12" fill="var(--brand-strong)">src/&lt;product&gt;/seeders.py</text>
  </g>
  <g font-size="11.5" fill="var(--fg-muted)" text-anchor="middle">
    <text x="90" y="84">creates notes</text>
    <text x="250" y="84">references them</text>
    <text x="410" y="84">skipped</text>
    <text x="630" y="84">LandingSeeder</text>
  </g>

  <line x1="162" y1="70" x2="177" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ds-arrow)"/>
  <line x1="322" y1="70" x2="337" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ds-arrow)"/>
  <line x1="482" y1="70" x2="517" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ds-arrow)"/>

  <path d="M 630 102 V 136 H 410 V 104" fill="none" stroke="var(--accent)" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ds-arrow)"/>
  <text x="520" y="156" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">replaces = ("splent_io.splent_feature_landing",)</text>
</svg>
<figcaption>A feature seeds after the features it depends on. A product seeder that replaces a feature's seeder runs in its place, after every feature.</figcaption>
</figure>

Features seed the content every product of the line shares. What one product decides for itself, such as the copy of its landing page, goes in `src/<product>/seeders.py`.

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_landing.models import LandingSection

class LandingSeeder(BaseSeeder):
    replaces = ("splent_io.splent_feature_landing",)

    def run(self):
        self.seed([
            LandingSection(slug="who-we-are", title="Who we are", content="..."),
        ])
```

`replaces` names the feature seeder modules the product takes over, and those are skipped. Seeding the replaced feature alone runs the product's seeder in its place.

```
  ↷ splent_feature_landing: seeder replaced by the product
✔ LandingSeeder completed.
```

---

## Seeding on the first start

The product's container seeds a fresh database by itself when `RUN_DB_SEED=true`, as the development `.env` sets. The start migrates with [`db:upgrade --fresh-marker`](/cli/database/upgrade#two-replicas-at-once), and when the database was empty it runs `splent db:seed -y`.

```
    applying pending migrations...
    fresh database, seeding...
```

A database that had tables is never seeded, so a restart does not duplicate data. Production is never seeded, whatever `RUN_DB_SEED` says. A failed seed stops the start, and the next start does not retry it, so fix the error and run `splent db:seed` by hand. See [Migrating when the product starts](/framework/database#startup-script-integration).

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `MODULE` | Optional. Seed only this feature, or only the product's seeders when it is the product's name |
| `--reset` | Delete every row first. The schema stays |
| `-y`, `--yes` | Do not ask for confirmation |

### Errors

| Message | What to do |
|---------|------------|
| `❌ No seeders found for '<module>'. Nothing was cleared or seeded.` | Name a declared feature with a `seeders.py`, or the product. Even with `--reset`, nothing was deleted |
| `❌ N seeders module(s) could not be loaded. Nothing was cleared or seeded.` | A `seeders.py` failed to import. The line above names the module it needs |
| `❌ <Seeder>: duplicate data detected.` | Run `splent db:seed --reset` |
| `❌ Error in <Seeder>: <error>` | Fix the seeder and run it again |

---

## Requirements

- A selected product (`SPLENT_APP`), and a reachable database.
- The features installed ([`product:resolve`](/cli/product/resolve)).
- The product is not deployed to production (`SPLENT_ENV=prod`), since the CLI would then reach the production database. Go back with `splent product:down --prod` and `splent product:up --dev`. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).
