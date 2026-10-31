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

## Introduction

`make fix-workdir` repairs the workspace paths in `.env`. Product containers bind-mount the host folder that `SPLENT_HOST_PROJECT_DIR` names, so after you move, rename or clone the workspace again they mount the wrong directory. Run it when the pre-flight or [`make env-check`](/cli/manage/env-check) warns about it.

```
[⚠] SPLENT_HOST_PROJECT_DIR is stale (breaks product bind-mounts)
```

```bash
make fix-workdir
```

```
🛠️  SPLENT fix-workdir

  [✔] SPLENT_HOST_PROJECT_DIR re-pointed: /old/path → /home/me/splent_workspace
  [✔] WORKING_DIR already correct (/workspace)
```

---

## What it changes

1. Creates `../.env` from the template when it does not exist.
2. Sets `SPLENT_HOST_PROJECT_DIR` to the real absolute path of the workspace. Inside Vagrant, detected through `.vagrant/`, it sets `/workspace`.
3. Sets `WORKING_DIR=/workspace`.
4. Collapses either key into one line when it is defined more than once.

When both values are already right, it says so and changes nothing. See [how the repairs write `.env`](/cli/manage#how-the-repairs-write-env).

---

## See also

- [`make env-prepare`](/cli/manage/env-prepare) runs this as its first step.
