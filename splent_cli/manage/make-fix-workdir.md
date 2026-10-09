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

Repair the workspace paths in `.env` when they are wrong or stale.

---

## Usage

```
make fix-workdir
```

## What it does

- Creates `../.env` from the template first if it doesn't exist yet.
- Sets **`SPLENT_HOST_PROJECT_DIR`** to the real absolute path of the workspace
  (or `/workspace` when running inside Vagrant, auto-detected via `.vagrant/`).
- Ensures **`WORKING_DIR=/workspace`**.

It is **idempotent**. If both values are already correct it reports so and
changes nothing. If either key is defined more than once, the duplicates are
collapsed into a single line.

If the workspace `.env` exists but you cannot read and write it, the command
changes nothing and exits 1 with
`Cannot read and write <path>, so it was left untouched.` and the hint
`Make it a regular file you own (for example: chmod 600 <path>), then re-run.`
The file is rewritten through a temp file next to it, keeping its mode (the mode of the target file when `.env` is a symlink).
Indented and `export`-prefixed definitions are matched and rewritten too.
A value with spaces or characters special to the shell (for example a
workspace under `my projects`) is written single-quoted, which docker compose,
python-dotenv and bash all read literally.

## Why it matters

`SPLENT_HOST_PROJECT_DIR` is the host path that product containers bind-mount
through the shared Docker socket. If you **move or rename the workspace folder**,
the value in `.env` becomes stale and product containers would mount the wrong
(or a non-existent) directory. The pre-flight warns about this with the following message.

```
[⚠] SPLENT_HOST_PROJECT_DIR is stale (breaks product bind-mounts)
```

`make fix-workdir` is the one-command repair.

## Example

```
🛠️  SPLENT fix-workdir

  [✔] SPLENT_HOST_PROJECT_DIR re-pointed: /old/path → /home/me/splent_workspace
  [✔] WORKING_DIR already correct (/workspace)
```

## When to use

- After moving, renaming, or re-cloning the workspace.
- Whenever `make env-check` or the pre-flight flags a stale host path.

## Related

- [`make env-check`](/cli/manage/env-check). Detects the problem.
- [`make env-prepare`](/cli/manage/env-prepare). Runs this as its first step.
