---
layout: default
title: Background tasks
parent: SPLENT Framework
permalink: /framework/tasks
nav_order: 13
---

# Background tasks
{: .no_toc }

Work that should not hold a request, such as sending a mail, converting an uploaded file or building a report, runs as a task. A feature marks a function with `@task` and enqueues it with the ids it needs. Where it runs, in the caller, in a thread of the web process or in a worker container, is the deployment's choice, `TASKS_MODE`, and the code that enqueues does not change with it.
{: .fs-4 .fw-300 }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## A task

```python
from splent_framework.tasks import enqueue, get_run, task


@task(timeout=60, retries=2)
def build_report(report_id):
    ...


run = enqueue(build_report, {"report_id": report.id}, key=report.id)
get_run(run.id).status   # waiting, queued, running, succeeded, failed, timed_out, dropped
```

The function stays a plain function, which a command or a seeder that needs the work done before it exits calls directly. It must be at the top level of its module, since a worker finds it by its dotted path, `splent_io.splent_feature_reports.tasks.build_report`, which is all a queued job carries. A nested function or a method is refused when it is decorated.

| `@task` argument | Default | Means |
|------------------|---------|-------|
| `timeout` | `TASKS_DEFAULT_TIMEOUT` (180) | Seconds one attempt may take |
| `retries` | `0` | Attempts after the first one fails, at most 10 |
| `backoff` | `10` | Seconds before the first retry, doubled for each one after, never more than an hour |

Write a task so that running it twice does no harm. A retry or a second enqueue runs it again, so it takes ids, reads what it needs and writes its result whole. Its arguments must be JSON values in every mode, so a test in `sync` mode fails on what a queue would refuse.

A feature that sends mail through an outbox can send it this way, one attempt per call, with the retries and waits of the outbox.

```python
@task(timeout=ATTEMPT_TIMEOUT, retries=outbox.MAX_ATTEMPTS - 1, backoff=outbox.BACKOFF)
def deliver(mail_id):
    if outbox.attempt(int(mail_id)) == outbox.RETRY:
        raise MailNotSentYet(f"mail {mail_id} is tried again later")
```

## Enqueueing

`enqueue(target, kwargs, *, key=None, after_commit=None, timeout=None, app=None)` returns the run, a `TaskRun`.

| Argument | Means |
|----------|-------|
| `target` | The function marked with `@task`, or its dotted name. A dotted name nobody registered is imported, and a plain function found that way runs with the defaults |
| `kwargs` | The arguments, JSON values |
| `key` | Merges this run into a run of the same task with the same key that has not started yet, which is returned instead. Two uploads of the same file in a row compute its formats once |
| `after_commit` | `None` waits for the commit only after a write that is not committed yet. `True` waits for a commit in any open transaction, `False` never waits |
| `timeout` | Replaces the task's for this run |

### After the commit

Most tasks follow a write. Started before the commit, a task reads a database that does not have the row yet, and if the request then fails it works on something that was never saved. So a task enqueued while the framework's database session has written something it has not committed waits for the commit, as `waiting`, and is `dropped` if the transaction is rolled back instead. A task enqueued inside a savepoint goes with that savepoint: rolled back, it drops the task, and released, it leaves the task to the transaction around it. A task enqueued with nothing pending starts at once.

A run that waited for the commit cannot undo it when it cannot be queued (Redis is down in `rq` mode). It is logged and recorded as `failed`. One that starts at once raises instead, so the caller knows the work was not queued.

### Runs

`get_run(run_id)` answers a run as it stands now, or `None` once it is forgotten.

