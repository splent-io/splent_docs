---
layout: default
title: Background tasks
parent: SPLENT Framework
permalink: /framework/tasks
nav_order: 13
---

# Background tasks
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Run work that should not hold a request, such as sending a mail or converting an upload. You mark a function with `@task` and enqueue it. The deployment chooses [where it runs](#settings).

```python
from splent_framework.tasks import enqueue, task


@task(timeout=60, retries=2)
def build_report(report_id):
    ...


run = enqueue(build_report, {"report_id": report.id})
```

## Writing a task

```python
@task(timeout=60, retries=2, backoff=10)
def build_report(report_id):
    report = Report.query.get(report_id)
    report.pdf = render_pdf(report)
    db.session.commit()
```

Put the function at the top level of its module. `@task` refuses a nested function or a method. You can still call it directly, from a command or a seeder.

Make running it twice harmless, because a retry or a second enqueue runs it again. Pass ids, read the rows inside and write the result whole.

| Argument | Default | Means |
|----------|---------|-------|
| `timeout` | `TASKS_DEFAULT_TIMEOUT` | Seconds one attempt may take |
| `retries` | `0` | Attempts after the first one fails, at most 10 |
| `backoff` | `10` | Seconds before the first retry, doubled after each one, at most an hour |

---

## Enqueueing a task

```python
run = enqueue(build_report, {"report_id": report.id}, key=report.id)
```

`enqueue(target, kwargs, *, key=None, after_commit=None, timeout=None, app=None)` returns a [`TaskRun`](#taskrun).

| Argument | Means |
|----------|-------|
| `target` | The `@task` function, or its dotted name. An unregistered dotted name is imported, and a plain function found that way runs with the defaults |
| `kwargs` | The arguments. They must be JSON values in every mode |
| `key` | Merges into a run of the same task and key that has not started, and returns that one |
| `after_commit` | `None` waits only after an uncommitted write. `True` waits in any open transaction. `False` never waits |
| `timeout` | Replaces the task's for this run |

### Waiting for the commit

```python
db.session.add(report)
db.session.flush()                                 # report.id is known
enqueue(build_report, {"report_id": report.id})   # waits for the commit
db.session.commit()                                # now it starts
```

A task enqueued after a write you have not committed is `waiting`. It starts at the commit, and is `dropped` if you roll back. Inside a savepoint it follows the savepoint. With nothing pending it starts at once.

When Redis is down, a run that starts at once raises. One that waited for the commit cannot undo it, so it is logged and recorded as `failed`.

---

## Checking a run

```python
from splent_framework.tasks import get_run

run = get_run(run_id)
run.status     # waiting, queued, running, succeeded, failed, timed_out or dropped
run.attempts   # 1
run.error      # "ValueError: no such report"
```

`get_run` returns the run as it stands now, or `None` once it is forgotten. The traceback of a failure goes to the log.

---

## Reporting progress
{: #reporting-progress }

```python
from splent_framework.tasks import report_progress, task


@task(timeout=600)
def import_files(batch_id):
    files = batch_files(batch_id)
    for done, file in enumerate(files, start=1):
        ingest(file)
        report_progress(done, len(files), file.name)
```

`report_progress(done, total=None, note=None)` stores how far the task is on its run. Outside a task it does nothing. A note longer than 200 characters is cut.

```python
run = get_run(run_id)
run.progress          # 0.75, or None until the task names a total
run.progress_note     # "notes_2026.csv"
```

`run.as_dict()` includes it, ready for a page that asks every few seconds. In `rq` mode the progress reaches Redis at most twice a second, so a task may report after every file.

### Showing progress in a command

```python
import click

from splent_framework.tasks.runs import reporting


def show(done, total, note):
    click.echo(f"{done}/{total or '?'} {note or ''}")


with reporting(show, every=1):
    import_files(batch_id)
```

When you call the task yourself, `reporting(reporter, every=0.0)` sends each report inside the block to your function, at most once every `every` seconds, and always the last one.

---

## Choosing where tasks run
{: #settings }

```bash
TASKS_MODE=rq
```

| `TASKS_MODE` | The task runs | Use it for |
|--------------|---------------|------------|
| `sync` | In the caller, before `enqueue` returns, retries included | Tests. The testing configuration uses it |
| `thread` | In a pool of threads of the web process. The default | Development, or a product without a worker |
| `rq` | In an RQ queue on Redis, drained by a [worker](#running-a-worker) | Production, and any task that reads untrusted input |

{: .warning }
> In `thread` mode, waiting work lives in memory and is lost when the process stops. A thread cannot be stopped at its timeout either, so a hung task keeps its thread. The run is marked `overdue` and logged. Only an RQ worker stops an attempt at its timeout.

The app reads the mode once, when it starts. An unknown mode, or `rq` without the `rq` package or without a Redis, stops the app. In `rq` mode the [readiness probe](/framework/application-initialization#health-probes) checks that Redis too, as `tasks`.

| Setting | Default | Means |
|---------|---------|-------|
| `TASKS_MODE` | `thread`, `sync` in testing | `sync`, `thread` or `rq` |
| `TASKS_THREAD_WORKERS` | `2` | Tasks that run at once in `thread` mode |
| `TASKS_DEFAULT_TIMEOUT` | `180` | Seconds an attempt may take when its task names none |
| `TASKS_REDIS_URL` | `REDIS_TASKS_URL`, then `REDIS_URL` | The Redis of the queue. Keep it apart from a cache, which may be flushed |
| `TASKS_QUEUE` | The product's name | The queue, so two products can share a Redis |
| `TASKS_RUN_TTL` | `86400` | Seconds Redis keeps an ended run |

Set them in your product's `config.py`. A variable of the same name in the `.env` wins.

---

## Running a worker

```bash
python -m splent_framework.tasks.worker           # drain the queue
python -m splent_framework.tasks.worker --burst   # stop when the queue is empty
python -m splent_framework.tasks.worker --check   # exit 0 while the worker beats
```

`rq` mode needs `splent_framework[rq]` in the product's image and a container that runs the worker. It builds the app of the product `SPLENT_APP` names, with every feature. Each job runs in a process of its own and is killed when it outlives its timeout.

Use `--check` as the container's healthcheck. It reads a heartbeat file the worker writes, `TASKS_WORKER_HEARTBEAT_FILE`, by default `splent-tasks-worker.heartbeat` in the temporary directory.

---

## Testing tasks

The testing configuration runs every task in the caller, so a test sees the effect when `enqueue` returns. A task that waits for the commit runs at the test's commit.

To test `thread` mode, build an app whose config sets `TASKS_MODE`, and call `wait(timeout=None)` before you check. It blocks until the tasks this process started are over, and returns `False` when the timeout passed first.

---

## Reference

### `TaskRun`
{: #taskrun }

| Field | Means |
|-------|-------|
| `status` | `waiting`, `queued` (also between attempts), `running`, `succeeded`, `failed`, `timed_out` or `dropped` |
| `attempts`, `max_attempts` | The attempts made, and the most it gets |
| `enqueued_at`, `started_at`, `finished_at` | In UTC |
| `error` | The last error's type and message |
| `overdue` | The last attempt took, or is taking, longer than its timeout |
| `progress_done`, `progress_total`, `progress_note`, `progress` | What the task reported. `progress` goes from 0 to 1 |

In `sync` and `thread` mode the process keeps the last 500 runs. In `rq` mode the run is kept in Redis for `TASKS_RUN_TTL` seconds after it ends.
