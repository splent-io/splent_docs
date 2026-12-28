---
layout: default
title: make fix-env
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/fix-env
nav_order: 9
---

# make fix-env
{: .no_toc }

`make fix-env` repairs everything it can in `.env`, then validates it.

```bash
make fix-env
```

```
🛠️  SPLENT fix-workdir
  [✔] SPLENT_HOST_PROJECT_DIR re-pointed: /old → /home/me/splent_workspace
  [✔] WORKING_DIR already correct (/workspace)

🛠️  SPLENT fix-app
  [✔] Cleared dangling SPLENT_APP='ghost' → detached mode

🩺 SPLENT .env check  (/home/me/splent_workspace/.env)
  [✔] No duplicate variables
  ...
✅ .env looks good.
```

It runs [`fix-workdir`](/cli/manage/fix-workdir), [`fix-app`](/cli/manage/fix-app) and [`env-check`](/cli/manage/env-check), in that order. See [how the repairs write `.env`](/cli/manage#how-the-repairs-write-env).

A duplicate or malformed key is not repaired. The final check fails with exit 1 and tells you what to edit by hand. A duplicated `SPLENT_HOST_PROJECT_DIR` or `WORKING_DIR` is the exception, and becomes one line.

To repair without the final check, use [`make env-prepare`](/cli/manage/env-prepare).
