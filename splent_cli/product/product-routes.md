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

`product:routes` lists every HTTP route of your product with the feature that registers it. It needs a selected product (`SPLENT_APP`).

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
  ...
  /notes                              GET     splent_feature_notes    notes.index
  /notes                              POST    splent_feature_notes    notes.index
  /notes/<int:note_id>/delete         POST    splent_feature_notes    notes.delete
  /notes/<subfolder>/<path:filename>  GET     splent_feature_notes    notes.assets
  ...
  /static/<path:filename>             GET     (flask)                 static
```

`/<name>/<subfolder>/<path:filename>` serves the compiled assets of a feature with an `assets/` folder. Flask's own `/static/` route shows as `(flask)`.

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
    GET    /notes
    POST   /notes
    POST   /notes/<int:note_id>/delete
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
