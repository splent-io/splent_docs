---
layout: default
title: Service locator
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/service-locator
nav_order: 3
---

# Service locator
{: .no_toc }

Features register replaceable service classes on `app.splent_services`. Routes look up the current implementation at request time, after all features (including refiners) have loaded.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Base feature registers

```python
# splent_feature_notes/__init__.py
from splent_framework.services.service_locator import register_service
from .services import NotesService

def init_feature(app):
    register_service(app, "NotesService", NotesService)
```

---

## Routes consume via proxy

```python
# splent_feature_notes/routes.py
from splent_framework.services.service_locator import service_proxy

notes_service = service_proxy("NotesService")

@notes_bp.route("/notes/", methods=["GET"])
@login_required
def index():
    notes = notes_service.get_by_user(current_user.id)
    ...
```

`service_proxy` resolves the registered class at request time. Same pattern Flask uses with `current_app`.

{: .important }
> Never import the service class directly in routes (`from .services import NotesService`). Direct imports create the instance at module load, before refiners have registered overrides. Use `service_proxy()` instead.

---

## Refiner overrides

```python
# splent_feature_notes_tags/__init__.py
from splent_framework.refinement import refine_service
from .services import NotesServiceWithTags

def init_feature(app):
    refine_service(app, "NotesService", NotesServiceWithTags)
```

`refine_service` builds a merged class inheriting from both `NotesServiceWithTags` and `NotesService`, so `super()` works correctly. Routes using `service_proxy("NotesService")` automatically get the merged class.

The refiner must declare what it replaces.

```toml
[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

A `refine_service` call from a feature that does not declare the service stops startup with `FeatureError`, and so does a second refiner of the same service, since a service has one replacement per product. The boot also checks the declarations of all refiners against each other before any feature loads. A call made outside any feature package (a test, a script) is not checked. `register_service` under another feature's name bypasses these checks and silently wins, so a refiner should always use `refine_service`.

`refine_service` accepts three shapes. A plain class without `__init__` is merged with the base service, so its methods win and `super()` reaches the base. A class that already subclasses the base service (for example `class NotesServiceWithTags(NotesService)`) is registered as is. `refine_service` does not support `__init__` in a class that does not subclass the base service (for example one that derives from `BaseService` and passes its own repository). It is rejected at startup with `FeatureError`, because once merged its `super().__init__(...)` would reach the base service's `__init__`. Either drop `__init__`, or subclass the base service directly.

---

## See also

- [Services](/framework/architecture-layers/services). The service layer architecture
- [Refinement](/foundations/extensibility/refinement). The full override mechanism
