---
layout: default
title: uvl
parent: Feature catalog
permalink: /catalog/uvl
feature: splent_feature_uvl
---

# uvl
{: .no_toc }

The UVL artifact type of a hub: everything a hub needs to hold models of the Universal Variability Language, on top of a core that holds any file. uvlhub is the hub that selects it, and a hub without it takes its own kind of files with no UVL anywhere. It merges the retired featuremodel and flamapy with what was UVL in dataset, hubfile and explore. GPL-3.0-or-later, as the UVL layer is.

- **Package** [`splent-io/splent_feature_uvl`](https://git.splent.io/splent-io/splent_feature_uvl)
- **Requires** auth, dataset 0.6.0 or later, hubfile 0.6.0 or later
- **Works with** explore 0.4.0 or later, statistics
- **In the OpenHubs line** in the or-group `tipo_artefacto` of `repositorio`, with `factlabel` and `generator` as its children

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The UVL model, a file type

uvl registers the `uvl` type in hubfile's [registry of file types](/catalog/hubfile#the-file-types-a-hub-takes).

- The upload zone takes the extensions `UVL_EXTENSIONS` names, whatever their case, up to `UVL_MAX_SIZE`, and a dataset's archive keeps them in its `uvl` folder.
- Every model that comes in, from wherever, is parsed with flamapy, and one that does not parse is refused with the line and column of what is wrong. The upload zone checks the syntax in the browser too, before the server does.
- Each model that joins a dataset gets its `FeatureModel`, in the transaction that stores it, and is counted in the dataset's `feature_model_count`. A model removed from a draft takes its feature model with it.
- Once the transaction commits, each model is transformed into the formats `UVL_DERIVED_FORMATS` keeps, Glencoe, DIMACS and SPLOT by default, under the model's key in hubfile's storage. `/flamapy/to_glencoe`, `/flamapy/to_cnf` and `/flamapy/to_splot` hand them over to whoever may read the dataset.

`FeatureModel` is uvlhub's `feature_model` table, and each file points at it through `Hubfile.feature_model_id`, a column uvl adds to hubfile's model with a declared extension. `is_uvl(name)` answers whether a file is a UVL model.

## On the dataset page

uvl fills hubfile's [workbench slots](/catalog/hubfile#the-file-workbench): a hub of UVL models browses models, as uvlhub does, and remembers its collapsed panels where uvlhub's workbench did; a model opens in the editor's `uvl` mode under the UVL logo, the export menu offers the derived formats, "Export to LaTeX" shows the model as a uvlhighlight listing or a ZIP that compiles, and "Open with Flamapy IDE" opens it in `FLAMAPY_IDE_URL`. On a file that is not a model none of it shows.

## Importing a model by URL

`/dataset/import?import=<url>` names the model and asks to confirm, and fetches nothing on the GET. The POST of the confirmation fetches it safely: only from the hosts `UVL_IMPORT_ALLOWED_HOSTS` names exactly, never from one that resolves to an address that is not public, following no redirect, and within `UVL_IMPORT_MAX_SIZE` and `UVL_IMPORT_TIMEOUT`. The model is staged in an upload of its own, checked as every file is, and dataset's upload form opens with it.

## The bridge with flamapyIDE

flamapyIDE saves a model to the hub with the user's session, from its own site. `GET /api/v1/auth/status` tells it who is signed in, and that route and dataset's `POST /api/v1/datasets/upload` answer the sites in `FLAMAPY_IDE_ORIGINS` with CORS and credentials, and no other. The IDE's calls carry the user's cookies only if the session cookie allows cross-site requests, which the framework's `SameSite=Lax` does not. Relaxing it is a decision with consequences, since the upload takes the session outside CSRF: see [SameSite](/framework/configuration#samesite).

## What explore and statistics get

On dataset's pages, a dataset's files are models ("3 models", through [`dataset.files.nouns`](/catalog/dataset#what-the-pages-say), dataset 0.12.0 or later). With explore 0.4.0 or later, uvl registers two [facets](/catalog/explore#facets): the number of UVL models of a dataset, a range of the explore page, and the feature model of each file. With statistics 0.5.0 or later it fills the dashboard's [slots](/catalog/statistics#slots): the number of feature models, also on the home card, the models per dataset, and the datasets with the most models.

## Taking over featuremodel and flamapy

uvl keeps featuremodel's table and the id of the revision that created it, `846acdf9eed2`, whose script creates the table and the column only when they are not there. A product moves over in one change.

1. Take featuremodel and flamapy out. featuremodel's migrations are applied, so [`feature:remove`](/cli/feature/remove) asks for `--force`. Never roll featuremodel back while it is declared: its downgrade drops the table and every feature model in it.
2. Add uvl, hubfile 0.6.0 and the releases of dataset, explore and statistics that follow featuremodel and flamapy out.
3. Run [`db:upgrade`](/cli/database/upgrade). `846acdf9eed2` finds the schema and leaves it.
4. Optionally run `splent db:rollback splent_feature_featuremodel` once it is no longer declared, which only removes its row from `splent_migrations`.

[Database](/framework/database#taking-over-another-features-tables) explains how a feature takes over another's tables.

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `FLAMAPY_IDE_ORIGINS` | list | `["https://ide.flamapy.org"]` | derivation | Sites of flamapyIDE that reach the hub with the user's session. Exact origins, never a pattern. Matches `https?://[A-Za-z0-9.-]+(:[0-9]+)?/?`. |
| `FLAMAPY_IDE_URL` | url | `"https://ide.flamapy.org"` | derivation | The flamapyIDE a model opens in. Empty draws no link. |
| `UVL_EXTENSIONS` | list | `[".uvl"]` | derivation | Extensions of a UVL model, whatever their case. Matches `\.?[A-Za-z0-9][A-Za-z0-9._-]*`. |
| `UVL_MAX_SIZE` | size | `"10M"` | derivation | Largest UVL model the hub takes, as 10M, 1G or a number of bytes. 0 means no limit. |
| `UVL_DERIVED_FORMATS` | list | `["glencoe", "dimacs", "splot"]` | derivation | Formats every model is transformed into. Items among `glencoe`, `dimacs`, `splot`. |
| `UVL_IMPORT_ALLOWED_HOSTS` | list | `["ide.flamapy.org", "raw.githubusercontent.com"]` | derivation | Host names a model may be imported from by URL, each by its exact name. Matches `[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?(\.[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?)*\.?`. |
| `UVL_IMPORT_MAX_SIZE` | size | `"10M"` | derivation | Most an imported model may have, as 10M or a number of bytes. 0 keeps the default: an import always has a cap. |
| `UVL_IMPORT_TIMEOUT` | int | `15` | derivation | Seconds the fetch of an imported model may take in all. From `1` to `300`. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:uvl generate [OPTIONS]` | Generate the missing download formats (Glencoe, DIMACS, SPLOT) of the UVL models. |
| `splent feature:uvl pending [OPTIONS]` | Show how many hubfiles are missing at least one download format. |

## See also

- [hubfile](/catalog/hubfile), whose registry it fills.
- [Retired features](/catalog#retired-features).
- The [README](https://git.splent.io/splent-io/splent_feature_uvl) for the third-party files it ships and their licences.
