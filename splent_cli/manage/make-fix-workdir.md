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

`make fix-workdir` repairs the workspace paths in `.env`. Run it after you move, rename or clone the workspace again. Otherwise product containers mount the wrong host folder, and the pre-flight or [`make env-check`](/cli/manage/env-check) warns about it.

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

When both values are already right, it changes nothing. See [how the repairs write `.env`](/cli/manage#how-the-repairs-write-env). [`make env-prepare`](/cli/manage/env-prepare) runs this as its first step.
