---
layout: default
title: make fix-workdir
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/fix-workdir
nav_order: 7
---

# make fix-workdir
{: .no_toc }

Repairs the workspace paths in `.env`. Product containers bind-mount the host folder named by `SPLENT_HOST_PROJECT_DIR`, so after you move, rename or re-clone the workspace that value is stale and they mount the wrong directory. The pre-flight and [`make env-check`](/cli/manage/env-check) warn about it.

```
[⚠] SPLENT_HOST_PROJECT_DIR is stale (breaks product bind-mounts)
```

---

## Example

```
make fix-workdir
```

```
🛠️  SPLENT fix-workdir

  [✔] SPLENT_HOST_PROJECT_DIR re-pointed: /old/path → /home/me/splent_workspace
  [✔] WORKING_DIR already correct (/workspace)
```

---

## What it does

1. Creates `../.env` from the template when it does not exist.
2. Sets `SPLENT_HOST_PROJECT_DIR` to the real absolute path of the workspace, or to `/workspace` inside Vagrant (detected through `.vagrant/`).
3. Sets `WORKING_DIR=/workspace`.
4. Collapses either key into one line when it is defined more than once.

When both values are already right it says so and changes nothing. See [how the repairs write `.env`](/cli/manage#how-the-repairs-write-env).

## See also

- [`make env-prepare`](/cli/manage/env-prepare) runs this as its first step.
