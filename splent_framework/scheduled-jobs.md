---
layout: default
title: Scheduled jobs
parent: SPLENT Framework
permalink: /framework/schedule
nav_order: 22
---

# Scheduled jobs
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

Some feature commands have to run on their own, every few minutes or once a day: a purge, a retry sweep, a nightly backup. A feature declares them as **scheduled jobs**, and the product's own app runs them. You set up nothing on the host, and nothing has to be added to a crontab when a feature joins a product.

A job is one of the feature's [commands](/foundations/feature-anatomy/key-files#commandspy) and a cron expression. The product can move a job, give it another timeout or turn it off. Every process of the web server can run the scheduler, and a lock makes exactly one of them run the jobs.

---

## Declaring a job

A feature lists its jobs in its `pyproject.toml`, one entry per job:

```toml
[tool.splent.schedule]
purge = { command = "purge --older-than 90", cron = "30 4 * * *", timeout = 600, help = "Delete the notes older than 90 days." }
digest = { command = "digest", cron = "0 8 * * mon" }
```

| Field | Required | Meaning |
|-------|----------|---------|
| `command` | Yes | What follows `splent feature:<name>`. Its first word must be one of the commands the feature contributes |
| `cron` | Yes | When it runs, as a five-field cron expression |
| `timeout` | No | Seconds a run may take before it is stopped. Default 3600 |
| `help` | No | One sentence saying what the job does |

The job's id is `<feature>.<job>`, here `notes.purge` and `notes.digest`. A job's name uses lowercase letters, digits and dashes.

The table sits outside `[tool.splent.contract]`, so [`feature:contract`](/cli/feature/contract) and [`feature:release`](/cli/feature/release) keep it as you wrote it. Both refuse a job whose command the feature does not have, or whose cron cannot be read:

```
Error: [tool.splent.schedule] declares jobs that cannot run:
  splent_feature_notes: job 'purge' runs 'vacuum', which is not one of the feature's commands (digest, purge).
```

[`product:build`](/cli/product/build) copies each feature's table into `splent.contracts.json`, where the scheduler of a built image reads it.

### Cron expressions

The five fields are minute, hour, day of month, month and day of week. A field is `*`, a number, a range `a-b`, a step `*/n` or `a-b/n`, or a list of those separated by commas. Months and days of the week also take their English three-letter names, and day of week `0` and `7` are both Sunday. When both day fields are restricted, a day that matches either runs, as in cron. `@hourly`, `@daily`, `@weekly`, `@monthly` and `@yearly` are accepted too.

| Expression | Runs |
|------------|------|
| `*/15 * * * *` | Every quarter of an hour |
| `30 4 * * *` | Every day at 04:30 |
| `0 8 * * mon-fri` | Weekdays at 08:00 |
| `50 3 * * 0` | Sundays at 03:50 |

Times are on the product's time zone. See [On which clock](#on-which-clock).

### On which clock

The times of the expressions are read on `SCHEDULE_TIMEZONE`, an IANA name such as `Europe/Madrid`, `America/New_York` or `UTC`. Without it they follow the site's [`TIMEZONE`](/framework/configuration#environment-variables). Set it in the product's `[tool.splent.config]`:

```toml
[tool.splent.config]
SCHEDULE_TIMEZONE = "America/New_York"
```

