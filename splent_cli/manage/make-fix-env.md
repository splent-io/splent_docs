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

Repair everything repairable in `.env`, then validate.

---

## Usage

```
make fix-env
```

## What it does

A one-shot convenience that runs these targets, in order.

1. [`fix-workdir`](/cli/manage/fix-workdir). Repair the host path / `WORKING_DIR`.
2. [`fix-app`](/cli/manage/fix-app). Clear a dangling product.
3. [`env-check`](/cli/manage/env-check). Re-validate and report.

If anything **unrepairable** remains (a duplicate or malformed key, which can't
be auto-fixed because there is no safe way to pick the intended value), the final
check fails with a non-zero exit code and tells you what to edit by hand. The
exception is a duplicated `SPLENT_HOST_PROJECT_DIR` or `WORKING_DIR`, which
`fix-workdir` collapses into one line because it knows the right value.

If the workspace `.env` exists but you cannot read and write it, the command
changes nothing and exits 1 with
`Cannot read and write <path>, so it was left untouched.` and the hint
`Make it a regular file you own (for example: chmod 600 <path>), then re-run.`
The file is rewritten through a temp file next to it, keeping its mode (the mode of the target file when `.env` is a symlink).
Indented and `export`-prefixed definitions are matched and rewritten too.
A value with spaces or characters special to the shell (for example a
workspace under `my projects`) is written single-quoted, which docker compose,
python-dotenv and bash all read literally.

## When to use

When you just want to "make the `.env` right" without thinking about which
specific fixer to run.

## Example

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

## Related

- [`make env-check`](/cli/manage/env-check). Validate only.
- [`make env-prepare`](/cli/manage/env-prepare). Repair only (no final check).
