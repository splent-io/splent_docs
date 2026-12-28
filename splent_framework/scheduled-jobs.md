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

A scheduled job is one of a feature's [commands](/foundations/feature-anatomy/key-files#commandspy) and a cron expression. The product's own app runs it, so you set up nothing on the host.

## Declaring a job

In the feature's `pyproject.toml`:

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

A job's name uses lowercase letters, digits and dashes. Its id is `<feature>.<job>`, here `notes.purge` and `notes.digest`.

[`feature:contract`](/cli/feature/contract) and [`feature:release`](/cli/feature/release) refuse a job whose command the feature does not have, or whose cron cannot be read.

```
Error: [tool.splent.schedule] declares jobs that cannot run:
  splent_feature_notes: job 'purge' runs 'vacuum', which is not one of the feature's commands (digest, purge).
```

### Cron expressions

The fields are minute, hour, day of month, month and day of week.

| Expression | Runs |
|------------|------|
| `*/15 * * * *` | Every quarter of an hour |
| `30 4 * * *` | Every day at 04:30 |
| `0 8 * * mon-fri` | Weekdays at 08:00 |
| `50 3 * * 0` | Sundays at 03:50 |

- A field is `*`, a number, a range `a-b`, a step `*/n` or `a-b/n`, or a list of those separated by commas.
- Months and days of the week also take their English three-letter names. Day of week `0` and `7` are both Sunday.
- When both day fields are restricted, a day that matches either runs, as in cron.
- `@hourly`, `@daily`, `@weekly`, `@monthly` and `@yearly` are accepted too.

### On which clock

Jobs follow the site's [`TIMEZONE`](/framework/configuration#environment-variables). To use another clock, set `SCHEDULE_TIMEZONE`, an IANA name such as `Europe/Madrid` or `UTC`, in the product.

```toml
[tool.splent.config]
SCHEDULE_TIMEZONE = "America/New_York"
```

A name the system does not know is an error in [`product:validate`](/cli/product/validate#phase-6-parameters). At start it is logged, and the jobs run on UTC.

When daylight saving changes the clock:

| The clock | A job at a fixed time, such as `30 2 * * *` | A job with `*` in its minute or hour, such as `30 * * * *` |
|-----------|---------------------------------------------|------------------------------------------------------------|
| Jumps forward over 02:30 | Runs at the first minute after the jump | Has no run in the skipped hour |
| Shows 02:30 twice | Runs the first time only | Runs both times |

---

## Changing a job in your product

In the product's `pyproject.toml`, by the job's id:

```toml
[tool.splent.schedule]
"notes.purge" = "0 5 * * 0"                          # another time
"notes.digest" = "off"                               # never
"backup.daily" = { cron = "0 2 * * *", timeout = 7200 }
```

A string is `off` or a new cron expression. A table may set `cron`, `timeout` or both.

Run [`product:validate`](/cli/product/validate) before you release. It reports an id no feature declares, a cron that cannot be read, and every job that cannot run. The app starts anyway, logs the error and leaves that job out.

---

## When the scheduler runs

`SPLENT_SCHEDULER` in the environment decides.

| Value | Effect |
|-------|--------|
| Not set | On in the production profile, off in development and in the tests |
| `on` | On, in any profile |
| `off` | Off, in any profile |

To try it in development, set `SPLENT_SCHEDULER=on` in the product's `docker/.env`. To run one job now, use [`schedule:run`](/cli/schedule/run).

---

## How it runs

The scheduler lives in the web server's processes and starts with the first request, the container's healthcheck included. One process leads and starts the jobs that are due.

```
  web container
  ├── server process 1   leads: starts the jobs that are due
  ├── server process 2   waits, and asks again every 30 seconds
  └── server process 3   waits
```

If the leader goes away, another process takes over within 90 seconds.

| The product | Leaders |
|-------------|---------|
| Has a Redis | One for all its containers |
| Has none, or it does not answer | One per container, with locks in files |

The Redis is the first one set of `SCHEDULE_REDIS_URL`, `TASKS_REDIS_URL`, `REDIS_TASKS_URL`, `REDIS_URL` and `REDIS_CACHE_URL`. The files go in the container's temporary directory, or in `SCHEDULE_DIR`.

### One run of a job

A run is `splent feature:<name> <command>`, in a process of its own, as the user and with the environment of the app.

- **No overlap.** A job never starts while its previous run is still going on, nor twice for the same minute.
- **Timeout.** A run that outlives its `timeout` is stopped with its whole process group, first with `SIGTERM` and 10 seconds later with `SIGKILL`.
- **Log.** Its output, its start and its end go to the app's log, prefixed with `[schedule]` and the job's id.
- **Alert.** A run that is stopped, or exits with something other than 0, is reported with [`report_degraded`](/framework/audit-and-reports#reporting-a-degraded-service).

{: .warning }
> A missed run is not made up later. If the app was down at 04:30, the 04:30 run does not happen. Only after a pause of up to ten minutes does the leader start what came due meanwhile, each job once.

---

## Seeing the jobs

[`schedule:list`](/cli/schedule/list) shows every job with its next run and its last outcome, and which process leads. In production, run it in the web container.

```
  Scheduler on
  times on Europe/Madrid
  store redis, leader web-1:41 seen 12 s ago
  notes.purge    0 5 * * 0       next 2026-11-29 05:00  ok 2026-11-22 05:00, 4 s  (declared 30 4 * * *)
                 splent feature:notes purge --older-than 90
  notes.digest   off (the product's [tool.splent.schedule])
```

`schedule:list --check` exits with 1 when something needs attention, so a monitor can call it.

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

[`product:build`](/cli/product/build) copies the jobs into `splent.contracts.json`, where a built image reads them.

For work a request starts and does not wait for, use [background tasks](/framework/tasks).
