---
layout: default
title: Signals
parent: SPLENT Framework
permalink: /framework/signals
nav_order: 8
---

# Signals
{: .no_toc }

A signal lets a feature announce that something happened and lets other features react, without either one importing the other. Signals are [blinker](https://blinker.readthedocs.io/) signals kept in one registry, so [`product:signals`](/cli/product/signals) can show who emits what and who listens.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 290" role="img" aria-labelledby="sg-fig-title">
  <title id="sg-fig-title">A producer sends a signal and every listener answers</title>
  <defs>
    <marker id="sg-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRODUCER</text>
  <text x="280" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">REGISTRY</text>
  <text x="540" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">LISTENERS</text>

  <rect x="20" y="34" width="220" height="110" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">notes</text>
  <text x="36" y="82" font-size="11" fill="var(--fg-muted)">signals.py</text>
  <text x="36" y="98" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">define_signal(...)</text>
  <text x="36" y="118" font-size="11" fill="var(--fg-muted)">routes.py</text>
  <text x="36" y="134" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">note_submitting.send()</text>

  <line x1="242" y1="89" x2="276" y2="89" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sg-arrow)"/>

  <rect x="280" y="34" width="200" height="110" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="296" y="58" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">note-submitting</text>
  <text x="296" y="84" font-size="11" fill="var(--fg-muted)">provided by notes</text>
  <text x="296" y="102" font-size="11" fill="var(--fg-muted)">listeners recorded</text>
  <text x="296" y="128" font-size="11" fill="var(--fg)">a blinker NamedSignal</text>

  <line x1="482" y1="70" x2="536" y2="60" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sg-arrow)"/>
  <line x1="482" y1="108" x2="536" y2="118" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sg-arrow)"/>

  <rect x="540" y="34" width="200" height="50" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="556" y="55" font-size="12.5" font-weight="600" fill="var(--fg-strong)">spam_filter</text>
  <text x="556" y="73" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">@connect_signal(...)</text>
  <rect x="540" y="94" width="200" height="50" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="556" y="115" font-size="12.5" font-weight="600" fill="var(--fg-strong)">a feature of yours</text>
  <text x="556" y="133" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">@connect_signal(...)</text>

  <path d="M 640 146 V 168 H 130 V 150" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#sg-arrow)"/>
  <text x="385" y="188" text-anchor="middle" font-size="12" fill="var(--fg)">each listener's answer comes back, and a False vetoes the note</text>

  <rect x="20" y="206" width="720" height="66" rx="10" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="3 6"/>
  <text x="36" y="232" font-size="12" fill="var(--fg)">A listener that loads before its producer waits in a pending list, and define_signal attaches it.</text>
  <text x="36" y="254" font-size="12" fill="var(--fg)">Without the producer installed, the listener never fires and nothing fails.</text>
</svg>
<figcaption>Neither side imports the other. The registry knows the provider and the listeners of each signal, which is what <code>product:signals</code> prints.</figcaption>
</figure>

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Why signals

When a note is created, a reports feature may need to count it. Called directly, notes would import reports.

