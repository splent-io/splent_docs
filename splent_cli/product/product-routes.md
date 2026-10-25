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

From a product with `splent_feature_landing`, `splent_feature_notes`, `splent_feature_reports` and `splent_feature_shop`.

```bash
splent product:routes
```

```
  my_first_app  [dev]  4 feature(s)  16 route(s)

  ROUTE                               METHOD  FEATURE                 ENDPOINT
  ────────────────────────────────────────────────────────────────────────────────────────────
  /                                   GET     splent_feature_landing  landing.index
  /admin/shop                         GET     splent_feature_shop     shop.admin_index
  /admin/shop/<int:item_id>/delete    POST    splent_feature_shop     shop.admin_delete
  /admin/shop/<int:item_id>/edit      GET     splent_feature_shop     shop.admin_edit
  /admin/shop/<int:item_id>/edit      POST    splent_feature_shop     shop.admin_edit
  /admin/shop/new                     GET     splent_feature_shop     shop.admin_new
  /admin/shop/new                     POST    splent_feature_shop     shop.admin_new
  /notes                              GET     splent_feature_notes    notes.index
  /notes                              POST    splent_feature_notes    notes.index
  /notes/<int:note_id>/delete         POST    splent_feature_notes    notes.delete
  /notes/<subfolder>/<path:filename>  GET     splent_feature_notes    notes.assets
  /reports/                           GET     splent_feature_reports  reports.index
  /shop                               GET     splent_feature_shop     shop.index
  /shop/<slug>                        GET     splent_feature_shop     shop.detail
  /shop/<subfolder>/<path:filename>   GET     splent_feature_shop     shop.assets
  /static/<path:filename>             GET     (flask)                 static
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

  splent_feature_landing  (1 routes)
    GET    /

  splent_feature_notes  (4 routes)
    GET    /notes
    POST   /notes
    POST   /notes/<int:note_id>/delete
    GET    /notes/<subfolder>/<path:filename>

  splent_feature_reports  (1 routes)
    GET    /reports/

  splent_feature_shop  (9 routes)
    GET    /admin/shop
    POST   /admin/shop/<int:item_id>/delete
    GET    /admin/shop/<int:item_id>/edit
    POST   /admin/shop/<int:item_id>/edit
    GET    /admin/shop/new
    POST   /admin/shop/new
    GET    /shop
    GET    /shop/<slug>
    GET    /shop/<subfolder>/<path:filename>
```

## Options

| Option | Description |
|--------|-------------|
| `--feature NAME` | Only the routes of this feature, by short (`notes`) or full name (`splent_feature_notes`). |
| `--group` | Group the routes by feature, with counts. |

## Requirements

- A selected product (`SPLENT_APP`).

The command builds the product's app, in development unless `SPLENT_ENV` says otherwise. It runs in the product's web container, `<product>_web`, when that container is up and the product is another one than the selection (`SPLENT_APP=<name> splent product:routes`), or when the features need a package the CLI's image lacks; otherwise it runs in the CLI's container. Up to CLI 1.44 it always built the app in the CLI's container, and failed on the first package only the product's image installs. When it moves to the web container because a package is missing, it prints nothing of the attempt in the CLI's container first (CLI 1.49 and later), so the output is the web container's alone.

## See also

- [`product:config`](/cli/product/config) shows the resolved configuration and where each value comes from.
