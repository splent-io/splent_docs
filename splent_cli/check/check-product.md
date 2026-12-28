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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`check:product` checks how the features of your selected product fit together: static links, environment variables, feature links, configuration keys that collide, and blueprints. It only reads, so it is safe in CI.

```bash
splent check:product
```

```
  check:product · my_first_app

  Static links

  All static links in the product templates resolve.

  Env Vars

  Variable                        Feature(s)                 Source          Status
  ------------------------------  -------------------------  --------------  ----------
  MAIL_DEFAULT_SENDER             mailer, mailcatcher        docker/.env     ✔
  MAIL_HOST                       mailer                     inject_config   ✔
  REDIS_URL                       cache, sessions_in_cache   docker/.env     ✔

  Symlinks

  Feature                    Status
  -------------------------  ----------
  notes@v1.5.3               ✔
  mailer                     ✔

  Config Overwrites

  Key                        Set by                     Overwritten by
  -------------------------  -------------------------  -------------------------
  MAIL_HOST                  mailer                     mailcatcher
  MAIL_PORT                  mailer                     mailcatcher

  Blueprints

  Blueprint             Feature
  --------------------  -------------------------
  mailer                mailer
  notes                 notes

  4 passed, 2 warnings
```

A failure exits 1. [`splent doctor`](/cli/doctor) runs it too.

---

## Reference

It needs a selected product (`SPLENT_APP`), and checks the features of the current `SPLENT_ENV`, `features_dev` when it is unset.

| Section | What it shows | Counts as |
|---------|---------------|-----------|
| Static links | Template links to a file `static/` lacks | Warning each |
| Env Vars | Each variable the contracts require, and where it is set, `docker/.env` or `inject_config` | Failure each missing one |
| Config Keys | The `app.config` keys in the contracts' `requires.config_keys`, as `✔ set` or `· the feature's default` | Nothing |
| Symlinks | Each link in `<product>/features/`, as `✔`, `✖ broken` or `not linked` | Failure each broken one |
| Config Overwrites | Each key one feature set and another overwrote | Warning each |
| Blueprints | The blueprints the app registered, and their features | Nothing |

- A feature `pyproject.toml` that cannot be parsed is a failure. The other features are still checked.
- Without `docker/.env` it warns and does not check the env vars.
- When the app cannot be built, the last two sections warn `Could not boot app` and are skipped.
- [`product:resolve`](/cli/product/resolve) links a feature that is `not linked`.

---

## Fixing a missing env var

A variable that reads `✖ missing` must be set in `docker/.env`, or put in `app.config` by a feature's `inject_config`. This merges the features' variables into `docker/.env`.

```bash
splent product:env --merge --dev
```

[`feature:inject-config`](/cli/feature/inject-config) writes a `config.py` with `inject_config(app)` from the `os.getenv()` calls in a feature's source.

---

## Fixing a broken static link
{: #static-links }

It searches the templates in `src/<product>/templates/` (`.html`, `.j2`, `.jinja`, `.jinja2`) for `url_for('static', filename='...')` with a file missing from `src/<product>/static/`, and prints the fix.

{% raw %}
```
  Static links

  ⚠  templates/400.html line 10 links static/img/icons/icon-250x250.png, which does not exist.
     Replace that line with <link rel="icon" type="image/svg+xml" href="{{ url_for('static', filename='favicon.svg') }}">
```
{% endraw %}

For an icon it proposes the first of `favicon.svg`, `favicon.ico`, `favicon-32.png` and `favicon.png` in `static/`. For any other link, add the file or point at one that exists.

A name built while the template renders (`'img/' ~ name`) is not checked, and neither are the features' templates.

---

## Refreshing stale contracts
{: #stale-contracts }

It lists each editable feature whose `.py` or `.html` files are newer than its `pyproject.toml`. It never rewrites a contract itself.

```
  ⚠ 1 feature(s) with potentially stale contracts:
    - splent_feature_notes
    Run: splent feature:contract <feature> --write
```
