---
layout: default
title: feature:extract
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/extract
nav_order: 13
---

# feature:extract
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:extract` moves code of the selected product into a new feature, so other products can use it.

```bash
splent feature:extract splent-io/splent_feature_stories \
  stories.py templates/stories static/js/stories.js
```

```
   stories.py → stories.py
   templates/stories/list.html → templates/stories/list.html
   static/js/stories.js → assets/js/stories.js
...
✅ 3 files moved to splent_feature_stories.

Left for you to change
   my_first_app/hooks.py:41 uses static/js/stories.js
```

Each path is a module, a template, a static file or a folder of them, under `src/<product>/`.

---

## What it does

1. Creates the feature at the workspace root, as a repository of its own.
2. Moves the files. Python modules keep their name, templates stay under `templates/` and static files go to `assets/`.
3. Rewrites the product's imports of the modules that moved.
4. Adds the feature to the product as an editable one.

The product works as it did, apart from what it lists under **Left for you to change**, such as the address of a static file.

The modules that move cannot import code that stays in the product. The command names each such import and changes nothing.

```
❌ These modules use code that would stay behind:
   stories.py:12 my_first_app.programme
   Add it to the command, or cut the import first.
```

---

## Finishing the feature

1. Move the calls that register the code from the product's `create_app` into the feature's `init_feature`.
2. Replace each address in the list. A static file of a feature is an [asset](/cli/feature/assets).
3. If you moved a model, write its migration with [`db:migrate`](/cli/database/migrate).
4. Move the tests of that code, and run them with [`feature:test`](/cli/feature/test).
5. Write its contract with [`feature:contract --write`](/cli/feature/contract).

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FULL_NAME` | The new feature, `<namespace>/<feature_name>` |
| `PATHS` | One or more paths under `src/<product>/` |
| `--dry-run` | Say what would move, and change nothing |
| `--no-git` | Do not make the feature a git repository |

It exits 1 when a path does not exist, belongs to the product itself (`__init__.py`, `config.py`, `errors.py`, `logging.py`) or uses code that would stay behind.
