---
layout: default
title: Contract and dependencies
parent: Feature anatomy
grand_parent: Foundations
permalink: /foundations/feature-anatomy/contract
nav_order: 4
---

# Contract and dependencies
{: .no_toc }

Every feature declares in its `pyproject.toml` what it provides, what it requires and what others may override. [`feature:contract --write`](/cli/feature/contract) generates the declaration from the source, and `feature:release` refreshes it.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Feature contract

This is the contract of `splent_feature_auth`, with long lists cut and a comment at each cut.

```toml
[tool.splent.contract]
description = "Authentication with registration, login, logout and session management"
archetype = "full"

[tool.splent.contract.provides]
routes     = ["/account", "/admin/users", "/login", "/logout"]  # plus the /admin/users/... edit, new and delete routes
blueprints = ["auth_bp"]
models     = ["ThrottleFailure", "User"]
commands   = ["create-user", "list-users", "set-password", "set-role"]
hooks      = ["layout.anonymous_sidebar", "layout.authenticated_sidebar", "layout.footer"]  # plus five more
services   = ["AuthenticationService"]
signals    = ["user-deleting", "user-registered"]
translations = ["es"]
docker     = []

[tool.splent.contract.requires]
features = []
env_vars = ["AUTH_FOOTER_LOGIN", "AUTH_LOGIN_LAYOUT", "AUTH_NAV_LOGIN"]  # plus four for the login throttle and one for the role migration
signals  = []
```

What each field is inferred from, and which fields survive regeneration, is in [The feature contract](/foundations/sources-of-truth/pyproject#the-feature-contract). When `config.py` is missing, `feature:contract --write` offers to run `feature:inject-config`.

A few things this contract shows.

- **`auth` has no sign-up page.** Self-registration is the optional `splent_feature_signup`, which requires `auth` and provides `/signup/`. `auth` defines the `user-registered` signal, `AuthenticationService.create_user` sends it, and `signup` creates its users through that service.
- **`user-deleting`** is sent while an account is being deleted, so a feature whose rows point at the account removes them in the same transaction. [The account signals of auth](/framework/signals#the-account-signals-of-auth) describes both signals, and the `ConfirmemailService` contract an e-mail confirmation feature plugs into.
- **`AUTH_LOGIN_LAYOUT`** names the template the sign-in page extends. Empty means `base_template.html`, the admin shell, which suits a product that is only a back office. A product with a public shell sets `AUTH_LOGIN_LAYOUT = "public_base.html"` in its `[tool.splent.config]`. `splent_feature_signup` extends the same template, so both pages of the front door share a shell.

---

## Extension points

A feature also declares which of its parts are safe to override.

```toml
[tool.splent.contract.extensible]
services  = ["AuthenticationService"]
templates = ["auth/login_form.html", "auth/my_account.html"]  # plus ten more
models    = ["ThrottleFailure", "User"]
hooks     = ["auth.login.form_footer", "layout.anonymous_sidebar"]  # plus seven more
routes    = true
```

`routes = true` means the feature defines a blueprint, so a refiner may add routes to it. See [Extension points](/foundations/extensibility/extension-points).

---

## Dependency rules

Dependencies between features are declared in the UVL model, and one rule follows from them.

> **If A depends on B (`A => B`), A may import from B, and B never imports from A.**

| Allowed | Forbidden |
|---------|-----------|
| `profile` imports from `auth` | `auth` imports from `profile` |
| `confirmemail` imports from `mail` | `mail` imports from `confirmemail` |

To reach a feature that depends on yours, use [signals](/foundations/feature-lifecycle/signals), never an import. [`product:validate`](/cli/product/validate) checks the rule.

```bash
splent product:validate
```

---

## Naming conventions

| Element | Convention | Example |
|---------|------------|---------|
| Package name | `splent_feature_<name>` | `splent_feature_auth` |
| Namespace | `splent_io` | `splent_io.splent_feature_auth` |
| Blueprint | `<name>_bp` | `auth_bp` |
| Template directory | `templates/<name>/` | `templates/auth/` |
| Bundle file | `<name>.bundle.js` | `auth.bundle.js` |
| Seeder class | `<Name>Seeder` | `AuthSeeder` |
| Service class | `<Name>Service` | `AuthenticationService` |

---

## Creating a feature

```bash
splent feature:create splent-io/splent_feature_notes
```

It scaffolds the whole directory structure. See [`feature:create`](/cli/feature/create).

---

## See also

- [pyproject.toml](/foundations/sources-of-truth/pyproject#in-a-feature). The contract format and how each field is inferred
- [`feature:contract`](/cli/feature/contract). Infer the contract from the source
- [`feature:install`](/cli/feature/install). Checks contract dependencies before installing
- [Extension points](/foundations/extensibility/extension-points). How refinements use the contract
