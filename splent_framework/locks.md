---
layout: default
title: Locks
parent: SPLENT Framework
permalink: /framework/locks
nav_order: 23
---

# Locks
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Let one request through at a time, across every worker of the product. Use a lock when your code looks at something, decides, and then writes. Booking the last seat is one case. Without a lock, two requests that arrive together both see the seat free, and both book it.

```python
from splent_framework.db import db
from splent_framework.locks import lock


class SeatService(BaseService):
    @lock("seats")
    def book(self, user, show):
        if self.repository.count_free(show) == 0:
            return None
        seat = Seat(user_id=user.id, show_id=show.id)
        db.session.add(seat)
        db.session.commit()
        return seat
```

Everything that takes the same name waits in the same queue. Put `@lock("seats")` on the method that changes a booking too.

Commit before the lock ends. The next request sees only what is committed.

---

## Locking part of a function

```python
def book(self, user, show):
    with lock("seats"):
        seat = self.take_a_seat(user, show)
    if seat:
        send_ticket(seat)
    return seat
```

Keep slow work outside, such as an email or a call to another service. Everybody else waits while you hold the lock.

## Waiting and giving up

A request waits 10 seconds for its turn. Pass `wait` to change it.

```python
with lock("seats", wait=3):
    ...
```

After that it raises `LockBusy`, and nothing inside has run. If you do not catch it, the visitor gets a 503 that says when to try again.

## Rules

- Take the lock before you change anything. Taking it commits the session, so what you read inside is up to date.
- Do not take the same name again inside. It would wait for itself.
- Use one name for each thing that must not happen twice at once. Two products that share a database server do not wait for each other.

## Where it holds

| The database | The lock holds across |
|--------------|-----------------------|
| MariaDB, MySQL | Every worker and every replica |
| Any other, such as SQLite | One process, with a warning in the log |

If a worker dies while it holds a lock, the lock is free again.

## Reference

| Name | What it is |
|------|------------|
| `lock(name, wait=10)` | Holds `name` while a block or a decorated function runs |
| `LockBusy` | Raised when the turn does not come in time. `lock_name` says which one |
