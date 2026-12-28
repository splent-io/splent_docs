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

`make cli` enters the CLI container.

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

Before entering it runs the host [pre-flight](/cli/manage/preflight) and checks the container.

| Container | Result |
|-----------|--------|
| Stopped | It is started |
| Missing | Fails with `Build and start it with: make setup` |
| Bound to another workspace | Warns and names [`make docker-up`](/cli/manage/docker-up) |

The shell runs as the `splent` user, with your UID and GID and the Docker socket's group.

---

## `make cli` vs `make cli-enter`

`make cli-enter` does the same with a quiet pre-flight that prints only problems. [`make setup`](/cli/manage/setup) and `make setup-rebuild` end with it.
