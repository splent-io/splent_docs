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

Display the current `.env` variables and check which ones are loaded in the shell session.

---

## Usage

```
splent env:show
```

---

## Description

Reads every `KEY=value` line of the workspace `.env` and, for each one,
asks a `bash` subprocess for the variable's live value, then says whether
it is loaded and whether it matches the file. Sensitive values (names
containing `TOKEN`, `SECRET`, `PASSWORD` or `KEY`) are masked, keeping the
first six and last four characters, or fully when short.

The two warnings mean different things. `loaded but differs` is a value the
shell exported before `.env` changed; the CLI keeps using the shell value,
because `.env` never overrides a variable the shell already holds, so run
`source .env` (the tip the command prints) or open a new shell. `not loaded`
is a variable the shell never exported; the CLI still reads it from `.env`
on every run, so nothing is wrong unless a script of your own needs it
exported. Inside the CLI container the shell exports `.env` once, when you
enter it. See [Reloading after an edit](/cli/tokens-setup#reloading-after-an-edit).

### Example output

```
📄 Reading variables from /workspace/.env

✅ SPLENT_APP = sample_splent_app
✅ GITHUB_USER = splent-dev
✅ SPLENT_FORGE_TOKEN = 3f9a2c...0b1c
🟡 SPLENT_ENV loaded but differs
   shell: prod
   .env : dev
⚠️  TWINE_PASSWORD not loaded
   .env: pypi-A...AbTA

💡 Tip: reload environment variables with:
   source .env
```
