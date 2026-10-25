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

Features announce business events through [blinker](https://pypi.org/project/blinker/) signals. The emitting feature does not know who listens, so a listener can be added or removed without touching it.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## The problem

When somebody writes a note in `splent_feature_notes`, other features may need to react. A feature that keeps statistics counts it, and a feature that sends mail tells the people who follow the author. Without signals, `notes` would have to import and call them.

---

## The pattern

### The emitter defines the signal

```python
# splent_feature_notes/signals.py
from splent_framework.signals.signal_utils import define_signal

note_created = define_signal("note-created", "splent_feature_notes")
```

`define_signal` creates the signal in the framework's shared blinker namespace and records its provider. Signal names use hyphens, and `feature:contract` lists them under `provides.signals`.

### The emitter sends it when the event happens

```python
# splent_feature_notes/services.py
note_created.send(current_app._get_current_object(), note=note, **kwargs)
```

### Listeners subscribe in their own `signals.py`

```python
# splent_feature_reports/signals.py
from splent_framework.signals.signal_utils import connect_signal

@connect_signal("note-created", "splent_feature_reports")
def on_note_created(sender, note, **kwargs):
    # Count the note in today's report
    ...
```

```python
# splent_feature_followers/signals.py
from splent_framework.signals.signal_utils import connect_signal

@connect_signal("note-created", "splent_feature_followers")
def on_note_created(sender, note, **kwargs):
    # Mail the people who follow the author
    ...
```

`connect_signal` connects by name, so the listener never imports the producer. A handler whose producer has not loaded yet is kept aside and connected when its `define_signal` runs, so load order does not matter. If the producer is not installed, the handler never fires.

---

## Signals or template hooks

| Mechanism | Layer | Use it to |
|-----------|-------|-----------|
| Blinker signals | Business logic (services) | React to domain events, such as a user created or an order placed |
| [Template hooks](/foundations/extensibility/template-hooks) | Presentation (Jinja) | Put HTML into another feature's templates |

---

## See also

- [Template hooks](/foundations/extensibility/template-hooks). Integration in the presentation layer
- [Signals](/framework/signals). The API reference
