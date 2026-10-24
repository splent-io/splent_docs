---
layout: default
title: product:missing
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/missing
nav_order: 4
---

# product:missing
{: .no_toc }

Lists the features the UVL model requires, through its `=>` constraints, that `pyproject.toml` does not declare. Run it before [`product:validate`](/cli/product/validate) to find the missing dependencies, and [`product:auto-require`](/cli/product/auto-require) to add them.

---

## Example

```bash
splent product:missing
```

The selection it checks is the one `product:validate` checks, `[tool.splent].features` plus `features_dev` or `features_prod` for the current `SPLENT_ENV` (`dev` when unset), and the nodes of parameters the product's values select ([In the feature model](/foundations/feature-settings#in-the-feature-model)), so their constraints count too.

A node of a parameter that a constraint asks for is a value to set, never a feature to add: it has no package.

```
Selected : app, auth, captcha, signup
Values   : captcha_on_signup (CAPTCHA_PROTECTED_FORMS = signup)

Missing dependencies detected:
- signup requires captcha_on_login

Values to set in [tool.splent.config]: CAPTCHA_PROTECTED_FORMS includes login
```

## Options

| Option | Description |
|--------|-------------|
| `--pyproject PATH` | Read this `pyproject.toml` instead of the product's. |
| `--fail` | Exit with code 2 when a dependency is missing. |

## Requirements

- A selected product (`SPLENT_APP`).
