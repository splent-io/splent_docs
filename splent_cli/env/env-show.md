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
