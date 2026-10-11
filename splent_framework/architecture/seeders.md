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

Seeders fill the database with initial or test data, such as users or sample records. Each feature has its own, and `db:seed` runs them in dependency order, so auth seeds its users before a feature whose rows reference them.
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

Implement `run()` and call `self.seed(data)` to insert a list of objects.

---

## Example of a profile seeder (illustrative)

Profile depends on auth in the UVL, so its seeder runs after auth's and can assume the users exist.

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
splent db:seed splent_feature_auth      # only auth
splent db:seed --reset -y               # wipe DB first, then seed all
```

---

## Execution order

`db:seed` finds the `seeders.py` of every declared feature and runs them in the order features load, the UVL topological order with each refiner after its base. If profile requires auth in the UVL model, `AuthSeeder` runs before `ProfileSeeder`. There is no priority attribute.

---

## Convention

- One `seeders.py` per feature
- One or more seeder classes per file
- `db:seed` instantiates every class in the module that extends `BaseSeeder` and runs each one
- Name them whatever you want (`AuthSeeder`, `NotesSeed`, etc.)

---

## Who seeds what

A feature seeds the content every product of the line shares. What one website says about itself (its about page, its own copy) lives in the product, in `src/<product>/seeders.py`. Product seeders run after every feature seeder, and one may declare `replaces = ("splent_io.splent_feature_about",)` to take over a feature's content entirely. See [`db:seed`](/cli/database/seed).

---

## See also

- [`db:seed`](/cli/database/seed). The CLI command that runs seeders
- [Repositories](/framework/architecture-layers/repositories). The data layer seeders write to
