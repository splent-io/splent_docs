---
layout: default
title: env:show
parent: Environment
grand_parent: SPLENT CLI
permalink: /cli/env/show
nav_order: 2
---

# env:show
{: .no_toc }

## Introduction

`env:show` shows each variable of the workspace `.env` next to what your shell exported. Use it to see why the CLI reads a value other than the file's. For a grouped overview, use [`env:list`](/cli/env/list).

```bash
splent env:show
```

```
📄 Reading variables from /workspace/.env

✅ SPLENT_APP = sample_splent_app
✅ SPLENT_FORGE_USER = splent-dev
✅ SPLENT_FORGE_TOKEN = 3f9a****0b1c
🟡 SPLENT_ENV loaded but differs
   shell: prod
   .env : dev
⚠️  TWINE_PASSWORD not loaded
   .env: pypi****AbTA

💡 Tip: reload environment variables with:
   source .env
```

---

## Reading the result

| Line | Meaning | What to do |
|------|---------|------------|
| `loaded but differs` | The shell exported the value before `.env` changed. The CLI keeps the shell's value, since `.env` never overrides a variable the shell holds | Run `source .env` or open a new shell |
| `not loaded` | The shell never exported it. The CLI still reads it from `.env` on every run | Nothing, unless a script of yours needs it exported |

Inside the CLI container the shell exports `.env` once, when you enter it. See [Reloading after an edit](/cli/tokens-setup#reloading-after-an-edit).

---

## Reference

It reads `.env` the way the CLI loads it, with `export` prefixes and single or double quotes, and compares each variable with what the shell exported when the command started. Nothing runs in a shell. A name that is not a valid variable name is skipped with `Skipping 'NAME', not a valid variable name.`

Sensitive values are masked as in [`env:list`](/cli/env/list#what-it-shows). Without a `.env` it exits 1.
