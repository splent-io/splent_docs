---
layout: default
title: product:routes
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/routes
nav_order: 2
---

# product:routes
{: .no_toc }

Show all HTTP routes registered by the active product, with feature attribution.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent product:routes [--feature <name>] [--group]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--feature <name>` | Show only routes registered by this feature. Accepts short (`auth`) or full name (`splent_feature_auth`). |
| `--group` | Group routes by feature with route counts. |

---

## Example output

These examples come from a product with four features, `splent_feature_auth`, `splent_feature_signup`, `splent_feature_notes` and `splent_feature_public`.

### Flat table (default)

```
splent product:routes
```

```
  my_first_app  [dev]  4 feature(s)  20 route(s)

  ROUTE                               METHOD  FEATURE                ENDPOINT
  ───────────────────────────────────────────────────────────────────────────────────────────
  /                                   GET     splent_feature_public  public.index
  /account                            GET     splent_feature_auth    auth.my_account
  /account                            POST    splent_feature_auth    auth.my_account
  /admin/users                        GET     splent_feature_auth    auth.admin_users
  /admin/users/<int:user_id>/delete   POST    splent_feature_auth    auth.admin_users_delete
  /admin/users/<int:user_id>/edit     GET     splent_feature_auth    auth.admin_users_edit
  /admin/users/<int:user_id>/edit     POST    splent_feature_auth    auth.admin_users_edit
  /admin/users/new                    GET     splent_feature_auth    auth.admin_users_new
  /admin/users/new                    POST    splent_feature_auth    auth.admin_users_new
  /auth/<subfolder>/<path:filename>   GET     splent_feature_auth    auth.assets
  /login                              GET     splent_feature_auth    auth.login
  /login                              POST    splent_feature_auth    auth.login
  /logout                             GET     splent_feature_auth    auth.logout
  /notes                              GET     splent_feature_notes   notes.index
  /notes                              POST    splent_feature_notes   notes.index
  /notes/<int:note_id>/delete         POST    splent_feature_notes   notes.delete
  /notes/<subfolder>/<path:filename>  GET     splent_feature_notes   notes.assets
  /signup/                            GET     splent_feature_signup  signup.show_signup_form
  /signup/                            POST    splent_feature_signup  signup.show_signup_form
  /static/<path:filename>             GET     (flask)                static
```

A feature with an `assets/` folder also registers `/<name>/<subfolder>/<path:filename>`, which serves its compiled assets. Flask's own `/static/` route is shown as `(flask)`.

### Grouped by feature

```
splent product:routes --group
```

```
  my_first_app  [dev]

  (flask)  (1 routes)
    GET    /static/<path:filename>

  splent_feature_auth  (12 routes)
    GET    /account
    POST   /account
    GET    /admin/users
    POST   /admin/users/<int:user_id>/delete
    GET    /admin/users/<int:user_id>/edit
    POST   /admin/users/<int:user_id>/edit
    GET    /admin/users/new
    POST   /admin/users/new
    GET    /auth/<subfolder>/<path:filename>
    GET    /login
    POST   /login
    GET    /logout

  splent_feature_notes  (4 routes)
    GET    /notes
    POST   /notes
    POST   /notes/<int:note_id>/delete
    GET    /notes/<subfolder>/<path:filename>

  splent_feature_public  (1 routes)
    GET    /

  splent_feature_signup  (2 routes)
    GET    /signup/
    POST   /signup/
```

### Filtered by feature

```
splent product:routes --feature auth
```

Shows only the routes registered by `splent_feature_auth`.

---

## How it works

During Flask startup, the `FeatureIntegrator` traces which feature registers each blueprint. This mapping is stored in `app.extensions['splent_blueprint_trace']`. The command boots the application and reads this trace to attribute every route to its source feature.

---

## Requirements

- A product must be selected (`splent product:select`).

---

## See also

- [`product:config`](/cli/product/config). Inspect the resolved configuration with origin tracing
- [`product:containers`](/cli/product/containers). Show Docker container status
