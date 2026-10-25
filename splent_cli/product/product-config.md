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

Shows the final configuration of the active product and where each key comes from, the product, a feature, the environment or a default. It also warns when a feature replaces a value another feature set, and when the environment overrides what the product chose.

---

## Example

```bash
splent product:config
```

```
  my_first_app  [dev]  2 feature(s) injecting config

  KEY                             VALUE                                       SOURCE
  ──────────────────────────────────────────────────────────────────────────────────────────────────────────
  REDIS_URL                       'redis://splent_feature_redis:6379'         feature (splent_feature_redis)
  SESSION_PERMANENT               False                                       feature (splent_feature_session_redis)
  SESSION_TYPE                    'redis'                                     feature (splent_feature_session_redis)
  SQLALCHEMY_DATABASE_URI         'mysql+pymysql://user:****@db:3306/app_db'  framework default
  SQLALCHEMY_TRACK_MODIFICATIONS  False                                       framework default
  TIMEZONE                        'Europe/Madrid'                             framework default
  UPLOAD_FOLDER                   'uploads'                                   framework default

  Secret values are masked, use --show-secrets to reveal them.
```

```bash
splent product:config --feature redis
splent product:config --key session
```

## Options

| Option | Description |
|--------|-------------|
| `--all` | Include Flask's internal defaults, such as `SECRET_KEY` (masked) and `SESSION_COOKIE_NAME`. |
| `--feature NAME` | Only the keys this feature injects. |
| `--key TEXT` | Only the keys that contain `TEXT`, ignoring case. |
| `--show-secrets` | Print secrets in plain text. `--no-mask` is the same flag. |

---

## Where each key comes from

The framework traces every key as it builds the configuration, in `app.extensions['splent_config_trace']`. See [Configuration](/framework/configuration).

| Source | Keys |
|--------|------|
| `product (<name>)` | Set by the classes of `<product>/config.py` themselves |
| `framework default` | Inherited from the framework's `default_config.py`, every key when the product has no `config.py` |
| `feature (<name>)` | New or changed by the feature's `inject_config(app)`, compared before and after the call |
| `feature (<name>) default` | A parameter the feature declares in [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters), at its default |
| `product pyproject ([tool.splent.config])` | A parameter the product decides in its pyproject |
| `operator environment` | A value the environment decided, against the product and the defaults |
| `flask default` | In `app.config` but in no trace. Flask's internal keys only show with `--all` |

### Overwritten keys

When a feature replaces a key another feature set, or brings the environment's value for a key the product chose, the `Overwritten keys` section shows the old value with the layer that set it, then the new one. The old layer is printed as the trace recorded it, so a feature shows by its import name, such as `splent_io.splent_feature_redis`. A feature's default never replaces what the product's `config.py` chose: the framework puts the product's value back, and the key keeps the product as its source (see [Configuration hierarchy](/framework/configuration#configuration-hierarchy)).

### Drift

A key whose value the environment decided against what the product chose, in its `config.py` or, for a `derivation` parameter, in its `[tool.splent.config]` or the feature's default, is listed under `Drift`, with the value it overrode and where that came from. The value stands. It usually means the deployment's `.env` forces something, or a `docker/.env` that `product:env --merge` has not rebuilt since the product changed its mind.

```
  ⚠  Drift, the environment overrides what the product decided:
     CAPTCHA_PROTECTED_FORMS: ['signup'] (product pyproject ([tool.splent.config])) → ['contact'] (operator environment)
```

### Secrets

Keys whose name contains `SECRET`, `PASS`, `PWD`, `TOKEN`, `KEY` or `CREDENTIAL` are masked, and so is a key a feature's `[tool.splent.config_schema]` marks `type = "secret"`, whatever it is called, in the table and in the overwritten keys. A value shorter than 12 characters prints as `****`, a longer one keeps at most its first and last four characters around `****`. The password of any URI becomes `****`, as in `'mysql+pymysql://innosoft:****@db:3306/innosoft_db'`.

## Requirements

- A selected product (`SPLENT_APP`).

The command builds the product's app, in development unless `SPLENT_ENV` says otherwise. It runs in the product's web container, `<product>_web`, when that container is up and the product is another one than the selection (`SPLENT_APP=<name> splent product:config`), or when the features need a package the CLI's image lacks; otherwise it runs in the CLI's container. Up to CLI 1.44 it always built the app in the CLI's container, and failed on the first package only the product's image installs.

## See also

- [`product:routes`](/cli/product/routes) lists the routes by feature.
- [`product:validate`](/cli/product/validate) validates the product against its UVL model.
