---
layout: default
title: product:params
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/params
nav_order: 6
---

# product:params
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:params` shows every parameter your product's features declare in [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters), the value it resolves to and the layer that decides it. It works with the product stopped. It needs a selected product (`SPLENT_APP`).

```bash
splent product:params
```

```
  my_product  [dev]  42 parameter(s) of 7 feature(s)
  environment: docker/.env

  KEY                                VALUE                                       LAYER        BIND
  ──────────────────────────────────────────────────────────────────────────────────────────────────────
  shop
    SHOP_SELLS                       ["items"]                                   product      derivation
  notes
    NOTES_PAGE_SIZE                  20                                          default      derivation
    NOTES_PUBLIC_INDEX               false                                       product      runtime
    NOTES_MAX_ATTACHMENT_SIZE        20M                                         product      deploy
  card_payments
    CARD_PAYMENTS_SECRET             ****                                        environment  deploy

  A runtime parameter may be changed in the settings panel, which is not read here.
  Secret values are masked, use --show-secrets to reveal them.
```

It exits 0 whatever it finds. Use [`product:validate`](/cli/product/validate) for a check that fails.

---

## The layers

Weakest first, as the framework resolves them at boot ([Configuration](/framework/configuration)).

| Layer | Where |
|-------|-------|
| `default` | The feature's `[tool.splent.config]`, or the `default` of its schema |
| `product` | Your product's `[tool.splent.config]` |
| `environment` | `docker/.env` in development, `deploy/.env` in production |
| `features` | [Worked out](#worked-out) from what the features ask of the server in front |

### Values worked out from the features
{: #worked-out }

A setting of the [server in front](/foundations/feature-settings#server-in-front) that your product leaves out is worked out. Under the table is which feature asks for it, and with what.

```
  Worked out from what the features ask:
    PROXY_MAX_BODY_SIZE
      notes  NOTES_MAX_ATTACHMENT_SIZE = 20M
    PROXY_LONG_REQUEST_PATHS
      notes  /notes/<int:note_id>/export
```

### Values in the environment
{: #in-the-environment }

[`product:env --merge`](/cli/product/env) copies the defaults and the product's values into `docker/.env`. A value there counts as `environment` only when it differs from them.

Two sources are not read: your product's `config.py`, which [`product:config`](/cli/product/config) shows, and the settings panel, which can change a `runtime` parameter in the database.

---

## Lines under the table

| Line | Meaning |
|------|---------|
| `Drift, the environment overrides what the product decides` | `derivation` parameters whose value comes from the environment |
| `✗ KEY (feature): the product's value stops the boot: ...` | A product value the schema refuses |
| `✗ KEY (feature): the environment's value stops the boot: ...` | An environment value the schema refuses |
| `✗ KEY (feature): the environment's value is ignored: ...` | The environment's value of a `runtime` parameter does not fit, so the boot ignores it |
| `✗ KEY (feature): required, and neither the product nor the environment sets it` | A `required` parameter without a value |
| `Without a [tool.splent.config_schema], so not listed` | Selected features that declare no schema |

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev`, `--prod` | The environment, which chooses the features (the base list and `features_<env>`) and the environment file. Without either, `SPLENT_ENV`, and `dev` when that is unset |
| `--feature NAME` | Only the parameters of this feature, as `notes` or `splent_feature_notes` |
| `--show-secrets` | Print secret values in plain text |

Parameters of type `secret` are masked, and so are strings with a name such as `..._TOKEN` or `..._PASSWORD`.

A parameter declared with `uvl = true` also selects nodes of the SPL's feature model, with the value shown here (see [In the feature model](/foundations/feature-settings#in-the-feature-model)). [`product:validate`](/cli/product/validate), [`product:missing`](/cli/product/missing) and [`product:configure`](/cli/product/configure) use it.
