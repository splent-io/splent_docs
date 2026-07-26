---
layout: default
title: Signals
parent: Feature lifecycle
grand_parent: Foundations
permalink: /foundations/feature-lifecycle/signals
nav_order: 3
---

# Signal-based decoupling
{: .no_toc }

Features communicate business events through [blinker](https://pypi.org/project/blinker/) signals. The emitting feature has zero knowledge of who listens.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## The problem

When a user registers through `splent_feature_auth`, other features need to react.
- `splent_feature_profile` must create a default profile
- `splent_feature_confirmemail` must send a verification email

Without signals, `auth` would have to import and call those features directly, creating hard coupling.

---

## The pattern

### Emitter defines the signal

```python
# splent_feature_auth/signals.py
from blinker import Namespace

auth_signals = Namespace()
user_registered = auth_signals.signal("user_registered")
```

### Emitter sends when the event occurs

```python
# splent_feature_auth/services.py
user_registered.send(current_app._get_current_object(), user=new_user)
```

### Listeners subscribe in their own `signals.py`

```python
# splent_feature_profile/signals.py
from splent_io.splent_feature_auth.signals import user_registered

@user_registered.connect
def on_user_registered(sender, **kwargs):
    user = kwargs["user"]
    # Create default profile
    ...
```

```python
# splent_feature_confirmemail/signals.py
from splent_io.splent_feature_auth.signals import user_registered

@user_registered.connect
def on_user_registered(sender, **kwargs):
    user = kwargs["user"]
    # Send verification email
    ...
```

---

## Key properties

- **Auth has zero knowledge** of listeners. It emits; it never imports downstream features.
- **Adding or removing a listener** requires no changes to the emitting feature.
- **Signals are for business logic** (user created, order placed). For **presentation-layer** integration, use [template hooks](/foundations/extensibility/template-hooks).

---

## Signals vs template hooks

| Mechanism | Layer | Use case |
|-----------|-------|----------|
| Blinker signals | Business logic (services) | React to domain events |
| Template hooks | Presentation (Jinja) | Inject HTML into templates |

---

## See also

- [Template hooks](/foundations/extensibility/template-hooks). Presentation-layer integration
- [Signals framework page](/framework/signals). API reference
