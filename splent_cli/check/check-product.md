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

Checks how the active product's features fit together, its static links, environment variables, feature links, configuration overwrites and blueprints. It only reads, so it is safe in CI and under [`doctor`](/cli/doctor).

---

## Example

```
splent check:product
```

```
  check:product — my_first_app

  Static links

  All static links in the product templates resolve.

  Env Vars

  Variable                        Feature(s)                 Source          Status
  ------------------------------  -------------------------  --------------  ----------
  FOLLOWERS_DIGEST_HOUR           followers                  inject_config   ✔
  FOLLOWERS_MAX_PER_DAY           followers                  inject_config   ✔
  MAIL_DEFAULT_SENDER             mailer, mailcatcher        docker/.env     ✔
  MAIL_PASSWORD                   mailer                     inject_config   ✔
  MAIL_PORT                       mailer                     inject_config   ✔
  MAIL_HOST                       mailer                     inject_config   ✔
  REDIS_URL                       cache, sessions_in_cache   docker/.env     ✔

  Symlinks

  Feature                    Status
  -------------------------  ----------
  dashboard                  ✔
  notes@v1.5.3               ✔
  mailer                     ✔
  ...

  Config Overwrites

  Key                        Set by                     Overwritten by
  -------------------------  -------------------------  -------------------------
  MAIL_PORT                  mailer                     mailcatcher
  MAIL_HOST                  mailer                     mailcatcher
  MAIL_USE_TLS               mailer                     mailcatcher

  Blueprints

  Blueprint             Feature
  --------------------  -------------------------
  dashboard_bp          dashboard
  notes_bp              notes
  mailer_bp             mailer
  ...

  5 passed, 3 warnings
```

---

## What it checks

| Check | What it does |
|-------|--------------|
| Static links | Warns about every product template link to a file of `static/` that does not exist. See [below](#static-links) |
| Env vars | Every variable a feature contract declares is set in `docker/.env` or injected by a feature's `inject_config`. A variable a refinement feature overwrites (a mail catcher over a mailer's SMTP settings) counts as set |
| Symlinks | Every link in `<product>/features/` resolves |
| Config overwrites | Which feature's config key another feature overwrites, such as a mail catcher over a mailer's `MAIL_HOST` |
| Blueprints | The feature blueprints registered in the Flask app |

A feature `pyproject.toml` that cannot be parsed counts as a failure, reported as `✖  <path> is not valid TOML: <error>` (or `could not be read: <error>`), and the other features are still checked.

| Env var source | Meaning |
|----------------|---------|
| `docker/.env` | Set in the product's `docker/.env` |
| `inject_config` | Injected into `app.config` by a feature's `config.py` at runtime |
| `—` | Found nowhere, status `✖ missing` |

Features that need the same variable share one row.

| Symlink status | Meaning |
|----------------|---------|
| `✔` | The link resolves |
| `✖ broken` | The link's target is gone. A failure |
| `— not linked` | Declared but not linked yet. `splent product:resolve` links it |

### A missing env var

1. Add it to `docker/.env` with `splent product:env --merge --dev`, or
2. give the feature a `config.py` with `inject_config(app)`. `splent feature:inject-config <feature>` writes one from the `os.getenv()` calls in its source.

---

## Static links

It searches the product's own templates (`src/<product>/templates/`, any `.html`, `.j2`, `.jinja` or `.jinja2` file) for `url_for('static', filename='...')` with a literal file name, and looks each name up in `src/<product>/static/`. A missing file is a warning, with the template, the line and the fix.

{% raw %}
```
  Static links

  ⚠  templates/400.html line 10 links static/img/icons/icon-250x250.png, which does not exist.
     Replace that line with <link rel="icon" type="image/svg+xml" href="{{ url_for('static', filename='favicon.svg') }}">
```
{% endraw %}

For an icon link (`rel="icon"` or `rel="shortcut icon"`) the fix points at the first of `favicon.svg`, `favicon.ico`, `favicon-32.png` and `favicon.png` found in `static/`. Any other link gets `Add the file under src/<product>/static or point the link at a file that exists there.`

A name built while the template renders (`'img/' ~ name`) is not checked, and neither are a feature's templates, which link their own blueprint's assets. This check runs first, so a product with no features gets it too.

## Stale contracts

Before it reads the contracts, it lists every editable feature whose source files are newer than its `pyproject.toml`, with the fix. It never prompts and never rewrites a contract. Pinned features are served from their snapshot and are not checked.

```
  ⚠ 1 feature(s) with potentially stale contracts:
    - splent_feature_notes
    Run: splent feature:contract <feature> --write
```

---

## Requirements

- A selected product (`SPLENT_APP`). It checks the features of the current `SPLENT_ENV`, those of `features_dev` when it is unset.

## See also

- [`feature:inject-config`](/cli/feature/inject-config). Writes `config.py` from the env vars in the source
- [`check:features`](/cli/check/features). Feature-level health
- [`product:env`](/cli/product/env). Merges the environment files
