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

Every feature declares what it provides, requires, and allows to be overridden, all in `pyproject.toml`.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Feature contract

This is the contract that `feature:contract --write` writes for `splent_feature_auth`. Long lists are shortened, and a comment marks each cut.

```toml
[tool.splent.contract]
description = "Authentication with registration, login, logout and session management"
archetype = "full"

[tool.splent.contract.provides]
routes     = ["/account", "/admin/users", "/login", "/logout"]  # plus the /admin/users/... edit, new and delete routes
blueprints = ["auth_bp"]
models     = ["User"]
commands   = ["create-user", "list-users", "set-password", "set-role"]
hooks      = ["layout.anonymous_sidebar", "layout.authenticated_sidebar", "layout.footer"]  # plus five more
services   = ["AuthenticationService"]
signals    = ["user-deleting", "user-registered"]
translations = ["es"]
docker     = []

[tool.splent.contract.requires]
features = []
env_vars = ["AUTH_FOOTER_LOGIN", "AUTH_LOGIN_LAYOUT", "AUTH_MIGRATION_LEGACY_ROLE", "AUTH_NAV_LOGIN"]
signals  = []
```

`auth` has no sign-up page. Self-registration is the optional `splent_feature_signup`, which requires `auth` and provides `/signup/` itself. `auth` still defines the `user-registered` signal. `AuthenticationService.create_user` sends it, and `signup` creates its users through that service. `user-deleting` is sent while an account is being deleted, so a feature whose rows point at it removes them in the same transaction. [The account signals of auth](/framework/signals#the-account-signals-of-auth) describes both, and the `ConfirmemailService` contract through which an e-mail confirmation feature plugs in.

`AUTH_LOGIN_LAYOUT` names the template the sign-in page extends. Empty means `base_template.html`, the admin shell, which suits a product that is only a back office. A product with a public shell sets `AUTH_LOGIN_LAYOUT = "public_base.html"` in its `[tool.splent.config]`, so its front door looks like the rest of the site. `splent_feature_signup` extends the same template, with the same markup, so the two pages of the front door always share a shell.

The contract is **auto-generated** by `feature:contract --write` and updated during `feature:release`. If `config.py` is missing, `feature:contract --write` prompts to run `feature:inject-config`.

---

## Extension points

Features declare which parts are safe to override.

```toml
[tool.splent.contract.extensible]
services  = ["AuthenticationService"]
templates = ["auth/login_form.html", "auth/my_account.html"]  # plus ten more
models    = ["User"]
hooks     = ["auth.login.form_footer", "layout.anonymous_sidebar"]  # plus seven more
routes    = true
```

`routes = true` means the feature defines a blueprint, so a refiner may add routes to it.

Auto-inferred from source code during release. See [Extension points](/foundations/extensibility/extension-points).

---

## Dependency rules

Features declare dependencies via the UVL model, subject to one fundamental rule.

> **If A depends on B (`A => B`), then A may import from B, but B must never import from A.**

| Allowed | Forbidden |
|---------|-----------|
| `profile` imports from `auth` | `auth` imports from `profile` |
| `confirmemail` imports from `mail` | `mail` imports from `confirmemail` |

For upstream communication, use [signals](/foundations/feature-lifecycle/signals), never direct imports.

Validate with the command below.

```bash
splent product:validate
```

---

## Naming conventions

| Element | Convention | Example |
|---------|-----------|---------|
| Package name | `splent_feature_<name>` | `splent_feature_auth` |
| Namespace | `splent_io` | `splent_io.splent_feature_auth` |
| Blueprint | `<name>_bp` | `auth_bp` |
| Template dir | `templates/<name>/` | `templates/auth/` |
| Bundle file | `<name>.bundle.js` | `auth.bundle.js` |
| Seeder class | `<Name>Seeder` | `AuthSeeder` |
| Service class | `<Name>Service` | `AuthenticationService` |

---

## Creating a feature

```bash
splent feature:create splent-io/splent_feature_notes
```

Scaffolds the full directory structure. See [`feature:create`](/cli/feature/create).

---

## See also

- [pyproject.toml reference](/foundations/sources-of-truth/pyproject). Full contract format
- [`feature:contract`](/cli/feature/contract). Infer contract from source
- [`feature:install`](/cli/feature/install). Checks contract dependencies before installing
- [Extension points](/foundations/extensibility/extension-points). How refinements use the contract
