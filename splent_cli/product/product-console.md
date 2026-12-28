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

`product:console` opens a Python shell inside your product's application context, with the database and every model imported. It needs a selected product (`SPLENT_APP`) and a reachable database.

```
$ splent product:console

🐍 SPLENT console · my_first_app
   app, db loaded.
   Models:   Note, User, UserProfile
   Services: (none)

>>> User.query.count()
42

>>> Note.query.filter_by(user_id=1).all()
[<Note 1>, <Note 2>]

>>> db.session.execute(db.text("SELECT COUNT(*) FROM user")).scalar()
42
```

| Name | What it is |
|------|------------|
| `app` | The Flask application, with its context pushed |
| `db` | The SQLAlchemy instance (`splent_framework.db.db`) |
| Model classes | Every `db.Model` subclass, such as `User` or `Note` |
| Services | Every service in `app.extensions['splent_services']`, by class name |

It uses IPython when it is installed.

It builds your product's app, in development unless `SPLENT_ENV` says otherwise. It runs in the CLI's container, or in the running `<product>_web` when you name another product with `SPLENT_APP=<name> splent product:console` or a feature needs a package the CLI's image lacks.

---

## See also

- [`db:console`](/cli/database/console) opens a MariaDB shell for raw SQL.
- [`product:shell`](/cli/product/shell) opens a shell in the container.
