---
layout: default
title: check:product
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/product
nav_order: 9
---

# check:product
{: .no_toc }

Validate the active product's feature integration (static links, environment variables, symlinks, configuration, and blueprint registration).
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent check:product
```

---

## What it checks

| Check | Description |
|-------|-------------|
| **Static links** | Warns about every product template that links a file of the product's `static/` folder that does not exist. See [Static links](#static-links). |
| **Env vars** | Validates that every env var declared in feature contracts is available, either in `docker/.env` or injected at runtime by a feature's `inject_config`. Variables satisfied by refinement features (e.g. mailhog overriding mail's SMTP vars) are not flagged. |
| **Symlinks** | Verifies that all feature symlinks in `{product}/features/` resolve to valid targets. |
| **Config overwrites** | Shows when a feature's config key is overwritten by another feature (e.g. mailhog overriding mail's `MAIL_HOST`). |
| **Blueprints** | Lists all feature blueprints registered in the Flask app. |

A feature `pyproject.toml` that cannot be parsed is reported as `✖  <path> is not valid TOML: <error>` (or `could not be read: <error>`) and counted as a failure. The other features are still checked.

---

## Static links

The product's own templates (`src/<product>/templates/`, any `.html`, `.j2`, `.jinja` or `.jinja2` file) are searched for `url_for('static', filename='...')` with a literal file name, and each name is looked up in `src/<product>/static/`. A link to a file that is not there is a warning, not a failure, with the template, the line and what to do.

{% raw %}
```
  Static links

  ⚠  templates/400.html line 10 links static/img/icons/icon-250x250.png, which does not exist.
     Replace that line with <link rel="icon" type="image/svg+xml" href="{{ url_for('static', filename='favicon.svg') }}">
```
{% endraw %}

When the broken line is an icon link (`rel="icon"` or `rel="shortcut icon"`), the replacement points at the icon the product has, the first of `favicon.svg`, `favicon.ico`, `favicon-32.png` and `favicon.png` found in `static/`. Any other broken link gets `Add the file under src/<product>/static or point the link at a file that exists there.` The error pages of products created before CLI 1.28.0 link `img/icons/icon-250x250.png`, which the scaffold never shipped, so this is where they show up.

A file name built while the template renders (`'img/' ~ name`) cannot be checked without rendering, so it is left alone. A feature's templates are not checked either, since they link their own blueprint's assets and ship with the feature. The check runs first, before the features are read, so a product with no features declared gets it too.

---

## Stale contracts

Before reading feature contracts, `check:product` lists every editable feature whose source files are newer than its `pyproject.toml`, then prints the line `Run: splent feature:contract <feature> --write`. It is a read only check. It never prompts and never rewrites a contract, so it is safe in CI and under [`doctor`](/cli/doctor). Pinned features (`name@version`) are not checked, because they are served from their snapshot.

```
  ⚠ 1 feature(s) with potentially stale contracts:
    - splent_feature_notes
    Run: splent feature:contract <feature> --write
```

---

## Example output

```
  check:product — my_first_app

  Static links

  All static links in the product templates resolve.

  Env Vars

  Variable                        Feature(s)                 Source          Status
  ------------------------------  -------------------------  --------------  ----------
  CONFIRM_EMAIL_SALT              confirmemail               inject_config   ✔
  CONFIRM_EMAIL_TOKEN_MAX_AGE     confirmemail               inject_config   ✔
  MAIL_DEFAULT_SENDER             mail, mailhog              docker/.env     ✔
  MAIL_PASSWORD                   mail                       inject_config   ✔
  MAIL_PORT                       mail                       inject_config   ✔
  MAIL_HOST                       mail                       inject_config   ✔
  REDIS_URL                       redis, session_redis       docker/.env     ✔

  Symlinks

  Feature                    Status
  -------------------------  ----------
  admin                      ✔
  auth@v1.5.3                ✔
  mail                       ✔
  ...

  Config Overwrites

  Key                        Set by                     Overwritten by
  -------------------------  -------------------------  -------------------------
  MAIL_PORT                  mail                       mailhog
  MAIL_HOST                  mail                       mailhog
  MAIL_USE_TLS               mail                       mailhog

  Blueprints

  Blueprint             Feature
  --------------------  -------------------------
  admin_bp              admin
  auth_bp               auth
  mail_bp               mail
  ...

  5 passed, 3 warnings
```

### Env var sources

| Source | Meaning |
|--------|---------|
| `docker/.env` | Variable is set in the product's `docker/.env` file. |
| `inject_config` | Variable is injected into `app.config` by a feature's `config.py` at runtime. |
| `—` | Variable is not found anywhere (status `✖ missing`). Action required. |

When multiple features require the same variable (e.g. `REDIS_URL` used by both `redis` and `session_redis`), they are grouped into a single row.

Variables overwritten by refinement features (visible in the Config Overwrites table) are considered satisfied and not flagged as missing.

### Symlink statuses

| Status | Meaning |
|--------|---------|
| `✔` | The link under `{product}/features/` resolves. |
| `✖ broken` | The link exists but its target is gone. Counted as a failure. |
| `— not linked` | The feature is declared but has no link yet. `splent product:resolve` creates it. |

---

## Missing env vars

If a variable is missing, you have two options.

1. **Add it to `docker/.env`** via `splent product:env --merge --dev`
2. **Add a `config.py`** to the feature with `inject_config(app)`. Use `splent feature:inject-config <feature>` to auto-generate it from `os.getenv()` calls in the source code.

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.
- The features checked are those of the current `SPLENT_ENV`. When `SPLENT_ENV` is unset, the features of `features_dev` are included (unset means dev).

## See also

- [`feature:inject-config`](/cli/feature/inject-config). Generate `config.py` from env vars in source code
- [`feature:status`](/cli/feature/status). Verify manifest state
- [`check:features`](/cli/check/features). Check feature-level health
- [`product:env`](/cli/product/env). Merge environment files
