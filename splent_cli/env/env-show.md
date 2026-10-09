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

Reads the workspace `.env` the way the CLI loads it (`export` prefixes,
single and double quotes) and compares each variable with what your shell
exported when the command started, before the CLI read any `.env` file.
Nothing is run in a shell. A line whose name is not a valid variable name is
skipped with `Skipping 'NAME', not a valid variable name.`

Sensitive values (names containing `SECRET`, `PASS`, `PWD`, `TOKEN`, `KEY`
or `CREDENTIAL`) are masked. A value shorter than 12 characters prints as
`****`. A longer one keeps at most its first and last four characters, never
more than a quarter of it, with `****` in between. The password inside a URI
(`scheme://user:password@host`) is replaced with `****`.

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
