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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`schedule:list` shows every [scheduled job](/framework/schedule) of the selected product. For each job it prints when the job runs, when it runs next, how its last run ended, and the command it runs. It also shows whether the scheduler is on and which process leads.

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

In this product, `notes.purge` and `notes.digest` come from `splent_feature_notes`, and `mail.retry` from `splent_feature_mail`, which sends again the mails that lost their retries.

Both the next run and the last one are times on the product's time zone, the one `times on` names (see [On which clock](/framework/schedule#on-which-clock)).

`(declared ...)` appears when the product moved a job: it shows the time the feature declared. `running` means a run of the job is going on now. A job that cannot be used is listed in red, with the reason.

---

## Checking from a monitor

```bash
splent schedule:list --check
```

The command exits with 1 and names the problem when any of these is true:

- a job cannot be used;
- the last run of a job did not end well;
- the scheduler is on, but no process has led for three times the lock's ttl (270 seconds), so no server process has started it or none can reach its store.

`--json` prints the same as JSON, with a `problems` list.

---

## Reference

| Option | Description |
|--------|-------------|
| `--json` | Print it as JSON |
| `--check` | Exit with 1 when something needs attention (see above) |

### Requirements

- A selected product (`SPLENT_APP`). The command builds the product's app.

---

## See also

- [Scheduled jobs](/framework/schedule), declaring and changing them.
- [`schedule:run`](/cli/schedule/run), running one now.
