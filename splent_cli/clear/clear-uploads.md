---
layout: default
title: clear:uploads
parent: Clear
grand_parent: SPLENT CLI
permalink: /cli/clear/uploads
nav_order: 4
---

# clear:uploads
{: .no_toc }

Empties the directory where the active product's app keeps the files it serves behind an access check, `PROTECTED_UPLOADS_DIR`. That is where the hub's files live: hubfile and dataset write under it, and media keeps its restricted files there. The directory itself stays, and the public files under `static/` are not touched. [`db:reset`](/cli/database/reset) and [`product:clean`](/cli/product/clean) run it too.

---

## Usage

```
splent clear:uploads
```

It names the directory and asks first, since nothing it deletes can be recovered.

```
Delete every file in /workspace/uvlhub_splent/src/instance/protected_uploads? The datasets and documents the app serves from it cannot be recovered. [y/N]:
```

```
splent clear:uploads --yes          # do not ask
splent clear:uploads --prod --yes   # the uploads of the production deployment
```

| Option | Description |
|--------|-------------|
| `--dev` | The development environment, `<product>_web`. The default, unless `SPLENT_ENV=prod`. |
| `--prod` | The production environment, `<product>_web_deploy`. |
| `-y`, `--yes` | Do not ask for confirmation. |

| Output | Meaning |
|--------|---------|
| `The contents of the uploads directory <path> have been successfully cleared.` | Everything inside was deleted |
| `The uploads directory <path> does not exist.` | Nothing to do |
| `Error clearing the uploads directory <path>. Could not delete <n> entries.` | Some entries are left, one line each. Exit 1 |
| `Cannot clear the uploads directory. <reason> Nothing was deleted.` | The directory is not one an uploads directory can be (see below). Exit 1 |

---

## Which directory

The command resolves the directory as the framework's `protected_uploads_dir()` does.

1. `PROTECTED_UPLOADS_DIR` in the app's config, when the caller has the app (`db:reset` does).
2. `PROTECTED_UPLOADS_DIR` in the environment, which every command loads from the product's env files.
3. The app's instance folder, `instance/protected_uploads`: `<product>/src/instance/protected_uploads` for a product that runs from its source tree, as in development.

Before deleting anything it refuses a path that is relative, the root, a system directory (`/etc`, `/usr`, `/var` and the rest), the home directory, the workspace, the product, its package or a directory that holds any of them, and a directory with `pyproject.toml`, `setup.py`, `.git` or `__init__.py` at its top, which holds code and not uploads.

## Where it runs

`PROTECTED_UPLOADS_DIR` is a path inside the product's web container, and in production a named volume only that container mounts. Emptying the same path from the CLI container would empty a directory the app never reads and say it worked. So, from the CLI container:

| The product's web container | The command |
|-----------------------------|-------------|
| Running | Runs again inside it, `<product>_web` in development and `<product>_web_deploy` with `--prod` or `SPLENT_ENV=prod`. `--yes` is passed on, the environment flag is not, since the container's CLI may be older and not know it |
| Down, in development | Runs in the CLI container, which sees the same files. When the production container is running beside it, it says `These are the development uploads. <product>_web_deploy is running: 'splent clear:uploads --prod' empties its own.` |
| Down, in production | Deletes nothing and says `<product>_web_deploy is not running, and its uploads are in a volume only it mounts. Nothing was deleted from here.` Exit 0. `product:clean --prod` gets here after `down -v`, which already took the volume |

---

## Special cases

- **`--dev` and `--prod` together.** Refused with `Cannot specify both --dev and --prod.`
- **Symlinks inside the directory** are removed, never followed.
- **A CLI before 1.37.0** emptied `src/<product>/static/uploads`, where no hub file lives, so `db:reset` dropped the rows of every dataset and left their files behind.

## Requirements

- An active product (`SPLENT_APP`).

## See also

- [`db:reset`](/cli/database/reset) empties the uploads after dropping the tables.
- [`product:clean`](/cli/product/clean) runs it with `--yes`, after asking once for everything.
- [Fixtures](/foundations/feature-testing/fixtures#test_app-session-scope) on the store a test app keeps its files in, never the product's.
