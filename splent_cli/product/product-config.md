---
layout: default
title: product:config
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/config
nav_order: 1
---

# product:config
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:config` shows the configuration your product runs with, and where each key comes from. It needs a selected product (`SPLENT_APP`).

```bash
splent product:config
```

```
  my_first_app  [dev]  2 feature(s) injecting config

  KEY                             VALUE                                       SOURCE
  ──────────────────────────────────────────────────────────────────────────────────────────────────────────
  REDIS_URL                       'redis://splent_feature_cache:6379'         feature (splent_feature_cache)
  SESSION_PERMANENT               False                                       feature (splent_feature_sessions_in_cache)
  SESSION_TYPE                    'redis'                                     feature (splent_feature_sessions_in_cache)
  SQLALCHEMY_DATABASE_URI         'mysql+pymysql://user:****@db:3306/app_db'  framework default
  SQLALCHEMY_TRACK_MODIFICATIONS  False                                       framework default
  TIMEZONE                        'UTC'                                       framework default
  UPLOAD_FOLDER                   'uploads'                                   framework default

  Secret values are masked, use --show-secrets to reveal them.
```

| You want | Add |
|----------|-----|
| The keys one feature set | `--feature cache` |
| The keys that contain a text, whatever its case | `--key session` |
| Flask's internal keys too, such as `SESSION_COOKIE_NAME` | `--all` |
| Secrets in plain text | `--show-secrets` or `--no-mask` |

For the declared parameters alone, without building the app, use [`product:params`](/cli/product/params).

---

## Where each key comes from

| Source | The key was set by |
|--------|--------------------|
| `framework default` | The framework's `default_config.py` |
| `feature (<name>)` | The feature's `inject_config(app)` |
| `feature (<name>) default` | The default of a parameter the feature declares in [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters) |
| `product (<name>)` | Your product's `config.py` |
| `product pyproject ([tool.splent.config])` | A parameter in your product's `pyproject.toml`. The menu and CSP tables show as `[tool.splent.layout.menu]` and `[tool.splent.csp]` |
| `operator environment` | The environment, against what the product and the defaults said |
| `flask default` | Flask itself. Only with `--all` |

See [Configuration](/framework/configuration) for how the layers stack.

---

## Overwritten keys and drift

`Overwritten keys` lists the keys a feature replaced after another feature set them, or took from the environment against the product's choice. It shows the old value with its source, then the new one. A feature's default never replaces what your product's `config.py` chose.

`Drift` lists the keys where the environment overrides your product's choice, in its `config.py` or, for a `derivation` parameter, in its `[tool.splent.config]` or the feature's default. The environment's value stands.

```
  ⚠  Drift, the environment overrides what the product decided:
     NOTES_PAGE_SIZE: 50 (product pyproject ([tool.splent.config])) → 20 (operator environment)
```

Check the deployment's `.env`, or run `product:env --merge` again if the product changed since `docker/.env` was merged.

---

## Secrets
{: #secrets }

These are masked:

- A key whose name contains `SECRET`, `PASS`, `PWD`, `TOKEN`, `KEY` or `CREDENTIAL`.
- A key a feature's schema marks `type = "secret"`.
- The password inside any URI, as `****`.

A value shorter than 12 characters prints as `****`. A longer one shows at most its first and last four characters, and never more than a quarter of it.

---

## Where it runs

It builds your product's app, in development unless `SPLENT_ENV` says otherwise. It runs in the CLI's container, or in the running `<product>_web` when you name another product with `SPLENT_APP=<name> splent product:config` or a feature needs a package the CLI's image lacks.
