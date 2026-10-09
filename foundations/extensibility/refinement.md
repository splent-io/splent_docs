---
layout: default
title: Refinement
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/refinement
nav_order: 2
---

# Refinement
{: .no_toc }

A refinement feature modifies another feature (overriding services, templates, hooks, extending models, or adding routes) without forking.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## How it works

A refinement feature declares `[tool.splent.refinement]` in its `pyproject.toml`, specifying exactly what it overrides, extends, or adds. The framework applies these changes at startup in UVL order.

---

## Illustrative example of notes_tags refining notes

`notes_tags` is not a shipped feature. It is the smallest shape a refinement can take, a `tags` column added to `Notes` and `NotesService` overridden. For a refinement you can open in the workspace, see [editions refining events](#shipped-example-of-editions-refining-events) below.

```toml
# splent_feature_notes_tags/pyproject.toml
[tool.splent.refinement]
refines = "splent_feature_notes"

[tool.splent.refinement.extends]
models = [{ target = "Notes", mixin = "NotesTagsMixin" }]

[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

### The mixin

```python
# splent_feature_notes_tags/models.py
from splent_framework.db import db

class NotesTagsMixin:
    tags = db.Column(db.String(500), nullable=True, default="")

    def get_tags_list(self):
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(",") if t.strip()]

    def has_tag(self, tag):
        return tag.lower() in [t.lower() for t in self.get_tags_list()]
```

At startup, `FeatureIntegrator._apply_model_extensions()` injects `tags`, `get_tags_list()`, and `has_tag()` into the `Notes` model. No changes to `splent_feature_notes` needed.

### The service override

```python
# splent_feature_notes_tags/__init__.py
from splent_framework.refinement import refine_model, refine_service
from .models import NotesTagsMixin
from .services import NotesServiceWithTags

def init_feature(app):
    refine_model("Notes", NotesTagsMixin)
    refine_service(app, "NotesService", NotesServiceWithTags)
```

Routes using `service_proxy("NotesService")` automatically get the merged class.

---

## Illustrative example of auth_2fa refining auth

`auth_2fa` is not shipped either. It shows every kind of override at once.

```toml
# splent_feature_auth_2fa/pyproject.toml
[tool.splent.refinement]
refines = "splent_feature_auth"

[tool.splent.refinement.overrides]
services  = [{ target = "AuthenticationService", replacement = "AuthenticationService2FA" }]
templates = [{ target = "auth/login_form.html" }]
hooks     = [{ target = "layout.navbar.authenticated" }]

[tool.splent.refinement.extends]
models = [{ target = "User", mixin = "User2FAMixin" }]
routes = [{ blueprint = "auth", module = "routes_2fa" }]
```

The module named in `routes` (here `routes_2fa.py` in the refiner package) is imported right before the base feature registers its blueprint, because Flask accepts no new routes on a registered blueprint. It should import only the base blueprint (`from splent_io.splent_feature_auth import auth_bp`) and decorate it with `@auth_bp.route(...)`. If the module is missing or fails to import, startup stops with `FeatureError` naming it. The framework applies every mixin declared under `extends.models` when the refiner loads, from the refiner's own `models.py`, before its `init_feature`. Also calling `refine_model()` in `init_feature` does no harm, because columns that already exist are skipped.

### Override service

```python
def init_feature(app):
    refine_model("User", User2FAMixin)
    refine_service(app, "AuthenticationService", AuthenticationService2FA)
```

`refine_service` builds a merged class inheriting from both, so `super()` works.

### Override template

Place the replacement at the same path.

```
splent_feature_auth_2fa/templates/auth/login_form.html
```

Flask searches blueprint template folders in registration order, so the first blueprint registered wins, and a refiner registers after its base. Left to Flask, the base template would win. The framework therefore prepends each refiner's template folder to the app's Jinja loader (`FeatureManager._apply_template_overrides`), which is what makes the override resolve first.

### Extend model

```python
# splent_feature_auth_2fa/models.py
class User2FAMixin:
    totp_secret = db.Column(db.String(32), nullable=True)
    totp_enabled = db.Column(db.Boolean, default=False)

    def verify_totp(self, token):
        import pyotp
        return pyotp.TOTP(self.totp_secret).verify(token)
