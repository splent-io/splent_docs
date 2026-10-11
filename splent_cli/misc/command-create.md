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

Creates the skeleton of a new CLI command, with the Click decorators and the `cli_command` export, in `splent_cli/src/splent_cli/commands/`. Use it as the starting point for a command you add to `splent_cli`.

---

## Example

```
splent command:create my_command
splent command:create db:dump-all
```

It asks one question.

```
Does this command require access to the Flask app context? [y/N]:
```

Answer `y` and the skeleton is decorated with `@requires_app` and imports `current_app`, so the CLI builds the active product's app before running it.

---

## Naming

The name is lowercased and made of segments separated by `:`. Each segment starts with a letter and uses only letters, digits, `_` and `-`. The Click command keeps the name as given. The file and the function replace `:` and `-` with `_`, so `db:dump-all` becomes `db_dump_all.py`.

Python keywords and the names `click`, `current_app` and `requires_app`, which the generated module uses, are refused.

## Special cases

- **An invalid name** fails before the prompt.
  ```
  Error: Invalid command name '<name>'. Use lowercase letters, digits, '_' and '-', starting with a letter, with ':' between segments (for example db:dump-all). Python keywords and the names click, current_app and requires_app are not allowed.
  ```
- **The file exists.** It fails with `Error: The command '<name>' already exists as file <file>.` and writes nothing.