A name the system does not know is an error in [`product:validate`](/cli/product/validate#phase-6-parameters). At start it is logged, and the jobs run on UTC.

Where the clock changes for daylight saving, a job at a fixed time runs once, as in cron:

| The clock | A job at a fixed time, such as `30 2 * * *` | A job with `*` in its minute or hour, such as `30 * * * *` |
|-----------|---------------------------------------------|------------------------------------------------------------|
| Jumps forward over 02:30 | Runs at the first minute after the jump | Has no run in the skipped hour |
| Shows 02:30 twice | Runs the first time only | Runs both times |

---

## Changing a job in your product

Your product decides in its own `pyproject.toml`, under the same table, by the job's id:

```toml
[tool.splent.schedule]
"notes.purge" = "0 5 * * 0"                          # another time
"notes.digest" = "off"                               # never
"backup.daily" = { cron = "0 2 * * *", timeout = 7200 }
```

A string is either `off` or a new cron expression. A table may set `cron`, `timeout` or both. [`product:validate`](/cli/product/validate) checks these entries in its parameters phase. It reports an id that no feature declares, a cron expression that cannot be read, and every job of the product's features that cannot run.

---

## When the scheduler runs

`SPLENT_SCHEDULER` in the environment decides:

| Value | Effect |
|-------|--------|
| Not set | On in the production profile, off in development and in the tests |
| `on` | On, in any profile |
| `off` | Off, in any profile |

So a development stack and the test suite run nothing on their own. To try the scheduler in development, set `SPLENT_SCHEDULER=on` in the product's `docker/.env`. To run one job now, use [`schedule:run`](/cli/schedule/run) instead.

---

## How it runs

The scheduler lives in the processes that serve requests. Each process starts it when it answers its first request, and the container's healthcheck sends one. A command such as `splent feature:notes purge`, a test client and a job's own process never start it.

```
  web container
  ├── server process 1   leads: starts the jobs that are due
  ├── server process 2   waits, and asks again every 30 seconds
  └── server process 3   waits
```

One process leads at a time. Every 30 seconds it starts each job whose minute has come since it last looked. The lock it holds expires after 90 seconds unless it is renewed. When the leading process goes away, because a worker restarted or the container was replaced, another one takes over within that time.

The lock lives in the product's Redis when it has one. The scheduler uses `SCHEDULE_REDIS_URL`, then the tasks' Redis (`TASKS_REDIS_URL`, `REDIS_TASKS_URL`), then `REDIS_URL`, then the cache's (`REDIS_CACHE_URL`). With Redis, several containers of one product still have only one leader. Without Redis, the locks are files in the container's temporary directory (`SCHEDULE_DIR` to choose another folder), which gives one leader per container.

A deploy replaces the web container, and the scheduler goes with it, on the new image. An autodeploy agent that replaces the web container needs nothing more.

### One run of a job

A run is `splent feature:<name> <command>`, in a process of its own, as the user and with the environment of the app.

- **No overlap.** A job never runs while its previous run is still going on. That run's process holds the job's lock, so the lock lasts even if the leader that started it went away. A job also never runs twice for the same minute.
- **Timeout.** A run that outlives its `timeout` is stopped with its whole process group: first `SIGTERM`, then `SIGKILL` after 10 seconds.
- **Log.** Each line of its output goes to the app's log, prefixed with `[schedule]` and the job's id, as do its start and its end with the exit code and how long it took.
- **Alert.** A run that exits with something other than 0, or is stopped, is reported with [`report_degraded`](/framework/audit-and-reports#reporting-a-degraded-service). When the product has an observability feature that alerts on `degraded`, that report becomes an alert.

A missed minute is not made up later. If the app was down at 04:30, the 04:30 run does not happen. After a pause of up to ten minutes, the leader starts what came due in the meantime, each job once.

### A job that cannot be used

The app checks every job once the features' commands are known. A job whose command the feature does not contribute, or a product entry it cannot read, is logged as an error and left out. The app still starts. Run `product:validate` before you release to catch these.

---

## Seeing the jobs

[`schedule:list`](/cli/schedule/list) shows every job with its next run and its last outcome, and which process leads:

```
  Scheduler on
  times on Europe/Madrid
  store redis, leader web-1:41 seen 12 s ago
  notes.purge    0 5 * * 0       next 2026-11-29 05:00  ok 2026-11-22 05:00, 4 s  (declared 30 4 * * *)
                 splent feature:notes purge --older-than 90
  notes.digest   off (the product's [tool.splent.schedule])
```

In production, run it in the product's web container. `schedule:list --check` exits with 1 when something needs attention, so a monitor can call it.

---

## Reference

| Name | Where | Meaning |
|------|-------|---------|
| `[tool.splent.schedule]` | Feature `pyproject.toml` | The jobs it declares |
| `[tool.splent.schedule]` | Product `pyproject.toml` | What the product decides about them, by id |
| `SPLENT_SCHEDULER` | Environment | `on` or `off`. Unset: on in production only |
| `SCHEDULE_TIMEZONE` | Config | The time zone of the cron expressions. Unset: the site's `TIMEZONE` |
| `SCHEDULE_REDIS_URL` | Config | The Redis of the locks, before the other Redis settings |
| `SCHEDULE_DIR` | Config | The folder of the file locks, when there is no Redis |
| `SPLENT_SCHEDULED_JOB` | Environment of a run | The id of the job the process runs |

The code is `splent_framework.schedule`: `cron.py` (the expressions), `clock.py` (the time zone and daylight saving), `jobs.py` (the declarations and the product's decisions), `store.py` (the locks and the last outcomes) and `runner.py` (a run, and the leader's loop). The factory's schedule step is `managers/schedule_manager.py`.

---

## See also

- [Background tasks](/framework/tasks), for work a request starts and does not wait for.
- [`schedule:list`](/cli/schedule/list) and [`schedule:run`](/cli/schedule/run).
- [Application initialization](/framework/application-initialization#the-startup-steps), where the schedule step sits.
