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
```

---

## Description

Generates a new command file with the standard SPLENT CLI boilerplate (Click decorators, `cli_command` export). The file is created in the `commands/` directory of the CLI package (`splent_cli/src/splent_cli/commands/` in the workspace), named after the lowercased command with `:` replaced by `_` (`my:command` becomes `my_command.py`). If that file already exists, the command prints `❌ The command '<name>' already exists as file <file>.` and writes nothing.

It asks one question.

```
Does this command require access to the Flask app context? [y/N]:
```

Answer `y` and the skeleton is decorated with `@requires_app` and imports `current_app`, so the CLI builds the active product's app before running it.

Use this as a starting point when adding new commands to `splent_cli`.
