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

Fills the database from the seeders of the features and of the product, each feature after the features it depends on. Run it after migrating, or with `--reset` to start over on the same schema.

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

---

## Example

```
splent db:seed
```

One feature, or every row deleted and seeded again.

```
splent db:seed splent_feature_notes
splent db:seed --reset -y
```

## Options

| Option | Description |
|--------|-------------|
| `FEATURE` | Optional. Seed only this feature, or only the product's own seeders when it is the product name. `notes`, `splent_feature_notes` and `splent-io/splent_feature_notes@v1.2.0` all work. The match is exact, so `notes` never also seeds `splent_feature_notes_tags`. |
| `--reset` | Delete every row first, with `DELETE`. Tables, migrations and schema stay. |
| `-y`, `--yes` | Do not ask for confirmation. |

---

## What it does

1. Finds every seeder before it changes anything, each feature's `seeders.py` and the product's `src/<product>/seeders.py`.
2. With `--reset`, deletes every row.
3. Runs the feature seeders in the order [`feature:order`](/cli/feature/order) shows, from the UVL constraints with every refiner after the feature it refines. Without a UVL model it follows the `pyproject.toml` order, refiners still after their base. A feature without `seeders.py` is skipped.
4. Runs the product's seeders last, once the shared content they build on is in place.
5. Stops at the first seeder that fails and exits 1. It exits 0 only after `✅ Database successfully populated.`

Seeders have no `priority` attribute. The UVL constraints and the refinements decide the order, as they do at runtime.

### Writing a seeder

A feature's `seeders.py` holds a class that extends `BaseSeeder` and implements `run()`.

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_notes.models import Notes

class NotesSeeder(BaseSeeder):

    def run(self):
        notes = [
            Notes(title="Welcome", content="Your first note."),
        ]
        self.seed(notes)
```

`self.seed(data)` inserts a list of model instances and returns them with their database ids. It raises `SeederError` on an integrity violation.

### Product seeders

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

`replaces` names the feature seeder modules the product takes over, and those are skipped, so a product owns a feature's content without forking the feature. Seeding one feature honours it too. `splent db:seed splent_feature_landing` runs the product seeders that replace it instead, and `splent db:seed <product>` runs only the product's seeders.

```
  ↷ splent_feature_landing: seeder replaced by the product
✔ LandingSeeder completed.
```

---

## Automatic seeding on a fresh database

The product's container seeds a fresh database by itself when its environment sets `RUN_DB_SEED=true`, as the generated `.env.dev.example` does. The prod example sets `RUN_DB_SEED=false`.

1. `scripts/03_initialize_migrations.sh` checks, before creating any table, whether the database is empty (no table but `splent_migrations`). If it is, it leaves the marker `/tmp/splent_fresh_db` and runs `splent db:upgrade`.
2. `scripts/04_handle_migrations.sh` applies the pending migrations and, when the marker is there, removes it and runs `splent db:seed -y`.

```
    applying pending migrations...
    fresh database, seeding...
```

A database that had tables when the container started is never seeded, so a restart does not duplicate data. `04_handle_migrations.sh` runs under `set -e`, so a failed seed stops the container start, and since the marker is gone a restart does not retry it. Fix the error and run `splent db:seed` by hand. [Startup script integration](/framework/database#startup-script-integration) covers the other scripts.

---

## Special cases

- **No seeder matches `FEATURE`.** It prints `❌ No seeders found for '<feature_name>'. Nothing was cleared or seeded.` and exits 1, even with `--reset`, so a typo never empties the database.
- **A `seeders.py` that cannot be imported**, for example because it imports a module that is not installed. The error names that module, and the command prints `❌ N seeders module(s) could not be loaded. Nothing was cleared or seeded.` and exits 1.
- **Data already seeded.** Without `--reset`, the first seeder that inserts a duplicate row stops the run. `db:seed` names that seeder, says the database already holds seeded data and ends with `Run: splent db:seed --reset`.

### `--reset` vs `db:reset`

| Command | What it does |
|---------|-------------|
| `db:seed --reset` | Deletes the rows (`DELETE`), then seeds. The schema stays |
| [`db:reset`](/cli/database/reset) | Drops every table (`DROP`) and applies the migrations again |

Use `db:seed --reset` day to day, and `db:reset` only when the schema itself needs rebuilding.

## Requirements

- `SPLENT_APP` set, and a reachable database.
- The features installed ([`product:resolve`](/cli/product/resolve)).
- The product is not deployed to production (`SPLENT_ENV=prod`). The CLI then reaches the production database, so the command refuses. Go back to development with `splent product:down --prod` and `splent product:up --dev`. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).
