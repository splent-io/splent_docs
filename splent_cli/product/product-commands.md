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

Lists the CLI commands the active product's features contribute. It boots the app and reads `app.extensions["splent_feature_commands"]`, which the framework fills while it loads the features.

---

## Example

```bash
splent product:commands
```

```
  Feature Commands

  Feature  Command               Flags            Description
  -------  --------------------  ---------------  ------------------------------
  mail     feature:mail config                     Show current SMTP configuration...
           feature:mail test     --to EMAIL *      Send a test email to verify SMTP...

  2 command(s) from 1 feature(s).
```

`Feature` is the short name, without `splent_feature_`. `Flags` lists each option with its value type, and `*` marks a required one.

---

## How a feature contributes commands

A feature defines `commands.py` with a `cli_commands` list.

```python
# splent_feature_mail/commands.py
import click
from flask import current_app

@click.command("test")
@click.option("--to", required=True, metavar="EMAIL", help="Recipient address.")
def mail_test(to):
    """Send a test email to verify SMTP configuration."""
    svc = current_app.extensions["splent_mail_service"]
    svc.send_email(subject="Test", recipients=[to], body="Test email.")
    click.secho(f"  Sent to {to}.", fg="green")

@click.command("config")
def mail_config():
    """Show current SMTP configuration."""
    ...

cli_commands = [mail_test, mail_config]
```

The framework finds `commands.py` when it loads the feature, and the CLI exposes the commands under `feature:<name>`. [`feature:contract --write`](/cli/feature/contract) records them in the contract.

```bash
splent feature:mail test --to user@example.com
splent feature:mail config
```

## Special cases

- **A feature the product does not declare** contributes no commands. Only the features the product loads do.
- **While the product is deployed**, feature commands run against the production app and database (see [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed)). That is how `splent feature:auth create-user admin@example.com --role admin` creates the first user of a production database. It asks for the password twice without echo, or reads `AUTH_NEW_USER_PASSWORD`, and refuses an email that already has an account. `splent feature:auth list-users`, `set-password` and `set-role` manage the accounts.

## Requirements

- A selected product (`SPLENT_APP`) whose app boots.
