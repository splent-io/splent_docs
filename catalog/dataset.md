---
layout: default
title: dataset
parent: Feature catalog
permalink: /catalog/dataset
feature: splent_feature_dataset
---

# dataset
{: .no_toc }

The datasets of a hub: their metadata, authors and versions, who may read and change them, and how they are published. It names no file type and no publisher. Its files come from [hubfile](/catalog/hubfile), its publication from a provider such as zenodo or [local_publication](/catalog/local-publication), and the features stacked on top fill the slots and registries it opens.

- **Package** [`splent-io/splent_feature_dataset`](https://git.splent.io/splent-io/splent_feature_dataset)
- **Requires** auth 1.23.0 or later
- **Works with** hubfile 0.5.0 or later, curation, orcid, profile, public, signup, and apikeys, with which it serves API v1 itself, deprecated, while the product has no [dataset_api](/catalog/dataset-api)
- **In the OpenHubs line** mandatory, in `repositorio`, with the [parameter nodes](/catalog/openhubs#parameter-nodes) of `DATASET_HOME_ORDER` and `DATASET_PUBLISH_POLICY`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The life of a dataset

A dataset carries its state, `status`, and `lifecycle.py` is the one place that moves it, refusing every move it does not list. Whether a dataset is published is read from its state, not from its DOI.

| Status | Means |
|--------|-------|
| `draft` | Being prepared. The upload and the edit form leave every dataset here |
| `submitted`, `approved` | Sent to review by the hub's policy, and approved by a reviewer, then published. Rejected, or taken back by its owner, it is a draft again |
| `publishing` | Its provider is minting the record, so no second publication starts |
| `published` | Public, with its identifier |
| `sync_pending` | Published, with metadata changes the provider has not taken yet |
| `failed` | A publication that did not finish. Publishing again asks the provider first |
| `withdrawn` | Taken down. Its identifier answers with a tombstone |

`visibility` says whom it names: `public`, `anonymous` (no output names its authors) or `restricted_pending_review`. A published dataset is never deleted, since its DOI is permanent: it is withdrawn, and its landing then answers 410, or 451 for a legal reason, with how to cite it and why it went. A draft is deleted whatever its age, and its files go to hubfile's trash once the deletion commits.

## Who may read and change it

`DatasetAccessPolicy` is the one rule. The pages, the downloads and the API of this feature ask it, and so do hubfile, uvl, factlabel, rating, explore and statistics, through the service locator. It is also the [file access resolver](/framework/access-control#protected-files) of the files dataset owns.

- A published dataset that is public or anonymous is everyone's to read.
- A draft, a publication under way or failed, or a dataset held for review is its owner's and an administrator's, and one waiting for review its reviewers' too.
- A withdrawn dataset is an administrator's alone.
- Only its owner changes it, and not while it is being published, while it waits for review, or once it is withdrawn.

Anyone else is told the dataset does not exist (404), and one who may read it but not change it gets a 403. `public_clause()` and `readable_clause(user)` are the same rule as SQL, for listings and counters.

## Publishing through a provider

A provider implements `DepositionProvider` (`publication.py`) and registers itself from its `init_feature`, as captcha's providers do.

```python
from splent_io.splent_feature_dataset.publication import register_deposition_provider


def init_feature(app):
    register_deposition_provider(app, MyProvider)
```

| Method | What it does |
|--------|--------------|
| `create(deposit)`, `new_version(record_id, deposit)` | Open a draft record, of a new dataset or of a new version |
| `upload(record_id, package)` | Put the deposit's files in the draft |
| `publish(record_id)` | Mint the identifier, which cannot be taken back. Answers the `Record` |
| `fetch_record(record_id)` | The record as the provider holds it |
| `delete_unpublished(record_id)`, `discard(record_id)` | Drop a draft never published, or the changes of a published record |
| `update_metadata(record_id, deposit)` | Send a published record's new metadata |
| `landing_url(pid)`, `record_url(record_id)` | Where the record is read, on the hub and at the provider |
| `deposition_id(record_id)` | The record id as the number API v1's `deposition_id` holds (zenodo's), or None |
| `health()`, `health_url()` | Whether it answers now, and where a page asks: `/datasets/providers/<name>/health` by default, which calls `health()` |
| `syncs_metadata` | Whether its records keep a copy of the metadata elsewhere, which a change on the hub has to reach. By default a provider of DOIs does (zenodo) and one of the hub's own identifiers does not (local_publication) |

A provider is handed a neutral `Deposit`, built from the same fields as the DataCite record the landing serves, and a `DepositPackage`, the ZIP hubfile writes from the dataset's rows. It raises one of four errors, each with the status a route answers: `ProviderValidationError` (422), `ProviderAuthError` (502), `ProviderUnavailable` and `ProviderRateLimited` (503). A dataset keeps the provider it reached, its new versions included; a new publication takes the one its request names, else `DATASET_PUBLICATION_PROVIDER`, else the only one installed.

`PublishDataset` is the one orchestrator, for the web, API v1 and the retries. The request claims the dataset, hands the work to the framework's [task runner](/framework/tasks) and waits for it at most `DATASET_PUBLISH_WAIT` seconds. A failure before the publish step deletes the draft it opened; one that cannot say whether it minted leaves the record named, and the next attempt asks the provider first, so a record is never minted twice. `splent feature:dataset publication-reconcile`, run from cron, settles what a restart cut short.

## What the pages say

The words of the pages come from what the product installs, never from a product's copy of a template, and each one is translatable.

| What | Comes from | uvlhub | A hub of files (filehub) |
|------|------------|--------|--------------------------|
| Publishing a draft | The provider the publish dialog names first: its `label`, and whether it `syncs_metadata` | "Sync to Zenodo and make public", "Synchronized datasets", "This dataset is local" | "Publish", "Publish on this hub", "Published datasets", "Drafts", "This dataset is a draft" |
| The identifier | Whether every provider installed mints DOIs (`publication_mints_dois()`), and each dataset's own (`identifier_label()`) | "Dataset DOI", "mints its DOI for good" | "Identifier", "mints its identifier for good" |
| The files | `dataset.files.nouns`, which the feature that knows them fills | "3 models" (uvl) | "3 files" |
| Retrying a metadata change | Only a dataset whose provider syncs metadata, asked at its `health_url()` | "Retry sync to Zenodo" | never offered |

A draft's page is `/datasets/<id>/draft/`, and uvlhub's `/datasets/unsynchronized/<id>/` answers the same. The publish step answers at `/datasets/<id>/publish` and at uvlhub's `/datasets/sync/<id>`, which My datasets posts to while nginx gives only that one the long timeout of a publication. The upload's `dataset_type` is `draft`, `anonymous` or `published`, uvlhub's `zenodo` and `zenodo_anonymous` taken as the last two.

`splent db:seed` makes four sample datasets: on a hub of DOIs, uvlhub's published records with the sample DOIs whose files uvl seeds; on any other, drafts, with no false DOI and no published dataset without a file.

## Who publishes

The hub's policy (`policy.py`) is asked before anything reaches a provider.

| `DATASET_PUBLISH_POLICY` | Who publishes |
|--------------------------|---------------|
| `open` | Any owner |
| `verified` | An owner whose address is confirmed |
| `curated` | As `verified`, and an owner the reviewer does not trust sends the dataset to review instead |

The reviewer is a feature that implements `PublicationReviewer` and registers itself with `register_publication_reviewer`, [curation](/catalog/curation). A `curated` product without one does not start. `DATASET_PUBLISH_PAUSED` holds every publication, for the cutover of a hub to a new version.

## Versions and identifiers

A new version is a version draft: a dataset of its own that points at the version it comes from, with its metadata, authors and a copy of every file (hubfile's `copy_into`), which its owner changes as any draft before publishing it as a version of the same record. `LineageService` keeps the versions, and its `changes` say what a version keeps, replaces, adds and removes.

Every dataset keeps its sequential id and has three more.

| Identifier | What it is |
|------------|------------|
| `public_id` | A ULID given as the dataset is made. `/records/<public_id>/` is its canonical landing once published, and cannot be guessed from another one |
| `lineage_root_id` | The first version of its lineage, so a lineage is one query away |
| `concept_pid` | The identifier of every version, Zenodo's concept DOI. `/doi/<concept>/` answers 302 to the newest published version |

What a dataset was published under is `pid` and `pid_scheme`: a DOI (`doi`), or an identifier of the hub's own (`local`). `DataSet.landing_url()` and `landing_path()` are its landing, `/doi/<doi>/` or `/records/<public_id>/`; uvlhub's names for them, `get_uvlhub_doi()` and `get_uvlhub_doi_path()`, stay for one minor. `DataSet.deposition_id()` reads the record id through its provider. `DSMetrics` holds uvlhub 2.12's UVL metrics for its rows, and dataset reads none of them: uvl and factlabel give explore its facets.

## Authors and credits

`authors.AuthorValidator` checks the credit of every channel, the forms, API v1's upload, the import and a new version: plain names on one line, given and family names apart when they are known, an ORCID iD checked offline (its shape and check digit), and nobody twice. An ORCID linked to an account here makes the credit that account's. Whether orcid.org knows an iD is asked in the background, after the credit is saved (`DATASET_ORCID_CHECK_URL`), so an unreachable orcid.org never refuses a credit.

Crediting co-authors without an account takes the depositor's declaration (`authors_declared`), an account a published dataset credits is mailed, and anyone credited can ask from the dataset page to be taken off, corrected or credited. `dataset-credits-changed` says who each change of a credit added and took away.

## What the features on top fill

dataset requires none of the features stacked on it. It reaches them through the service locator and its providers, and opens slots they fill from their `hooks.py`.

| Slot | Filled by, in uvlhub |
|------|----------------------|
| `dataset.home.actions` | explore, its "Explore more datasets" link |
| `dataset.form.upload`, `dataset.form.scripts` | hubfile, its upload zone and bundle |
| `dataset.view.meta`, `dataset.view.workbench`, `dataset.view.scripts` | hubfile (the file tree and the workbench), rating |
| `dataset.view.actions` | citation's Cite, curation's request to withdraw |
| `dataset.files.nouns` | uvl, which calls a dataset's files models on a hub of UVL models |

The upload step asks only `window.SPLENT.dataset.uploads`, the upload contract the feature that draws the zone implements, so dataset never names it. `register_home_order` adds an order of the home section (rating's best rated), `fair_metadata.register_format` says what a file type is in the FAIR metadata, and `register_format_label` names the folders of the download menus.

| Signal | Sent when |
|--------|-----------|
| `dataset-published`, `dataset-updated`, `dataset-withdrawn`, `dataset-deleted` | The lifecycle moved |
| `dataset-submitted`, `dataset-submission-cancelled` | A dataset went to review, or was taken back |
| `dataset-viewed`, `dataset-downloaded` | Somebody read it, which statistics counts |
| `dataset-credits-changed` | A credit was added or taken away |

An account that goes is let go of in the same transaction, through auth's `user-deleting`: its published datasets refuse the deletion, and its drafts go with it.

## Parameters

A product decides them in its `[tool.splent.config]`, and the deployment the `deploy` ones in its `.env`. See [Feature settings](/foundations/feature-settings#typed-parameters).

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `DATASET_PUBLISHER_NAME` | str | `""` | derivation | Who publishes the datasets, in their metadata, mails and messages. Empty uses SITE_NAME. |
| `DATASET_CATALOG_URL` | url | `""` | derivation | Address of the catalog the metadata names. Empty uses the site's own. |
| `DATASET_QR_LOGO` | str | `""` | derivation | PNG, JPG, GIF or WebP image in the product's static folder drawn in the middle of the PNG and JPG QR codes. Empty draws none. Matches `[^/.][^:]*\.(png\|jpe?g\|gif\|webp)`. |
| `DATASET_LICENSE` | enum | `"CC-BY-4.0"` | derivation | License every dataset is published under, as an SPDX identifier. One of `CC-BY-4.0`, `CC-BY-SA-4.0`, `CC0-1.0`. |
| `DATASET_HOME_ORDER` | enum | `"newest"` | derivation | Datasets the home page puts first: the newest, those with the most items, or the best rated (rating). One of `newest`, `items`, `rating`. A node of the feature model (`uvl`). |
| `DATASET_PUBLICATION_PROVIDER` | str | `""` | derivation | Provider a publication goes through when the request names none (zenodo, local_publication). Empty: the only one installed. Matches `[a-z][a-z0-9_]{0,31}`. |
| `DATASET_PUBLISH_WAIT` | int | `100` | deploy | Seconds a request that publishes waits for the record before it answers that it is still under way. Under the worker's and the proxy's timeouts. From `0` to `3600`. |
| `DATASET_PUBLISH_MAX_IN_FLIGHT` | int | `3` | deploy | Publications of one account under way at once (429 past it). 0 for no limit. From `0` to `100`. |
| `DATASET_DEPOSIT_CONTENT` | enum | `"sources"` | derivation | What a deposit carries: the dataset's files, or also what is derived from them. One of `sources`, `sources_and_derived`. |
| `DATASET_PUBLISH_POLICY` | enum | `"open"` | derivation | Who publishes: any owner, an owner with a confirmed address, or that and a reviewer's approval for the accounts it does not trust (curated needs curation). One of `open`, `verified`, `curated`. A node of the feature model (`uvl`). |
| `DATASET_PUBLISH_PAUSED` | bool | `false` | deploy | Hold every publication (a cutover): the web sends it to review, API v1 answers 423 publication_paused. |
| `DATASET_PUBLISH_PAUSED_RETRY_AFTER` | int | `3600` | deploy | Seconds the Retry-After of a paused publication says. From `1` to `604800`. |
| `DATASET_ORCID_CHECK_URL` | url | `"https://pub.orcid.org/v3.0"` | deploy | orcid.org's public API, asked in the background whether a credited ORCID iD exists. Empty asks nothing. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:dataset publication-reconcile [OPTIONS]` | Settle the publications that did not end, and list what is left. |
| `splent feature:dataset purge DATASET_ID [OPTIONS]` | Take away the files of a withdrawn dataset, keeping its tombstone. |
| `splent feature:dataset withdraw DATASET_ID [OPTIONS]` | Withdraw a published dataset: its DOI answers with a tombstone. |

```bash
splent feature:dataset withdraw 42 --reason "Requested by its authors"
splent feature:dataset purge 42
splent feature:dataset publication-reconcile --dry-run
```

## See also

- [hubfile](/catalog/hubfile), where its files live.
- [curation](/catalog/curation), the reviewer of a curated hub, and [local_publication](/catalog/local-publication), a provider without Zenodo.
- [dataset_api](/catalog/dataset-api), its REST API since 0.11.0.
- The [README](https://git.splent.io/splent-io/splent_feature_dataset) for API v1, idempotency keys, transfers and the upload contract in full.
