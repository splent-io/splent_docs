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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:routes` lists every HTTP route of your product with the feature that registers it and the decorators it is behind. It needs a selected product (`SPLENT_APP`).

```bash
splent product:routes
```

```
  my_first_app  [dev]  4 feature(s)  16 route(s)

  ROUTE                               METHOD  FEATURE                 ENDPOINT           BEHIND
  ──────────────────────────────────────────────────────────────────────────────────────────────────────────
  /                                   GET     splent_feature_landing  landing.index
  /admin/shop                         GET     splent_feature_shop     shop.admin_index   role_required(admin)
  /admin/shop/<int:item_id>/delete    POST    splent_feature_shop     shop.admin_delete  role_required(admin)
  ...
  /notes                              GET     splent_feature_notes    notes.index        login_required
  /notes                              POST    splent_feature_notes    notes.index        login_required
  /notes/<int:note_id>/delete         POST    splent_feature_notes    notes.delete       login_required
  /notes/<subfolder>/<path:filename>  GET     splent_feature_notes    notes.assets
  ...
  /static/<path:filename>             GET     (flask)                 static
```

`/<name>/<subfolder>/<path:filename>` serves the compiled assets of a feature with an `assets/` folder. Flask's own `/static/` route shows as `(flask)`.

`BEHIND` is what runs before the screen, the first one first. It covers the decorators written above the screen and the ones its [group](/framework/middleware) puts. An empty one means the screen opens to anyone, unless a check inside it or a `before_request` hook says otherwise.

---

## Grouping the routes by feature

```bash
splent product:routes --group
```

```
  my_first_app  [dev]

  (flask)  (1 routes)
    GET    /static/<path:filename>

  splent_feature_notes  (4 routes)
    GET    /notes                              login_required
    POST   /notes                              login_required
    POST   /notes/<int:note_id>/delete         login_required
    GET    /notes/<subfolder>/<path:filename>
```

---

## Reference

| Option | Description |
|--------|-------------|
| `--feature NAME` | Only the routes of this feature, as `notes` or `splent_feature_notes` |
| `--group` | Group the routes by feature, with counts |

When nothing matches it prints `No routes matched.`

It builds your product's app, in development unless `SPLENT_ENV` says otherwise. It runs in the CLI's container, or in the running `<product>_web` when you name another product with `SPLENT_APP=<name> splent product:routes` or a feature needs a package the CLI's image lacks.
