---
layout: default
title: Signals
parent: SPLENT Framework
permalink: /framework/signals
nav_order: 8
---

# Signals
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

A signal lets one feature say that something happened, and lets other features react, without either importing the other. Use one when a change in your feature should trigger work that belongs to someone else, such as counting a new note in a report.

```python
# notes/signals.py
from splent_framework.signals.signal_utils import define_signal

note_created = define_signal("note-created", "splent_feature_notes")
```

```python
# reports/signals.py
from splent_framework.signals.signal_utils import connect_signal


@connect_signal("note-created", "splent_feature_reports")
def on_note_created(sender, note, **kwargs):
    db.session.add(ReportEntry(note_id=note.id))
    db.session.commit()
```

Without reports in the product, the signal fires and nobody listens. Notes never breaks.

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

---

## Defining and sending a signal

```python
from flask import current_app

from splent_io.splent_feature_notes.signals import note_created

note = self.create(title=title, content=content)
note_created.send(current_app._get_current_object(), note=note)
```

`define_signal(name, provider)` creates a [blinker](https://blinker.readthedocs.io/) signal and records your feature as its provider. Send it with `.send()`, a sender and any keyword arguments your listeners need.

Put your definitions in the feature's `signals.py`. The framework imports it while it loads the feature, so everything is wired at start. `feature:create` scaffolds one with commented examples.

## Connecting to a signal
{: #connecting-to-a-signal-consumer }

```python
from splent_framework.signals.signal_utils import connect_signal


@connect_signal("note-created", "splent_feature_reports")
def on_note_created(sender, note, **kwargs):
    ...
```

`connect_signal(signal_name, listener_feature)` takes the signal name and your feature's package name. Accept `**kwargs`, so a producer can add arguments without breaking you.

Load order does not matter. A listener that loads before its producer waits, and `define_signal` attaches it later. If the producer is not in the product, the listener never fires and nothing fails.

## Letting a listener veto

```python
results = note_submitting.send(None, form=request.form, remoteip=request.remote_addr)
if any(value is False for _, value in results):
    flash("Your note was not accepted.")
    return redirect(request.referrer)
```

`.send()` returns a list of `(receiver, return_value)` pairs, so listeners can answer. Send a signal before you store something, and refuse when any listener returns `False`.

```python
@connect_signal("note-submitting", "splent_feature_spam_filter")
def check_note(sender, form=None, remoteip=None, **kwargs):
    return check("note", form, remoteip)
```

A spam filter answers `False` for spam and `None` to let it through. The form never knows the filter is there.

## Reacting inside the same transaction
{: #signals-sent-inside-a-transaction }

```python
@connect_signal("note-deleting", "splent_feature_reports")
def delete_entries_of_deleted_note(sender, note, session, **kwargs):
    for entry in session.query(ReportEntry).filter_by(note_id=note.id).all():
        session.delete(entry)
```

A producer may send a signal from a SQLAlchemy `before_flush` listener, with the row and the `session`. The signal then covers every way the row changes, from the feature's own pages, the admin panel or the terminal.

Write through that `session` and never commit. Your rows go in the same transaction, and a rollback undoes both. For work outside the database, such as a mail, [enqueue a task](/framework/tasks), which waits for the commit and is dropped on a rollback.

{: .note }
> A bulk `query.delete()` or `query.update()` skips the session, so it sends no such signal.

## Declaring signals in the contract

```toml
[tool.splent.contract.provides]
signals = ["note-created", "note-deleting", "note-submitting"]
```

```toml
[tool.splent.contract.requires]
signals = ["note-submitting", "order-submitting"]
```

The contract in your feature's `pyproject.toml` lists the signals it sends and the ones it listens to. You rarely write it by hand.

```bash
splent feature:contract splent_feature_notes --write
```

`feature:contract` reads the `define_signal` and `connect_signal` calls in your `signals.py`, shows what differs from the declaration, and `--write` updates it. `feature:xray --validate` reports two features that provide the same signal.

{: .note }
> Nothing checks that a product provides every signal its features require. A listener whose signal nobody defines is harmless, it never fires.

## Seeing who sends and who listens

```bash
splent product:signals
```

```
  SIGNAL             EMITTED BY            LISTENERS
  ────────────────────────────────────────────────────────────────────
  note-created       splent_feature_notes  splent_feature_reports
  note-deleting      splent_feature_notes  splent_feature_reports
  note-submitting    splent_feature_notes  splent_feature_spam_filter
```

## Signals or template hooks

Use a signal to trigger work in another feature, and a [template hook](/framework/template-system) to add HTML to a shared page.

| | Signals | Template hooks |
|---|---------|----------------|
| For | Business events | UI extension points |
| Runs during | Request handling and service calls | Template rendering |
| API | `define_signal`, `connect_signal` | `register_template_hook`, `get_template_hooks` |

---

## Reference

### The registry

`splent_framework.signals.registry` keeps every signal with its provider and listeners. `product:signals` reads it.

| Function | Description |
|----------|-------------|
| `register_signal(name, signal, provider)` | Records a signal definition |
| `register_listener(signal_name, listener)` | Records that a feature listens to a signal |
| `get_signal(name)` | A registered signal by name, or `None` |
| `get_registry()` | The whole registry |
| `clear_registry()` | Empties it, for test teardown |

---

## See also

- [Template system](/framework/template-system), template hooks for the UI
- [Feature loading](/framework/feature-loading), how `signals.py` is imported
- [`product:signals`](/cli/product/signals) and [`feature:contract`](/cli/feature/contract)
