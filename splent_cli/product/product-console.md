---
layout: default
title: product:console
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/console
nav_order: 6
---

# product:console
{: .no_toc }

Opens a Python shell inside the Flask application context, with the database and every feature model already imported. Use it to inspect or query data without writing imports. It uses IPython when it is installed.

---

## Example

```
$ splent product:console

🐍 SPLENT console — my_first_app
   app, db loaded.
   Models:   Note, User, UserProfile
   Services: (none)

>>> User.query.count()
42

>>> Note.query.filter_by(user_id=1).all()
[<Note 1>, <Note 2>]

>>> db.session.execute(db.text("SELECT COUNT(*) FROM user")).scalar()
42

>>> app.config['SQLALCHEMY_DATABASE_URI']
'mysql+pymysql://...'
```

## In the namespace

| Name | What it is |
|------|------------|
| `app` | The Flask application, with its context pushed |
| `db` | The SQLAlchemy instance (`splent_framework.db.db`) |
| Model classes | Every `db.Model` subclass, such as `User` or `Note` |
| Services | Every service in `app.extensions['splent_services']`, by class name |

## Requirements

- A selected product (`SPLENT_APP`) and a reachable database.

The command builds the product's app, in development unless `SPLENT_ENV` says otherwise. It runs in the product's web container, `<product>_web`, when that container is up and the product is another one than the selection (`SPLENT_APP=<name> splent product:console`), or when the features need a package the CLI's image lacks; otherwise it runs in the CLI's container. Up to CLI 1.44 it always built the app in the CLI's container, and failed on the first package only the product's image installs.

## See also

- [`db:console`](/cli/database/console) opens a MariaDB shell for raw SQL.
- [`product:shell`](/cli/product/shell) opens a shell in the container.
- [`product:config`](/cli/product/config) shows the resolved configuration.
