---
layout: default
title: schedule:run
parent: Scheduled jobs
grand_parent: SPLENT CLI
permalink: /cli/schedule/run
nav_order: 2
---

# schedule:run
{: .no_toc }

## Introduction

`schedule:run` runs one [scheduled job](/framework/schedule) now, by the id `schedule:list` shows. It prints the job's output and records the run as the job's last one.

```bash
splent schedule:run notes.purge
```

```
  notes.purge: splent feature:notes purge --older-than 90
  Deleted 12 notes.
  ok in 4 s
```

It uses the scheduler's lock, so it does not start while another run of the job is going on, and says so. It runs a job the product turned off too, since you named it. It does not depend on `SPLENT_SCHEDULER`. The command exits with 0 when the job ended well and with 1 otherwise. A run started by hand is not reported as degraded: you see its outcome.

---

## Reference

| Argument | Description |
|----------|-------------|
| `JOB_ID` | The job, as `<feature>.<job>` |

### Requirements

- A selected product (`SPLENT_APP`). The command builds the product's app.

---

## See also

- [`schedule:list`](/cli/schedule/list).
- [Scheduled jobs](/framework/schedule).
