---
layout: default
title: "9. A second hub from the OpenHubs line"
parent: Tutorials
nav_order: 9
permalink: /tutorials/second-hub
---

# A second hub from the OpenHubs line
{: .no_toc }

Derive a second product from a line that already has one, next to it in the same workspace, choosing features and setting parameters only.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The example

`openhubs_spl` is the line of research data hubs. Its first product is uvlhub, a hub of UVL feature models that publishes on Zenodo. The second, [`filehub_splent`](https://git.splent.io/splent-io/filehub_splent), keeps the core every hub shares and leaves the UVL layer and Zenodo out.

| | uvlhub_splent | filehub_splent |
|---|---|---|
| What a dataset holds | UVL models (`uvl`, `factlabel`, `generator`) | Files of any kind (hubfile's generic type) |
| Where it is published | Zenodo, with a DOI (`zenodo`) | On the hub, with an identifier of its own (`local_publication`) |
| Sessions | `session_redis` | `session_filesystem` |
| Search | explore on Elasticsearch | explore on its database, with no search node (`elasticsearch` left out) |
| Configuration | parameters, no refinement | parameters, no refinement |

Nothing in the second product is a copy or a refinement of the first. It differs only in which features it selects and in the values of their parameters.

---

## Create it without changing the selection

The workspace keeps working on the first product: agents, release gates and your own commands all use the selected one. Create the second with `--no-select`, and name it on each command with `SPLENT_APP` (see [Another product for one command](/cli/product/select#another-product-for-one-command)).

```bash
splent product:create filehub_splent --spl openhubs_spl --no-select
SPLENT_APP=filehub_splent splent feature:attach splent-io/splent_feature_hubfile v0.9.0
SPLENT_APP=filehub_splent splent feature:attach splent-io/splent_feature_local_publication v0.1.0
```

`feature:attach` pins each feature to a release, the ones the first product pins where both have it. `product:configure` walks the model instead, interactively.

---

## Configure it with parameters

What makes it a hub of files is one parameter of hubfile, not a feature of its own:

```toml
[tool.splent.config]
SITE_NAME = "OpenHubs File Hub"
SITE_TAGLINE = "Datasets of files of any kind, published on the hub"
AUTH_REQUIRE_VERIFIED_EMAIL = true
# hubfile's generic file type takes any file. Empty, the default, takes
# none, so a hub without uvl would take nothing.
HUBFILE_FILE_EXTENSIONS = ["*"]
DATASET_PUBLISH_POLICY = "verified"
```

With `local_publication` as its only provider, a dataset published here gets a ULID as its identifier and its landing at `/records/<pid>/`, and every citation names that landing.

`SPLENT_APP=filehub_splent splent product:params` lists what each feature takes, and phase 6 of [`product:validate`](/cli/product/validate) checks every value against its schema.

---

## What the line has to say

A second product tests the line as much as the catalog. Version 9 of `openhubs_spl` has `tipo_artefacto` as a mandatory or-group whose only child is `uvl`, so a hub without UVL is not one of its configurations, and phase 1 of `product:validate` fails. The change it needs is a node that stands for hubfile's parameter, so the product's value selects it (see [In the feature model](/foundations/feature-settings#in-the-feature-model)):

```
tipo_artefacto
    or
        uvl {org 'splent-io', package 'splent_feature_uvl'}
        generic_files {param 'HUBFILE_FILE_EXTENSIONS'}
```

To try a change of the model before it is published, point `WORKING_DIR` at a copy of the workspace whose `splent_spl_openhubs/` holds the edited model, and run `product:validate --only config` there: the working copy of every product stays as it is.

---

## Bring it up next to the first

Its ports come from its name, so both stacks run at once. While `product:validate` fails, `product:derive --dev` refuses to start, and the steps it runs bring the stack up one by one.

```bash
SPLENT_APP=filehub_splent splent product:resolve --dev --strict
SPLENT_APP=filehub_splent splent product:env --generate --all --dev
SPLENT_APP=filehub_splent splent product:env --merge --dev
SPLENT_APP=filehub_splent splent product:up --dev
SPLENT_APP=filehub_splent splent product:run --dev
```

Test it, and stop it when you are done:

```bash
splent product:test --product filehub_splent --own-tests
SPLENT_APP=filehub_splent splent product:down --dev
```

The product's own tests walk the hub as a person does: sign up and confirm, upload a CSV and a PDF, publish, open the landing, download, find it in explore and cite it.

---

## What the second hub found

Deriving it showed where the catalog still assumes the first hub: Zenodo in the wording of dataset's pages, models in hubfile's workbench, DOIs in explore's results, a search that needed Elasticsearch, a UVL-only upload in API v1, and two features declaring `/records/<pid>`. The product keeps the list, with a fix for each, in `docs/catalog-assumptions.md`, for the releases that remove them.
