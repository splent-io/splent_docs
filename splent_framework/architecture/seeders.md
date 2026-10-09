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

Seeders populate the database with initial or test data. One per feature, executed in dependency order.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## What they do

When you need users, sample data, or configuration records in the database, you write a seeder. The CLI runs all seeders in the right order so dependencies are satisfied (for instance auth before a feature whose rows reference users).

---

## Creating a seeder

```python
# splent_feature_auth/seeders.py
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_auth.models import User

class AuthSeeder(BaseSeeder):
    def run(self):
        users = [
            User(email="user1@example.com", password="1234"),
            User(email="user2@example.com", password="1234"),
        ]
        self.seed(users)
```

Implement `run()` with your seeding logic. Call `self.seed(data)` to bulk insert.

---

## Example of a profile seeder (illustrative)

Profile depends on auth, so users must exist first. The seeder can safely assume users are already seeded because execution order follows UVL constraints.

```python
# splent_feature_profile/seeders.py
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_auth.models import User
from splent_io.splent_feature_profile.models import UserProfile

class ProfileSeeder(BaseSeeder):
    def run(self):
        users = User.query.all()
        names = [("John", "Doe"), ("Jane", "Doe")]

        profiles = []
        for user, (name, surname) in zip(users, names):
            if not user.profile:
                profiles.append(
                    UserProfile(user_id=user.id, name=name, surname=surname)
                )

        if profiles:
            self.seed(profiles)
```

No need to check if auth ran first. UVL guarantees it.

---

## How `seed()` works

1. Validates all objects are the same model type
2. Bulk inserts via `db.session.add_all()`
3. Commits the transaction
4. Returns the list with database-assigned IDs

On `IntegrityError` (duplicate key, constraint violation), rolls back and raises `SeederError`.

---

## Running seeders

```bash
splent db:seed                          # all seeders in UVL order
splent db:seed splent_feature_auth      # only auth
splent db:seed --reset -y               # wipe DB first, then seed all
```

---

## Execution order

`db:seed` discovers all `seeders.py` files across declared features and runs them in **UVL topological order**, with each refiner after its base, the same order features load at runtime. If profile requires auth in the UVL model, `AuthSeeder` always runs before `ProfileSeeder`.

No manual priority attribute. The UVL constraints handle it.

---

## Convention

- One `seeders.py` per feature
- One or more seeder classes per file
- `db:seed` instantiates every class in the module that extends `BaseSeeder` and runs each one
- Name them whatever you want (`AuthSeeder`, `NotesSeed`, etc.)

---

## Who seeds what

A feature seeds the content every product of the line shares. What a single
website says about itself (its about page, its own copy) is the least
shareable content there is, so it lives in the product, in
`src/<product>/seeders.py`. Product seeders run after all feature seeders,
and one may declare `replaces = ("splent_io.splent_feature_about",)` to take
over a feature's content entirely. See [`db:seed`](/cli/database/seed) for
the mechanics.

---

## See also

- [`db:seed`](/cli/database/seed). The CLI command that runs seeders
- [Repositories](/framework/architecture-layers/repositories). The data layer seeders write to
