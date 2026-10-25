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

Lists every HTTP route of the active product with the feature that registers it. It boots the app and reads `app.extensions['splent_blueprint_trace']`, where the framework records which feature registered each blueprint.

---

## Example

From a product with `splent_feature_auth`, `splent_feature_signup`, `splent_feature_notes` and `splent_feature_public`.

```bash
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

A feature with an `assets/` folder also registers `/<name>/<subfolder>/<path:filename>` for its compiled assets. Flask's own `/static/` route shows as `(flask)`.

`--group` lists the routes by feature, with counts.

```bash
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

## Options

| Option | Description |
|--------|-------------|
| `--feature NAME` | Only the routes of this feature, by short (`auth`) or full name (`splent_feature_auth`). |
| `--group` | Group the routes by feature, with counts. |

## Requirements

- A selected product (`SPLENT_APP`).

The command builds the product's app, in development unless `SPLENT_ENV` says otherwise. It runs in the product's web container, `<product>_web`, when that container is up and the product is another one than the selection (`SPLENT_APP=<name> splent product:routes`), or when the features need a package the CLI's image lacks; otherwise it runs in the CLI's container. Up to CLI 1.44 it always built the app in the CLI's container, and failed on the first package only the product's image installs.

## See also

- [`product:config`](/cli/product/config) shows the resolved configuration and where each value comes from.
