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

Create a new CLI command skeleton.

---

## Usage

```
splent command:create <name>
```

### Examples

```
splent command:create my_command
splent command:create db:dump-all
```

---

## Description

Generates a new command file with the standard SPLENT CLI boilerplate (Click decorators, `cli_command` export). The file is created in the `commands/` directory of the CLI package (`splent_cli/src/splent_cli/commands/` in the workspace).

The name is lowercased and must be made of segments separated by `:`, each starting with a letter and using only letters, digits, `_` and `-` (for example `db:dump-all`). Python keywords and the names `click`, `current_app` and `requires_app` (which the generated module already uses) are refused. The Click command keeps the lowercased name, `:` and `-` included. The file and function use it with `:` and `-` replaced by `_` (`db:dump-all` becomes `db_dump_all.py`).

An invalid name fails before the prompt.

```
Error: Invalid command name '<name>'. Use lowercase letters, digits, '_' and '-', starting with a letter, with ':' between segments (for example db:dump-all). Python keywords and the names click, current_app and requires_app are not allowed.
```

If the file already exists, the command fails with `Error: The command '<name>' already exists as file <file>.` and writes nothing.

It asks one question.

```
Does this command require access to the Flask app context? [y/N]:
```

Answer `y` and the skeleton is decorated with `@requires_app` and imports `current_app`, so the CLI builds the active product's app before running it.

Use this as a starting point when adding new commands to `splent_cli`.
