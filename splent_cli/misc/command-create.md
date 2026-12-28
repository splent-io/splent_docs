---
layout: default
title: command:create
parent: Utilities
grand_parent: SPLENT CLI
permalink: /cli/misc/command-create
nav_order: 3
---

# command:create
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`command:create` writes the skeleton of a new CLI command in `splent_cli/src/splent_cli/commands/`, with its Click decorator and the `cli_command` export.

```bash
splent command:create db:dump-all
```

```
Does this command require access to the Flask app context? [y/N]: n
✅ Command 'db:dump-all' created at: /workspace/splent_cli/src/splent_cli/commands/db_dump_all.py
```

Answer `y` when the command needs the active product's app. The skeleton is then decorated with `@requires_app` and imports `current_app`.

---

## Naming the command

The name is lowercased and has at most one `:`. Each side starts with a letter and uses only letters, digits, `_` and `-`. The file and the function replace `:` and `-` with `_`, so `db:dump-all` becomes `db_dump_all.py`.

Python keywords and the names `click`, `current_app` and `requires_app` are refused.

---

## Errors

| Error | When |
|-------|------|
| `Error: Invalid command name '<name>'. ...` | The name breaks the rules above. It fails before the question |
| `Error: The command '<name>' already exists as file <file>.` | The file exists. Nothing is written |
