---
layout: default
title: Repositories
parent: Architecture layers
grand_parent: SPLENT Framework
permalink: /framework/architecture-layers/repositories
nav_order: 3
---

# Repositories
{: .no_toc }

A repository holds every database access for one model. Routes and services call it instead of `db.session.query(...)`, so each model's queries are in one place, easy to find, test and reuse.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Creating a repository

```python
# splent_feature_notes/repositories.py
from splent_framework.repositories.BaseRepository import BaseRepository
from splent_io.splent_feature_notes.models import Notes

class NotesRepository(BaseRepository):
    def __init__(self):
        super().__init__(Notes)
```

CRUD is inherited. Add custom queries as methods.

---

## Example of a repository that overrides create

```python
# splent_feature_notes/repositories.py
from splent_framework.repositories.BaseRepository import BaseRepository
from splent_io.splent_feature_notes.models import Notes

class NotesRepository(BaseRepository):
    def __init__(self):
        super().__init__(Notes)

    def create(self, commit=True, **kwargs):
        content = kwargs.pop("content")
        instance = self.model(**kwargs)
        instance.set_content(content)
        self.session.add(instance)
        if commit:
            self.session.commit()
        else:
            self.session.flush()
        return instance

    def get_by_slug(self, slug, published=True):
        return self.model.query.filter_by(slug=slug, published=published).first()
```

`NotesRepository` overrides `create()` so the model stores its content cleaned and its slug derived from the title, which belongs in the data layer because it is about how the model is stored.

---

## Method reference

| Method | Returns | Description |
|--------|---------|-------------|
| `create(commit=True, **kwargs)` | `T` | Create and persist |
| `get_by_id(id)` | `T \| None` | Find by primary key |
| `get_by_column(column, value)` | `list[T]` | Find all rows where the column equals value |
| `get_or_404(id)` | `T` | Find or HTTP 404 |
| `update(id, **kwargs)` | `T \| None` | Update and commit |
| `delete(id)` | `bool` | Delete by primary key |
| `delete_by_column(column, value)` | `bool` | Delete all rows where the column equals value |
| `count()` | `int` | Total rows |

`get_by_column` and `delete_by_column` accept a mapped column, a relationship or a hybrid property. Any other name, such as a class constant, `__tablename__`, a method or a misspelled attribute, raises `ValueError` and touches no rows.

---

## Transactions

`create()` commits by default. Pass `commit=False` to flush without committing, to create related objects in one transaction.

```python
note = notes_repo.create(commit=False, title="First", content="...")
entry = entries_repo.create(commit=False, note_id=note.id)
db.session.commit()  # one transaction for both
```

---

## Type hints

The base class is generic, so annotate the subclass for your IDE.

```python
class UserRepository(BaseRepository[User]):
    ...
```

---

## See also

- [Services](/framework/architecture-layers/services). The layer that calls repositories
- [Database](/framework/database). The `db` instance used by repositories