| Field | Means |
|-------|-------|
| `status` | `waiting` for the commit, `queued` (also between two attempts), `running`, `succeeded`, `failed`, `timed_out` or `dropped` |
| `attempts`, `max_attempts` | The attempts made, and the most it gets |
| `enqueued_at`, `started_at`, `finished_at` | In UTC |
| `error` | The last error's type and message. The traceback goes to the log |
| `overdue` | Whether the last attempt took, or is taking, longer than its timeout |
| `progress_done`, `progress_total`, `progress_note`, `progress` | How far the task says it is, see [Reporting progress](#reporting-progress) |

Every run gets an app context of its own, so a database session of its own. In the `sync` and `thread` modes the runs live in the process, the last 500 of them. In `rq` mode the job in Redis is the record, and lives for `TASKS_RUN_TTL` seconds after it ends.

`wait(timeout=None)` blocks until the tasks this process started are over, in `thread` mode, for a test or a command. It answers `False` when the timeout passed first. `sync` mode has nothing to wait for, and `rq` mode does not wait for a worker.

---

## Reporting progress

```python
from splent_framework.tasks import report_progress, task


@task(timeout=600)
def import_files(batch_id):
    files = batch_files(batch_id)
    for done, file in enumerate(files, start=1):
        ingest(file)
        report_progress(done, len(files), file.name)
```

A long task can say how far it is. `report_progress(done, total=None, note=None)` stores it on the run, and whoever follows the run reads it from `get_run`.

```python
run = get_run(run_id)
run.progress          # 0.75, or None until the task names a total
run.progress_done     # 3
run.progress_total    # 4
run.progress_note     # "notes_2026.csv"
```

`progress` is the share done, from 0 to 1. `run.as_dict()` includes it, ready for a page that asks every few seconds.

Outside a task `report_progress` does nothing, so the same function runs unchanged in a request or a command. A note longer than 200 characters is cut.

In `rq` mode the progress reaches the job in Redis at most twice a second, so a task may report after every file. The last report always arrives.

### Showing progress from a command

```python
import click

from splent_framework.tasks.runs import reporting


def show(done, total, note):
    click.echo(f"{done}/{total or '?'} {note or ''}")


with reporting(show, every=1):
    import_files(batch_id)
```

When you call the task's function yourself, `reporting(reporter, every=0.0)` sends each `report_progress` inside the block to your own function, at most once every `every` seconds, and always the last one.

---

## Where it runs
{: #settings }

| `TASKS_MODE` | Runs the task | Use it for |
|--------------|---------------|------------|
| `sync` | In the caller, before `enqueue` returns, retries included and without waiting between them | The tests. An empty mode is `sync` under the testing configuration |
| `thread` | In a pool of `TASKS_THREAD_WORKERS` threads of the web process. The default | Development, and a product without a worker |
| `rq` | In an RQ queue on Redis, drained by [a worker](#the-worker) in a container of its own | Production, and any product whose tasks read untrusted input |

`thread` mode is bounded, but what waits for a thread waits in memory and is lost when the process stops. A thread cannot be stopped at its timeout: a run that takes longer is marked `overdue` and logged while it runs, at its timeout and again every minute or timeout, whichever is longer, with how many runs are waiting. A task that hangs keeps its thread, and the runs behind it wait, until the process stops. Only an RQ worker ends an attempt at its timeout, and it survives a restart of the web.

The mode is read once, when the app is built, at [step 19](/framework/application-initialization#background-tasks) of the factory. A mode that is not one of the three, an `rq` mode without `rq` installed, or one without a Redis stops the app at start instead of at the first upload. In `rq` mode `/readyz` depends on that Redis too, as the `tasks` check.

| Setting | Default | Means |
|---------|---------|-------|
| `TASKS_MODE` | `thread` (`sync` under testing) | `sync`, `thread` or `rq` |
| `TASKS_THREAD_WORKERS` | `2` | Tasks that run at once in `thread` mode |
| `TASKS_DEFAULT_TIMEOUT` | `180` | Seconds an attempt may take when its task names none |
| `TASKS_REDIS_URL` | `REDIS_TASKS_URL`, then `REDIS_URL` | The Redis of the `rq` queue. Empty takes the tasks database the feature that runs Redis sets apart, so the queue is not flushed with a cache or lost with the sessions |
| `TASKS_QUEUE` | the product's name | The queue's name, so two products on one Redis keep their work apart |
| `TASKS_RUN_TTL` | `86400` | Seconds Redis keeps the record of an ended run |

They are class attributes of the framework's `Config`, which a product's `config.py` may set. Whether a worker container exists is the deployment's to say, so a variable of the same name wins over the product's value.

## The worker

`rq` mode needs `splent_framework[rq]` in the product's image, and a container that runs the worker.

```bash
python -m splent_framework.tasks.worker           # drain the queue
python -m splent_framework.tasks.worker --burst   # stop when the queue is empty
python -m splent_framework.tasks.worker --check   # exit 0 while the worker here beats
```

The worker builds the product's app once, from `create_app` of the package `SPLENT_APP` names, in the profile `SPLENT_ENV` names, with every feature loaded. Then it runs RQ's worker with its scheduler, which moves a retry back to the queue when its wait is over. RQ forks a process for each job: the job inherits the app, opens database connections of its own, and is killed when it outlives its timeout.

`--check` is for the container's healthcheck, which runs it every few seconds, so it builds no app and opens no connection. At each heartbeat the worker writes when the next one is due to `TASKS_WORKER_HEARTBEAT_FILE` (`splent-tasks-worker.heartbeat` in the temporary directory by default), and the check exits 0 while that moment has not passed, the same answer RQ gives, since it forgets a worker whose heartbeat is late. The worker removes the file when it stops.

---

## Testing

The testing configuration runs every task in the caller, so a test that enqueues sees the task's effect when `enqueue` returns, and a task that needs the commit runs at the test's commit. A test that wants `thread` mode sets `TASKS_MODE` before it builds the app and calls `wait()` before it looks.

## See also

- [Application initialization](/framework/application-initialization#background-tasks), the step that checks the mode.
- [Health probes](/framework/application-initialization#health-probes), where `rq` mode adds its `tasks` check.
- [Configuration](/framework/configuration#environment-variables), every variable the framework reads.
