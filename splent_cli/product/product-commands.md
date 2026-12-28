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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:commands` lists the CLI commands your product's features contribute, and your product's own. It needs a selected product (`SPLENT_APP`) whose app boots.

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

In `Flags`, `*` marks a required option.

---

## Adding a command to a feature

Give the feature a `commands.py` with a `cli_commands` list.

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

cli_commands = [purge_drafts]
```

The CLI exposes it under `feature:<name>`, in every product that declares the feature.

```bash
splent feature:notes purge-drafts --older-than 30
```

Record it in the feature's contract with [`feature:contract --write`](/cli/feature/contract).

---

## Adding a command to the product
{: #how-a-product-contributes-commands }

Do the same in `<product>/src/<product>/commands.py`. The name takes no prefix and no colon. Use hyphens.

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

It runs as `product:<name>`, in your product's app context, and `splent --help` lists it under `Product Commands`.

```bash
splent product:reprice --dry-run
```

{: .warning }
> A built-in command always wins, so a product command named `test` cannot be reached. `product:commands` warns with `⚠ my_shop has a command product:test, which is the CLI's own and wins: rename it to reach it.`

---

## Where they run

- When a feature needs a package only the product's image has, the command runs in the product's web container.
- While the product is deployed, these commands run against the **production app and database**. That is how you create the first account there. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).
- When the product's `commands.py` fails to import, its commands are missing and `product:commands` says why, as in `⚠ my_shop's own commands are not available: my_shop.commands: No module named '...'`.
