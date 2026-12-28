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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A feature announces business events through [blinker](https://pypi.org/project/blinker/) signals, and others react without the sender knowing. You add or remove a listener without touching the sender. The API is in [Signals](/framework/signals).

---

## Defining and sending a signal
{: #the-pattern }

```python
# splent_feature_notes/signals.py
from splent_framework.signals.signal_utils import define_signal

note_created = define_signal("note-created", "splent_feature_notes")
```

```python
# splent_feature_notes/services.py
note_created.send(current_app._get_current_object(), note=note)
```

Signal names use hyphens, and `feature:contract` lists them under `provides.signals`.

---

## Listening to a signal
{: #listening }

Connect in your feature's own `signals.py`, by name.

```python
# splent_feature_reports/signals.py
from splent_framework.signals.signal_utils import connect_signal

@connect_signal("note-created", "splent_feature_reports")
def on_note_created(sender, note, **kwargs):
    ...  # count the note in today's report
```

Load order does not matter. If the sender is not installed, the handler never fires.

---

## Signals or template hooks
{: #signals-or-template-hooks }

| Mechanism | Layer | Use it to |
|-----------|-------|-----------|
| Signals | Business logic | React to domain events, such as an order placed |
| [Template hooks](/foundations/extensibility/template-hooks) | Presentation | Put HTML into another feature's templates |