```

`refine_model` injects these attributes of the mixin and of its base classes.

- `db.Column`, and `mapped_column(...)` with an explicit type
- `relationship(...)`
- `@declared_attr` returning any of those
- methods, `@property`, `@classmethod` and `@staticmethod` (bound to the model, so `Model.make()` returns a model instance)

Anything else (a plain constant, a nested class, a bare `Mapped[...]` annotation without a value, or a name the model already maps) is skipped with a warning in the log. Injected columns and relationships carry `info["splent_refiner"]` with the refiner's package name. Pass `refiner=` to `apply_model_mixin` to set it explicitly. Applying the same mixin twice, for example from `init_feature` and from the loader, is a silent no-op.

### Migrations for extended models

The refiner owns the migrations of the columns it injects. Migrate the base feature first (`db:upgrade`), then run `db:migrate` on the refiner. It generates the `add_column`, index and foreign key of each injected column. Review the generated file before applying it.

```
splent db:upgrade splent_feature_auth
splent db:migrate splent_feature_auth_2fa
```

`FEATURE_TABLES = set()` covers the tables of the feature's own models and, for a refiner, the columns its mixins inject into the base table, with their indexes and foreign keys. The refiner never creates or drops the base table and never touches the base table's own columns. An explicit set is added to that scope. It does not replace it. Own models are matched by package (`<org>.<feature>`, matched exactly, so `splent_feature_auth` does not claim the tables of `splent_feature_auth_2fa`). The columns a mixin adds to the base table are tagged with the refiner, so the base feature's autogenerate never includes them, not even in the `create_table` of a fresh database.

{: .note }
> If you remove a column from a mixin, write its `drop_column` by hand in the refiner's migration. Autogenerate no longer sees it as the refiner's column, so the refiner's `db:migrate` leaves it alone, while the base feature's `db:migrate` would drop it. Review the base feature's next migration and take that drop out of it.

### UVL constraint

```
auth_2fa => auth
```

UVL names features by their short name. The package name lives in the feature's `package` attribute, as in `auth_2fa {org 'splent-io', package 'splent_feature_auth_2fa'}`, so the constraint uses `auth_2fa` and `auth`. The framework orders feature loading by these constraints, so the refiner always loads after the base.

---

## Shipped example of editions refining events

`splent_feature_editions` is a full content feature (its own `Edition` model,
public archive at `/editions`, admin screen) that ALSO refines
`splent_feature_events`, so a recurring event gets a memory without the
events feature knowing about editions.

```toml
[tool.splent.refinement]
refines = "splent_feature_events"

[tool.splent.refinement.extends]
models = [{ target = "Event", mixin = "EventEditionMixin" }]

[tool.splent.refinement.overrides]
templates = [
    { target = "events/list.html" },        # programme of the current edition, by day
    { target = "events/detail.html" },      # the edition the event belongs to
    { target = "events/admin/list.html" },  # edition badge per event
    { target = "events/admin/form.html" },  # edition selector
]
```

Three details are worth copying.

- **The mixin adds a nullable FK** (`edition_id`, ON DELETE SET NULL). A
  product with events and no editions never sees the column; a product
  that removes an edition keeps its events.
- **The base admin form maps by model columns.** `events` builds the saved
  data by iterating `Event.__table__.columns`, so the selector the override
  adds to the form is persisted with no route change in the refiner
  (`projects` does the same for `research_projects`).
- **Templates read a lazy context object.** `inject_context_vars` returns
  `{"editions": EditionsContext()}`; the overridden events templates ask it
  for the current edition, its programme grouped by day or the edition of an
  event, and each answer costs a query only when a template asks.

The hand-written migration creates `edition` and alters `event`, because
autogenerate for the refiner only sees its own table.

---

## See also

- [Service locator](/foundations/extensibility/service-locator). How services are registered and resolved
- [Extension points](/foundations/extensibility/extension-points). Declaring what can be overridden
- [Template hooks](/foundations/extensibility/template-hooks). The hook system
