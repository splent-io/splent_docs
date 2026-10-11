---
layout: default
title: make cli
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/cli
nav_order: 4
---

# make cli
{: .no_toc }

Enters the running CLI container, the day-to-day shortcut once the container is built.

---

## Example

```
make cli
```

You land at the `(detached)` or `(product)` prompt, ready to run `splent …`.

---

## What it does

1. Runs the full host pre-flight against `splent_cli_container`. It checks the host, validates `.env`, and makes sure the container runs with the Docker socket mounted, starting it if it is only stopped.
2. Drops you into the container as the `splent` user, with the full shell environment (`/home/splent/.bashrc`), the right UID and GID and the Docker socket group.

## `make cli` vs `make cli-enter`

Both enter the container the same way and differ only in how much the pre-flight prints.

| Target | Pre-flight | Used by |
|--------|-----------|---------|
| `make cli` | full output | you, day to day |
| `make cli-enter` | quiet, only problems | the end of `make setup` and `setup-rebuild`, right after a full pre-flight |

## See also

- [`make setup`](/cli/manage/setup). First build, then enter
- [`make docker-up`](/cli/manage/docker-up). Start without entering
