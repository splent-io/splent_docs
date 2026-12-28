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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`clear:uploads` empties `PROTECTED_UPLOADS_DIR`, where the active product's app keeps the files it serves behind an access check. The directory itself stays, and the public files under `static/` are not touched.

```bash
splent clear:uploads
```

```
Delete every file in /workspace/my_product/src/instance/protected_uploads? What the features stored there, and the app serves from it, cannot be recovered. [y/N]: y
The contents of the uploads directory /workspace/my_product/src/instance/protected_uploads have been successfully cleared.
```

{: .warning }
> The files cannot be recovered. [`db:reset`](/cli/database/reset) and [`product:clean`](/cli/product/clean) run this command too.

---

## Options

It needs an active product (`SPLENT_APP`).

| Option | Description |
|--------|-------------|
| `--dev` | The development environment, `<product>_web`. The default, unless `SPLENT_ENV=prod` |
| `--prod` | The production environment, `<product>_web_deploy` |
| `-y`, `--yes` | Do not ask for confirmation |

To empty the production uploads from a script, run `splent clear:uploads --prod --yes`.

---

## Where it runs
{: #where-it-runs }

`PROTECTED_UPLOADS_DIR` is a path inside the product's web container. In production it is a volume only that container mounts.

| The product's web container | What happens |
|-----------------------------|--------------|
| Running | The command runs inside it, with `--yes` passed on |
| Down, in development | It runs in the CLI container, which sees the same files. If the production container is running, it reminds you that these are the development uploads and that `--prod` empties the others |
| Down, in production | It deletes nothing, says `<product>_web_deploy is not running, and its uploads are in a volume only it mounts. Nothing was deleted from here.` and exits 0 |

---

## Which directory

The first of these that is set.

1. `PROTECTED_UPLOADS_DIR` in the app's config, when `db:reset` runs it.
2. `PROTECTED_UPLOADS_DIR` in the environment, loaded from the product's env files.
3. `protected_uploads` in the app's instance folder. In development that is `<product>/src/instance/protected_uploads`.

It refuses, and deletes nothing, when the path

- is relative, the root, a system directory such as `/etc` or `/usr`, your home, the workspace, the product or its package, or holds any of them,
- has `pyproject.toml`, `setup.py`, `.git` or `__init__.py` at its top.

Symlinks inside the directory are removed, never followed.

---

## Messages

| Output | Meaning |
|--------|---------|
| `The contents of the uploads directory <path> have been successfully cleared.` | Everything inside was deleted |
| `The uploads directory <path> does not exist.` | Nothing to do |
| `Error clearing the uploads directory <path>. Could not delete <n> entries.` | Some entries are left, one line each. Exit 1 |
| `Cannot clear the uploads directory. <reason> Nothing was deleted.` | The path is one an uploads directory cannot be. Exit 1 |
| `Cannot specify both --dev and --prod.` | Pass only one. Exit 1 |
