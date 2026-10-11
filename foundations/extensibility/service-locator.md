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

Features register replaceable service classes on `app.splent_services`. Routes look up the current implementation at request time, after every feature, refiners included, has loaded.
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

`service_proxy` resolves the registered class at request time, the way Flask resolves `current_app`.

{: .important }
> Never import the service class in routes (`from .services import NotesService`). The import creates the instance at module load, before refiners have registered their overrides.

---

## Refiner overrides

```python
# splent_feature_notes_tags/__init__.py
from splent_framework.refinement import refine_service
from .services import NotesServiceWithTags

def init_feature(app):
    refine_service(app, "NotesService", NotesServiceWithTags)
```

`refine_service` builds a class that inherits from both `NotesServiceWithTags` and `NotesService`, so `super()` works, and `service_proxy("NotesService")` returns it. The refiner declares what it replaces.

```toml
[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

- A `refine_service` call from a feature that does not declare the service stops startup with `FeatureError`, and so does a second refiner of the same service, since a service has one replacement per product.
- The boot also checks the declarations of all refiners against each other before any feature loads.
- A call from outside any feature package (a test, a script) is not checked.
- `register_service` under another feature's service name bypasses these checks and silently wins. A refiner always uses `refine_service`.

`refine_service` accepts three shapes.

| Replacement class | Result |
|-------------------|--------|
| A plain class without `__init__` | Merged with the base service. Its methods win, and `super()` reaches the base |
| A subclass of the base service, such as `class NotesServiceWithTags(NotesService)` | Registered as it is |
| A class with its own `__init__` that does not subclass the base service, such as one deriving from `BaseService` with its own repository | Rejected at startup with `FeatureError`, because once merged its `super().__init__(...)` would reach the base service's `__init__`. Drop the `__init__`, or subclass the base service |

---

## See also

- [Services](/framework/architecture-layers/services). The service layer
- [Refinement](/foundations/extensibility/refinement). Every kind of override