| Notes calls reports directly | Notes sends `note-created` |
|------------------------------|----------------------------|
| Without reports in the product, notes fails on import | Without reports, the signal fires and nobody listens |
| Each new reaction (a follower's mail, a search index) means editing notes | A new reaction is one more `@connect_signal` in its own feature |
| The coupling hides inside service methods | `product:signals` lists who emits and who listens |

```python
# splent_feature_notes/signals.py. Notes defines the signal
from splent_framework.signals.signal_utils import define_signal

note_created = define_signal("note-created", "splent_feature_notes")
```

```python
# splent_feature_notes/services.py. Notes emits it
from splent_io.splent_feature_notes.signals import note_created

class NotesService(BaseService):
    def create_note(self, title, content, **kwargs):
        note = self.create(title=title, content=content)

        # Notes knows nothing about reports, followers, mail...
        note_created.send(self, note=note, **kwargs)
        return note
```

```python
# splent_feature_reports/signals.py. Reports reacts
from splent_framework.signals.signal_utils import connect_signal

@connect_signal("note-created", "splent_feature_reports")
def on_note_created(sender, note, **kwargs):
    entry = ReportEntry(note_id=note.id, kind=kwargs.get("kind", "note"))
    db.session.add(entry)
    db.session.commit()
```

---

## Defining a signal (producer)

`define_signal(name, provider)` from `splent_framework.signals.signal_utils` creates a blinker `NamedSignal` and records it in the registry with its provider.

**File**. `splent_feature_notes/signals.py`

```python
"""
Signals emitted by the notes feature.

Other features can listen to these signals to react to notes events
without importing notes' internal modules.
"""

from splent_framework.signals.signal_utils import define_signal

note_created = define_signal("note-created", "splent_feature_notes")
```

The producer emits with `.send()`, a sender and keyword arguments. Once `NotesService.create_note` has stored the note, it sends the app as sender and passes on every form field it did not consume.

```python
from splent_io.splent_feature_notes.signals import note_created

# inside create_note(), after note = self.create(**note_data)
from flask import current_app

note_created.send(current_app._get_current_object(), note=note, **kwargs)
```

`.send()` returns a list of `(receiver, return_value)` pairs, so listeners can answer. A producer uses this to let any listener veto: notes sends `note-submitting` before it stores a note, and a listener that returns `False` refuses the submission.

```python
from splent_framework.signals.signal_utils import define_signal

note_submitting = define_signal("note-submitting", "splent_feature_notes")
note_created = define_signal("note-created", "splent_feature_notes")
```

```python
results = note_submitting.send(
    None, form=request.form, remoteip=request.remote_addr
)
if any(value is False for _, value in results):
    # a listener vetoed the submission, so flash a message and redirect back
    ...
```

---

## Connecting to a signal (consumer)

`connect_signal(signal_name, listener_feature)` takes the signal name and the listener's package name, and records the listener in the registry. A feature that vetoes a form submission, a spam filter say, is a consumer of the `*-submitting` signals of the forms it protects, and answers `False` for a submission it refuses.

**File**. `splent_feature_spam_filter/signals.py`

```python
from splent_framework.signals.signal_utils import connect_signal

from splent_io.splent_feature_spam_filter.services import check


@connect_signal("note-submitting", "splent_feature_spam_filter")
def check_note(sender, form=None, remoteip=None, **kwargs):
    return check("note", form, remoteip)


@connect_signal("order-submitting", "splent_feature_spam_filter")
def check_order(sender, form=None, remoteip=None, **kwargs):
    return check("order", form, remoteip)
```

`check` returns None for a form the product does not protect, which lets the submission through, and `False`, which refuses it, for a submission it takes for spam. Neither producer knows the filter is there.

When the signal is not defined yet (the producer loads later, or is not installed), the handler waits in a pending list, and `define_signal()` attaches it when the producer defines the signal. Load order therefore does not matter, and without the producer the handler never fires.

---

## Signals sent inside a transaction

A producer can send a signal while a row is changing, from a SQLAlchemy `before_flush` listener on the database session, with the row and the `session`. The signal then covers every way the row changes: the feature's own screens, the admin panel's generic CRUD, the terminal. A bulk `query.delete()` or `query.update()` bypasses the session and is not announced.

Notes sends `note-deleting` this way, before the row goes. A feature with rows pointing at the note removes them through that `session`, with `session.delete(row)` and never a commit. They go in the same transaction as the note, and if the database still refuses the deletion, everything rolls back.

```python
from splent_framework.signals.signal_utils import connect_signal

from splent_io.splent_feature_reports.models import ReportEntry


@connect_signal("note-deleting", "splent_feature_reports")
def delete_entries_of_deleted_note(sender, note, session, **kwargs):
    for entry in session.query(ReportEntry).filter_by(note_id=note.id).all():
        session.delete(entry)
```

A receiver writes through `session` and never commits, so its rows go in the same transaction as the change and a rollback undoes both. Work outside the database, a mail, waits for the commit: a task enqueued there with `splent_framework.tasks.enqueue` waits for it and is dropped on a rollback.

---

## The signals.py convention

A feature may ship a `signals.py` at the root of its package. The framework imports it while loading the feature, with `routes`, `models` and `hooks`, so definitions and connections are registered at startup with no wiring. A feature without one is skipped. `feature:create` scaffolds a `signals.py` with commented examples of `define_signal` and `connect_signal`.

```
splent_feature_notes/
  src/splent_io/splent_feature_notes/
    __init__.py
    signals.py          <-- defines "note-submitting", "note-created" and "note-deleting"
    routes.py
    ...

splent_feature_spam_filter/
  src/splent_io/splent_feature_spam_filter/
    __init__.py
    signals.py          <-- connects to "note-submitting" and "order-submitting"
    services.py
    ...
```

---

## Contract integration

A feature's `pyproject.toml` contract declares the signals it emits and listens to.

```toml
# splent_feature_notes/pyproject.toml
[tool.splent.contract.provides]
signals = ["note-created", "note-deleting", "note-submitting"]
```

```toml
# splent_feature_spam_filter/pyproject.toml
[tool.splent.contract.requires]
signals = ["note-submitting", "order-submitting"]
```

| Command | Checks |
|---------|--------|
| [`feature:contract`](/cli/feature/contract) | Infers both lists from the feature's `define_signal` and `connect_signal` calls and shows where they differ from the declaration. `--write` updates it. One feature against its own source, never a product |
| [`feature:xray --validate`](/cli/feature/xray) | Two features that provide the same signal |
| [`product:signals`](/cli/product/signals) | What a running product wires together |

No command checks that a product provides every signal its features require. A listener whose signal nobody defines is harmless, it waits in the pending list and never fires.

---

## Introspecting signals

```
splent product:signals
```

```
  my_product  —  3 signal(s)

  SIGNAL             EMITTED BY            LISTENERS
  ────────────────────────────────────────────────────────────────────
  note-created       splent_feature_notes  splent_feature_reports
  note-deleting      splent_feature_notes  splent_feature_reports
  note-submitting    splent_feature_notes  splent_feature_spam_filter
```

---

## Signals vs template hooks

| | Signals | Template hooks |
|---|---------|----------------|
| **Purpose** | Business logic events | UI extension points |
| **Direction** | Producer emits, consumers react | Layout defines slots, features fill them |
| **Runs during** | Request processing and service calls | Template rendering |
| **Example** | Notes emits "note-created", reports counts it | Notes registers a sidebar item in "layout.sidebar.authenticated.items" |
| **API** | `define_signal` / `connect_signal` | `register_template_hook` / `get_template_hooks` |

Use a signal to trigger side effects in other features, a [template hook](/framework/template-system) to contribute HTML to a shared layout.

---

## Signal registry internals

**File**. `splent_framework/signals/registry.py`, a module-level dict of every signal, its provider and its listeners.

| Function | Description |
|----------|-------------|
| `register_signal(name, signal, provider)` | Record a signal definition |
| `register_listener(signal_name, listener)` | Record that a feature listens to a signal |
| `get_signal(name)` | A registered signal by name, or `None` |
| `get_registry()` | The full registry, for introspection |
| `clear_registry()` | Reset every registration (test teardown) |

The registry fills at import time while features load, in any order. `register_listener` records a listener only when the signal is already registered, so `product:signals` does not list a consumer that loaded before its producer, although its handler fires.

---

## See also

- [Template system](/framework/template-system). Template hooks for UI extension
- [Feature loading](/framework/feature-loading). How `signals.py` is imported
- [`product:signals`](/cli/product/signals). List all signals in a product
- [`feature:contract`](/cli/feature/contract). Validate signal contracts
