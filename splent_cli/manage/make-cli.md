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

## Introduction

`make cli` enters the running CLI container. It is your day-to-day shortcut once the container is built.

```bash
make cli
```

```
🩺 SPLENT CLI pre-flight
  ...
  [✔] Container 'splent_cli_container' is running
  [✔] Docker socket mounted inside the container

✅ Pre-flight passed.

🧠 Entering SPLENT CLI...
(detached) /workspace$
```

You land at the `(detached)` or `(product)` prompt, ready to run `splent` commands.

---

## What it runs

1. The full host pre-flight, plus the container. A stopped container is started. A missing one fails with `Build and start it with: make setup`. A container bound to another workspace warns and names `make docker-up`.
2. A shell in the container as the `splent` user, with its `.bashrc`, your UID and GID and the Docker socket's group.

---

## `make cli` vs `make cli-enter`

Both enter the container the same way. They differ only in how much the pre-flight prints.

| Target | Pre-flight | Used by |
|--------|-----------|---------|
| `make cli` | Full output | You, day to day |
| `make cli-enter` | Quiet, only problems | The end of `make setup` and `make setup-rebuild`, right after a full pre-flight |

---

## See also

- [`make setup`](/cli/manage/setup) builds the container, then enters it.
- [`make docker-up`](/cli/manage/docker-up) starts it without entering.
