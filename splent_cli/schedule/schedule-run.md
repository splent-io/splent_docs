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

`schedule:run` runs one [scheduled job](/framework/schedule) now, by the id [`schedule:list`](/cli/schedule/list) shows, as `<feature>.<job>`. It prints the job's output and records the run as the job's last one.

```bash
splent schedule:run notes.purge
```

```
  notes.purge: splent feature:notes purge --older-than 90
  Deleted 12 notes.
  ok in 4 s
```

It exits 0 when the job ended well and 1 otherwise.

- It does not start while another run of the job is going on, and says so.
- It also runs a job the product turned off, and works whatever `SPLENT_SCHEDULER` says.
- A failed run started by hand is not reported as degraded.

It needs a selected product (`SPLENT_APP`), whose app it builds.
