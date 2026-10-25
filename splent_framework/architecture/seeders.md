---
layout: default
title: Seeders
parent: Architecture layers
grand_parent: SPLENT Framework
permalink: /framework/architecture-layers/seeders
nav_order: 4
---

# Seeders
{: .no_toc }

Seeders fill the database with initial or test data, such as users or sample records. Each feature has its own, and `db:seed` runs them in dependency order, so notes seeds its notes before a feature whose rows reference them.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Creating a seeder

```python
# splent_feature_notes/seeders.py
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_notes.models import Notes

class NotesSeeder(BaseSeeder):
    def run(self):
        notes = [
            Notes(title="Welcome", content="Your first note.", published=True),
            Notes(title="Draft", content="Not ready yet.", published=False),
        ]
        self.seed(notes)
```

Implement `run()` and call `self.seed(data)` to insert a list of objects.

---

## Example of a seeder that builds on another feature

Reports depends on notes in the UVL, so its seeder runs after notes' and can assume the notes exist.

```python
# splent_feature_reports/seeders.py
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_notes.models import Notes
from splent_io.splent_feature_reports.models import ReportEntry

class ReportsSeeder(BaseSeeder):
    def run(self):
        notes = Notes.query.filter_by(published=True).all()

        entries = []
        for note in notes:
            if not ReportEntry.query.filter_by(note_id=note.id).first():
                entries.append(ReportEntry(note_id=note.id, kind="note"))

        if entries:
            self.seed(entries)
```


---

## How `seed()` works

1. Checks that every object is of the same model, or raises `ValueError`.
2. Adds them with `db.session.add_all()` and commits.
3. Returns the list, with the IDs the database assigned.

An `IntegrityError` (duplicate key, constraint violation) rolls back and raises `SeederError`. An empty list returns `[]`.

---

## Running seeders

```bash
splent db:seed                          # all seeders in UVL order
splent db:seed splent_feature_notes     # only notes
splent db:seed --reset -y               # wipe DB first, then seed all
```

---

## Execution order

`db:seed` finds the `seeders.py` of every declared feature and runs them in the order features load, the UVL topological order with each refiner after its base. If reports requires notes in the UVL model, `NotesSeeder` runs before `ReportsSeeder`. There is no priority attribute.

---

## Convention

- One `seeders.py` per feature
- One or more seeder classes per file
- `db:seed` instantiates every class in the module that extends `BaseSeeder` and runs each one
- Name them whatever you want (`NotesSeeder`, `NotesSeed`, etc.)

---

## Who seeds what

A feature seeds the content every product of the line shares. What one website says about itself (its about page, its own copy) lives in the product, in `src/<product>/seeders.py`. Product seeders run after every feature seeder, and one may declare `replaces = ("splent_io.splent_feature_landing",)` to take over a feature's content entirely. See [`db:seed`](/cli/database/seed).

---

## See also

- [`db:seed`](/cli/database/seed). The CLI command that runs seeders
- [Repositories](/framework/architecture-layers/repositories). The data layer seeders write to
