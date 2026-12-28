---
layout: default
title: Audit and reports
parent: SPLENT Framework
permalink: /framework/audit-and-reports
nav_order: 12
---

# Audit and reports
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Record what an account did, report a service that failed, and hear which readiness check failed. The framework holds the API. Another feature of the product stores the trail or sends the alerts, and you never import it.

## Recording an action

```python
from splent_framework.audit import record_event

record_event(
    "note.withdrawn",
    target_type="note",
    target_id=note.id,
    data={"reason": reason},
)
```

Name the action `area.verb` in small letters. Anything else raises `ValueError`, even without a recorder. When no feature keeps the trail, the call does nothing and returns `False`.

The framework adds the client's address, its user agent, the [request id](#reading-the-request-id), the method and the endpoint. It never stores the URL.

### Arguments of `record_event`

| Argument | Means |
|----------|-------|
| `action` | `area.verb` in small letters, such as `account.deleted` |
| `target_type`, `target_id` | What it was done to. The id is kept as text |
| `actor` | An account, an account's id or `"system"`. By default the signed-in account, anonymous when nobody is, and `system` outside a request |
| `outcome` | `success` (default), `failure` or `denied` |
| `data` | Details as JSON values. A key that names a credential, such as `password` or `token`, loses its value. Past 4096 characters only the keys are kept |
| `session` | The session of the uncommitted write the event belongs to |

All but `action` are keyword only.

### Recording inside a write

```python
@connect_signal("note-deleting", "splent_feature_reports")
def forget(sender, note, session, **kwargs):
    record_event("report.entries_deleted", target_type="note", target_id=note.id, session=session)
```

With the `session` of an uncommitted write, such as the one a signal [sent inside a transaction](/framework/signals#signals-sent-inside-a-transaction) gives you, the event is saved or rolled back with that write. Without `session` it is kept at once.

---

## Storing the trail

```python
from splent_framework.audit import register_audit_recorder

register_audit_recorder(record, app)
```

A feature that stores the trail registers one function per app, from its `init_feature`. `record(event)` gets an `AuditEvent` and adds it to `event.session`, or keeps it at once when there is none. `audit_enabled()` tells you whether a recorder is registered.

A recorder that raises is logged, and `record_event` returns `False`.

An `AuditEvent` has `action`, `outcome`, `actor`, `actor_id`, `target_type`, `target_id`, `data`, `ip`, `user_agent`, `request_id`, `method`, `endpoint`, `occurred_at` (UTC) and `session`.

---

## Reporting a degraded service

```python
from splent_framework.observability import report_degraded

try:
    client.index(note)
except ConnectionError as exc:
    report_degraded("notes", "The search index is unreachable.", exc=exc, note_id=note.id)
```

Call it when you catch a failure and carry on. It logs a warning, passes a `Degradation` to every reporter, and never raises.

Alerts show `message` and group by it. Keep it the same every time, with no personal data, and put what varies in the keyword arguments.

A feature that sends alerts registers with `register_degradation_reporter(name, reporter, app)`. A `Degradation` has `feature`, `message`, `exc`, `context`, `request_id` and `occurred_at`.

---

## Reading the request id

```python
from splent_framework.observability import request_id
```

`request_id()` is the id of the current request, empty outside one. The audit trail and the degraded reports carry it. It takes the `X-Request-ID` a reverse proxy sets, when it looks like an id, and makes one otherwise.

```nginx
proxy_set_header X-Request-ID $request_id;
```

---

## Hearing the readiness probe
{: #readiness-listeners }

```python
from splent_framework.health import register_readiness_listener

register_readiness_listener("alerts", on_probe, app)
```

After every `/readyz` probe, `on_probe(failed)` gets the names of the checks that failed, or an empty list when the app is ready. A check that did not answer before `SPLENT_READY_TIMEOUT` counts as failed. See [health probes](/framework/application-initialization#health-probes).

The listener runs in the probe's thread, so return at once and do anything slow in a thread of your own. One that raises is logged and changes nothing. Calling `run_readiness_checks(app)` yourself does not call the listeners.
