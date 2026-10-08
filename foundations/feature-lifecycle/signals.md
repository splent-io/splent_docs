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

When a user registers through `splent_feature_auth`, other features may need to react. A feature that keeps a profile per user must create one. A feature that confirms addresses must send the verification email. (Neither ships in the workspace today; they stand in for any listener.)

Without signals, `auth` would have to import and call those features directly, creating hard coupling.

---

## The pattern

### Emitter defines the signal

```python
# splent_feature_auth/signals.py
from splent_framework.signals.signal_utils import define_signal

user_registered = define_signal("user-registered", "splent_feature_auth")
```

`define_signal` creates the signal in the framework's shared blinker namespace and records its provider in the framework's signal registry. Signal names use hyphens, and `feature:contract` lists them under `provides.signals` (`user-registered` in auth's contract).

### Emitter sends when the event occurs

```python
# splent_feature_auth/services.py
user_registered.send(current_app._get_current_object(), user=user, **kwargs)
```

### Listeners subscribe in their own `signals.py`

```python
# splent_feature_profile/signals.py (illustrative)
from splent_framework.signals.signal_utils import connect_signal

@connect_signal("user-registered", "splent_feature_profile")
def on_user_registered(sender, user, **kwargs):
    # Create default profile
    ...
```

```python
# splent_feature_confirmemail/signals.py (illustrative)
from splent_framework.signals.signal_utils import connect_signal

@connect_signal("user-registered", "splent_feature_confirmemail")
def on_user_registered(sender, user, **kwargs):
    # Send verification email
    ...
```

`connect_signal` connects by name, so the listener never imports the producer. If the producer has not loaded yet, the handler is kept aside and connected when its `define_signal` runs, so load order does not matter. If the producer is not installed in the product, the handler simply never fires.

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
