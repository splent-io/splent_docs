---
layout: default
title: dataset_api
parent: Feature catalog
permalink: /catalog/dataset-api
feature: splent_feature_dataset_api
---

# dataset_api
{: .no_toc }

The REST API of the datasets and their files, out of [dataset](/catalog/dataset): `/api/v1/datasets*`, `/api/v1/me/datasets` and `/api/v1/files*`, at the addresses dataset served them at, with the same methods and answers. A client of uvlhub 2.12, the marketplace's first, notices nothing; what is new comes beside what it reads.

- **Package** [`splent-io/splent_feature_dataset_api`](https://git.splent.io/splent-io/splent_feature_dataset_api)
- **Requires** apikeys 0.10.0, auth, dataset 0.12.0
- **Works with** hubfile (the files), audit (the trail of its writes), apidocs (its OpenAPI)
- **In the OpenHubs line** optional, in `repositorio`, with `dataset_api => apikeys`, `auth` and `dataset`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## What a token may do

Each kind of call asks for its own scope, registered with [apikeys](/catalog/apikeys#scopes):

| Scope | Lets a token |
|-------|--------------|
| `datasets:read` | Read datasets, their versions, files and transfers. A default |
| `datasets:write` | Upload a dataset, as a draft |
| `datasets:publish` | Publish a draft or a new version, which mints an identifier |
| `datasets:transfer` | Offer a dataset to another account, and answer or take back an offer |
| `datasets:delete` | Delete a draft |

The two scopes of uvlhub 2.12's keys, one to read datasets and one to write them, are [aliases](/catalog/apikeys#scopes) of these: a key carried over with the second keeps uploading, publishing, transferring and deleting, and a product whose `APIKEYS_SCOPES` names the two old ones offers the five.

What is published is read without a token, a number of calls a minute per address (`APIKEYS_PUBLIC_READS_PER_MINUTE`, 60 by default). A token can be limited to some of its owner's datasets, a lineage at a time, on the token form or with `"resources": {"dataset": [4]}` on `POST /api/v1/auth/tokens`: it acts on those alone, and reads the rest only where anyone may.

## The upload of any file

On a hub with the UVL layer, `POST /api/v1/datasets/upload` takes a UVL model, as uvlhub's always did: `uvl_file` or `file`, or its text as `uvl_content` or `content`, checked by uvl before the draft exists when a token sends it, and answered with `feature_models_created`. On a hub without it, it takes a file of any kind the hub takes: `file` or `uvl_file`, or its text as `content` with its `filename`. Its bytes and its name are kept as they came, and hubfile's ingest takes or refuses it, as it does every file that comes in: its type by its name (`HUBFILE_FILE_EXTENSIONS`), its size (413 past what its type takes) and the type's check. `uvl_content` there is a 400. Both answer `files_created` too.

## How a route is written

Each route says what it needs to the resource layer, which resolves the token, loads what the route acts on, asks dataset's [access policy](/catalog/dataset#who-may-read-and-change-it) and the token's reach, and refuses the way v1 always did:

```python
@dataset_api_bp.route("/api/v1/datasets/<int:dataset_id>/publish", methods=["POST"])
@trailed("publish")
@api_resource(PUBLISH, DATASET, OWNER)
def api_publish_dataset(dataset):
    ...
```

Every body is built from a versioned schema (`DatasetV1`, `LineageV1`, `TransferV1`), and the route's `openapi` attribute hands the same schema to [apidocs](/catalog#repository), so the document cannot drift from the answer. Every list pages one way (`page`, `per_page` up to 100, `next` and `prev`). Every write goes to the framework's `record_event`, as `api.<operation>`, with the token's id and prefix, whatever it answered.

## Versions of the API

v1 only grows: a new route, key, optional parameter or a refusal only a new feature can meet. What would break a client goes to v2, served beside v1, and each route of v1 it replaces answers with `Deprecation`, `Sunset` once decided, and a `Link` to why. The policy is the feature's [docs/versioning.md](https://git.splent.io/splent-io/splent_feature_dataset_api/src/branch/main/docs/versioning.md). `/api/v1/files/<id>/metadata`, which no feature can answer since the UVL layer merged, is deprecated and kept while uvlhub's frozen manifest lists it.

## Moving a product to it

dataset 0.11.0 serves v1 itself only in a product with apikeys and without dataset_api, deprecated, and 0.12.0 no longer will. Adding dataset_api moves every rule's endpoint from `dataset.<view>` to `dataset_api.<view>`, the view's name unchanged, and nothing else: a product that freezes its routes by endpoint updates those rows.

## See also

- [dataset](/catalog/dataset), whose datasets, policy and publication it serves.
- [apikeys](/catalog/apikeys), for scopes, aliases, public reads and limited tokens.
- The [README](https://git.splent.io/splent-io/splent_feature_dataset_api) for every route.
