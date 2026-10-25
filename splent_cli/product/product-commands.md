---
layout: default
title: product:commands
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/commands
nav_order: 15
---

# product:commands
{: .no_toc }

Lists the CLI commands the active product's features contribute, and the product's own. It boots the app and reads `app.extensions["splent_feature_commands"]`, which the framework fills while it loads the features, then the product's `commands` module (see [below](#how-a-product-contributes-commands)).

---

## Example

```bash
splent product:commands
```

```
  Feature Commands

  Feature  Command                     Flags                Description
  -------  --------------------------  -------------------  ------------------------------
  notes    feature:notes export-notes  --format FORMAT      Print every note of the acti...
           feature:notes purge-drafts  --older-than DAYS *  Delete the drafts older than...

  2 command(s) from 1 feature(s).

  Product Commands

  Product   Command            Flags              Description
  --------  -----------------  -----------------  ------------------------------
  my_shop   product:reprice    --dry-run          Recompute every price from...

  1 command(s) of my_shop's own.
```

`Feature` is the short name, without `splent_feature_`. `Flags` lists each option with its value type, and `*` marks a required one.

---

## How a feature contributes commands

A feature defines `commands.py` with a `cli_commands` list.

```python
# splent_feature_notes/commands.py
import click
from splent_framework.services.service_locator import service_proxy

@click.command("purge-drafts")
@click.option("--older-than", required=True, type=int, metavar="DAYS", help="Age in days.")
def purge_drafts(older_than):
    """Delete the drafts older than a number of days."""
    count = service_proxy("NotesService").purge_drafts(days=older_than)
    click.secho(f"  Deleted {count} draft(s).", fg="green")

@click.command("export-notes")
@click.option("--format", default="jsonl", metavar="FORMAT", help="jsonl or csv.")
def export_notes(format):
    """Print every note of the active product."""
    ...

cli_commands = [export_notes, purge_drafts]
```

The framework finds `commands.py` when it loads the feature, and the CLI exposes the commands under `feature:<name>`. [`feature:contract --write`](/cli/feature/contract) records them in the contract.

```bash
splent feature:notes purge-drafts --older-than 30
splent feature:notes export-notes --format csv
```

## How a product contributes commands
{: #how-a-product-contributes-commands }

A product declares its own commands as a feature does: a `commands.py` in its package, `<product>/src/<product>/commands.py`, with a `cli_commands` list. Name them without a prefix. The CLI runs each one as `product:<name>`, in the product's app context, as a feature's.

```python
# my_shop/src/my_shop/commands.py
import click


@click.command("reprice")
@click.option("--dry-run", is_flag=True, help="Say what would change.")
def reprice(dry_run):
    """Recompute every price from the catalogue."""
    ...


cli_commands = [reprice]
```

```bash
splent product:reprice --dry-run
```

- **Built-ins win.** A product command named like one of the CLI's (`test` would be `product:test`) cannot be reached. `product:commands` says `⚠ my_shop has a command product:test, which is the CLI's own and wins: rename it to reach it.`, so a CLI release that adds a built-in never takes a product's command away unnoticed. A feature's `feature:<name>` works the other way round, because the CLI does not get to reserve a feature's name.
- **When they are found.** Once the product's app is built, like a feature's commands. Asking for a built-in `product:*` command never imports the product's `commands.py`.
- **From the CLI container.** Where the app does not build (a feature needs a package only the product's image has), a `product:<name>` the CLI cannot see runs in the product's web container, as `feature:<name>` does.
- **A module that fails to import.** Its commands are missing, built-ins work, and `product:commands` says why: `⚠ my_shop's own commands are not available: my_shop.commands: No module named '...'`.
- **`splent --help`** lists them under `Product Commands`.

## Special cases

- **A feature the product does not declare** contributes no commands. Only the features the product loads do.
- **While the product is deployed**, feature commands run against the production app and database (see [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed)). That is how a feature's command that creates the first account, or exports what the product holds, works on a production database.

## Requirements

- A selected product (`SPLENT_APP`) whose app boots.
