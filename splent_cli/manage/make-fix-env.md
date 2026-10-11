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

Repairs everything repairable in `.env`, then validates it. Run it when you want the `.env` right without choosing which fixer to run.

---

## Example

```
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

---

## What it does

1. [`fix-workdir`](/cli/manage/fix-workdir) repairs the host path and `WORKING_DIR`.
2. [`fix-app`](/cli/manage/fix-app) clears a dangling product.
3. [`env-check`](/cli/manage/env-check) validates and reports.

See [how the repairs write `.env`](/cli/manage#how-the-repairs-write-env).

## Special cases

- **A duplicate or malformed key.** It cannot be fixed safely, so the final check fails with a non-zero exit code and says what to edit by hand. A duplicated `SPLENT_HOST_PROJECT_DIR` or `WORKING_DIR` is the exception, since `fix-workdir` knows the right value and collapses it into one line.

## See also

- [`make env-prepare`](/cli/manage/env-prepare) repairs without the final check.
