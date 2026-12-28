---
layout: default
title: schedule:list
parent: Scheduled jobs
grand_parent: SPLENT CLI
permalink: /cli/schedule/list
nav_order: 1
---

# schedule:list
{: .no_toc }

`schedule:list` shows the [scheduled jobs](/framework/schedule) of the selected product. For each one it prints when it runs, when it runs next, how its last run ended and its command.

```bash
splent schedule:list
```

```
  Scheduler on
  store redis, leader web-1:41 seen 12 s ago
  notes.purge    0 5 * * 0       next 2026-11-29 05:00  ok 2026-11-22 05:00, 4 s  (declared 30 4 * * *)
                 splent feature:notes purge --older-than 90
  mail.retry     */15 * * * *    next 2026-11-25 10:15  running
                 splent feature:mail retry
  notes.digest   off (the product's [tool.splent.schedule])
```

| It says | Means |
|---------|-------|
| `(declared ...)` | The product moved the job. This is the time the feature declared |
| `running` | A run of the job is going on now |
| `off` | The product turned the job off |
| A line in red | The job cannot be used, with the reason |

The next and the last run are times on the product's time zone (see [On which clock](/framework/schedule#on-which-clock)).

It needs a selected product (`SPLENT_APP`). To run a job now, use [`schedule:run`](/cli/schedule/run).

---

## Checking from a monitor

```bash
splent schedule:list --check
```

It exits with 1 and names the problem when any of these is true:

- a job cannot be used;
- the last run of a job did not end well;
- the scheduler is on, but no process has led for three times the lock's ttl (270 seconds).

`--json` prints the same as JSON, with a `problems` list. The list is filled in with `--check`.
