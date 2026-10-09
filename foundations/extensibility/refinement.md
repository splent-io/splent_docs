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

A refinement feature declares `[tool.splent.refinement]` in its `pyproject.toml`, specifying exactly what it overrides, extends, or adds. At startup the framework orders every refiner after the feature it refines, checks the declarations against the base's [extension points](/foundations/extensibility/extension-points), checks that no two refiners collide, and only then loads the features and applies the changes.

Refinement is the last of three ways to change another feature. Before writing a refiner, read [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). Most changes are better done by composing (filling the base's hook slots, calling its services), and a base that lacks a slot can usually open one.

A refiner refines a base that refines nothing. Chains of refiners are not supported, and a feature that other features refine cannot refine anything itself.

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

The module named in `routes` (here `routes_2fa.py` in the refiner package) is imported right before the base feature registers its blueprint, because Flask accepts no new routes on a registered blueprint. It should import only the base blueprint (`from splent_io.splent_feature_auth import auth_bp`) and decorate it with `@auth_bp.route(...)`. If the module is missing or fails to import, startup stops with `FeatureError` naming it. A rule it adds that repeats a URL of the base blueprint, or of another refiner, for an overlapping HTTP method also stops startup (`duplicate-route`), since Flask would answer with the first one and never reach the other. The framework applies every mixin declared under `extends.models` when the refiner loads, from the refiner's own `models.py`, before its `init_feature`. Also calling `refine_model()` in `init_feature` does no harm, because applying the same mixin again from the same refiner is a silent no-op.

### Override service

```python
def init_feature(app):
    refine_model("User", User2FAMixin)
    refine_service(app, "AuthenticationService", AuthenticationService2FA)
```

`refine_service` builds a merged class inheriting from both, so `super()` works.

A feature that calls `refine_service` must declare the service in `[tool.splent.refinement.overrides] services`, otherwise startup stops with `FeatureError` asking for the declaration. Two refiners of the same service are an error too, whether they declared it or not. Calls made outside any feature package (a test, a script, an app without a refinement registry) are not checked and keep working.

### Override template

Place the replacement at the same path, and declare it in `overrides.templates`.

```
splent_feature_auth_2fa/templates/auth/login_form.html
```

Flask searches blueprint template folders in registration order, so the first blueprint registered wins, and a refiner registers after its base. Left to Flask, the base template would win. Once every feature has loaded, the framework therefore puts a loader in front of the blueprints' that serves **only the declared paths**, from the `templates/` folder of the refiner's package (found through the package, not through a blueprint name). The product's own templates still come first, so a product can always override a refiner. Every other file the refiner ships is resolved the usual Flask way.

Two rules keep this honest. A refiner that ships a file at a path its base also ships, without declaring it, stops startup (`undeclared-template`), so a stray copy cannot shadow the base by accident. A refiner that declares an override it does not ship stops startup too (`missing-template`).

Prefer a slot over a template override when you can. Your copy has to follow every change the base makes to its template, and it hides every slot the base opens there. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose#refine).

### Override hook

```python
# splent_feature_auth_2fa/hooks.py (illustrative)
from splent_framework.hooks.template_hooks import replace_template_hook

replace_template_hook("layout.navbar.authenticated", navbar_with_2fa_badge)
```

`replace_template_hook` takes **the base's own callbacks** out of the slot and adds yours. Callbacks other features registered in the same slot stay. The slot must be declared in `overrides.hooks`, otherwise startup stops with `FeatureError`. A replacement asked for while the features are still loading waits until all of them have loaded, so the base's callbacks are always there to replace, and the new callback takes the place of the call in the render order. A declared hook override that the refiner never applies logs a WARNING at startup, because the base's callbacks then stay in the slot. See [Template hooks](/foundations/extensibility/template-hooks#hook-replacement).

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

Anything else (a plain constant, a nested class, a bare `Mapped[...]` annotation without a value) is skipped with a warning in the log. Injected columns and relationships carry `info["splent_refiner"]` with the refiner's package name. Pass `refiner=` to `apply_model_mixin` to set it explicitly.

The framework records, per model, which refiner injected each attribute. Applying the same mixin again from the same refiner, for example from `init_feature` and from the loader, is a silent no-op. Anything else that would overwrite an attribute stops startup with `FeatureError`, and nothing of that mixin is applied.

- **Another refiner already added it** (`attribute-twice`). Two refiners of one base cannot add an attribute of the same name to the same model, nor two columns that map to the same table column. Rename it in one mixin, or declare the two features incompatible in the UVL with `!(a & b)`.
- **The base model already defines it** (`shadows-base`). A refiner cannot replace a column, relationship or plain attribute of its base. A method, property, classmethod or staticmethod may replace the base's one only when marked with the standard `@typing.override` decorator. For a property, put `@override` right above the `def`, below `@property`, because a property object cannot carry the mark. Not even a marked method may replace a column or relationship of the base.

```python
from typing import override

class User2FAMixin:
    @override
    def display_name(self):       # replaces the base's display_name on purpose
        return f"{self.email} (2FA)" if self.totp_enabled else self.email

    @property
    @override                     # below @property, so the mark survives
    def badge(self):
        return "2FA" if self.totp_enabled else ""
```

A declared refiner's model is looked up inside its base's package, so two features with a model of the same name do not confuse it. A `refine_model` call that no refinement declares looks the model up by class name across the product, fails when two mapped models share that name, and logs a WARNING asking to declare the refinement.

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

UVL names features by their short name. The package name lives in the feature's `package` attribute, as in `auth_2fa {org 'splent-io', package 'splent_feature_auth_2fa'}`, so the constraint uses `auth_2fa` and `auth`. The constraint keeps the SPL honest, so no product selects the refiner without its base.

The load order does not depend on it. The framework adds an edge from each refiner to its base, read from the refinement metadata (the feature's `pyproject.toml` in development, `splent.contracts.json` in a built image), on top of the UVL constraints. A refiner listed before its base in the product's `pyproject.toml` still loads, migrates and seeds after it, with or without a UVL model. [`feature:order`](/cli/feature/order) shows the result.

---

## Collisions between refiners

Several refiners of one base are fine as long as they do not claim the same thing. Before any feature loads, the framework collects what every refiner declares and brings (the mixin classes, the base models, the template files) and runs the shared conflict rules on it. Any collision stops startup with one `FeatureError` that lists them all, in strict and non-strict mode alike.

In the output below `seasons` and `festival` are hypothetical refiners of `events`. `editions` overrides no template of `events`, it fills the slots `events` opens.

```
The refiners of this product collide, so it cannot start.
  - splent_feature_festival and splent_feature_seasons both override the template events/list.html of splent_feature_events. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(festival & seasons).
  - splent_feature_editions and splent_feature_seasons both add edition_id to the model Event of splent_feature_events. Rename it in one of the mixins, or declare them incompatible in the UVL with !(editions & seasons).
```

The same rules run before boot in [`product:validate`](/cli/product/validate) (phase 4), which also warns about pairs of refiners the SPL allows together, and in the pre-flight of `product:derive` and `product:build`. The list of rules is in [Validation](/foundations/extensibility/validation#collisions-between-refiners).

To run the check this early, the framework imports each refiner's and each base's `models` module before the features load. A refiner's package `__init__` therefore runs before its base has loaded. Keep it free of work that needs the base, and do that work in `init_feature`, which still runs in load order.

---

## Shipped example of editions refining events

`splent_feature_editions` is a full content feature (its own `Edition` model,
public archive at `/editions`, admin screen) that also refines
`splent_feature_events`, so a recurring event gets a memory without the
events feature knowing about editions. It refines as little as it can. The
only refinement is a model extension.

```toml
[tool.splent.refinement]
refines = "splent_feature_events"

[tool.splent.refinement.extends]
models = [{ target = "Event", mixin = "EventEditionMixin" }]
```

Everything it shows on the events pages goes through slots that `events`
opens (`events.list.title`, `events.list.hero`, `events.list.content`,
`events.detail.before_meta`, `events.admin.list.actions`,
`events.admin.list.event_meta` and `events.admin.form.fields`), filled from
the `hooks.py` of `editions`. Earlier versions overrode the four events
templates with near copies. [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose#worked-example-of-events-and-editions)
walks through the change.

Three details are worth copying.

- **The mixin adds a nullable FK** (`edition_id`, ON DELETE SET NULL). A
  product with events and no editions never sees the column, and a product
  that removes an edition keeps its events.
- **The base admin form maps by model columns.** `events` builds the saved
  data by iterating `Event.__table__.columns`, so the selector `editions`
  puts in the `events.admin.form.fields` slot is persisted with no route
  change in the refiner (`projects` does the same for `research_projects`).
- **Callbacks share one context per request.** `current_context()` builds
  one `EditionsContext` per request, which the slot callbacks and
  `inject_context_vars` both use. It answers the current edition, its
  programme grouped by day or the edition of an event, and each answer costs
  a query only when something asks. With no current edition the callbacks
  return an empty string and `events` renders its own markup.

The hand-written migration creates `edition` and alters `event`, because
autogenerate for the refiner only sees its own table.

---

## See also

- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). When to write a refiner at all
- [Validation](/foundations/extensibility/validation). Declaration rules and collisions between refiners
- [Service locator](/foundations/extensibility/service-locator). How services are registered and resolved
- [Extension points](/foundations/extensibility/extension-points). Declaring what can be overridden
- [Template hooks](/foundations/extensibility/template-hooks). The hook system
