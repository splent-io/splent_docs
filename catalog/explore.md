---
layout: default
title: explore
parent: Feature catalog
permalink: /catalog/explore
feature: splent_feature_explore
---

# explore
{: .no_toc }

The hub's search: an Elasticsearch index with one document per dataset lineage and the files of the version it shows, or the same answer from the database on a hub without Elasticsearch, the explore page, the header search box and `/api/v1/search`. It names no artifact type and no vote. What a hub narrows and orders by comes from the features that know its files, through a registry of facets.

- **Package** [`splent-io/splent_feature_explore`](https://git.splent.io/splent-io/splent_feature_explore)
- **Requires** dataset 0.10.0 or later, hubfile
- **Works with** elasticsearch, rating
- **In the OpenHubs line** optional, in `repositorio`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## What the index holds

What anyone may read: the datasets dataset's access policy calls public, and their files. A draft is not indexed, and a withdrawn dataset leaves the index when dataset sends `dataset-withdrawn`. An anonymous dataset names no author.

A dataset is one document per lineage. Its versions collapse into the newest one anyone may read: the document holds that version's metadata, lists every public version, and is `dataset-<id of the first version>`. A version published, edited or withdrawn indexes its lineage again, so withdrawing the newest version shows the one before it. Up to 0.4.0 the index held a document per version: run `splent feature:explore reset` once after upgrading.

A document names its identifier whatever it is: `doi` holds a DOI and nothing else, `pid` and `pid_scheme` the identifier in any scheme (`doi`, or `local` for [local_publication](/catalog/local-publication)'s), and `identifier_label` what the pages call it, DOI or ID, which the result cards and the header search show. It holds the path of its landing, never an address: a dataset's `url` and the landing a file's `dataset_doi` names are built as the search answers, at the host it is asked at. An index filled by 0.5.0 answers the same until `splent feature:explore reindex` gives its documents `pid`, `pid_scheme` and `identifier_label`.

## Without Elasticsearch

elasticsearch is optional. explore asks for its service by name and imports nothing of it, so a product without it, or with `ELASTICSEARCH_ENABLED = false`, has no index, and the explore page, the header search box and `/api/v1/search` answer from the database with the same keys and values: each result is the document the index would hold.

- A dataset is found by the words of its title, its description, its tags and its authors, every word in one of them, and a file by its name.
- The publication type, the tags, the dates, the year and `only_with_authors` narrow the datasets and leave the files out, as the index does.
- The orders are explore's own: the newest, the oldest, and the best match, the datasets whose title holds every word first. The datasets come before the files.
- The facets' ranges and the orders a feature registers are values of the documents: the page offers none of them, and the API answers a 400 naming each one asked for.

Nothing is indexed then, and `reindex` and `reset` say there is no index. With Elasticsearch, an index nothing has created yet answers no result rather than an error.

## Facets
{: #facets }

The explore page and the API narrow by the publication type, the tags, the dates and the authors, and by facets: whole numbers the index keeps on each document, which the features that know the files register.

```python
from splent_io.splent_feature_explore.facets import register_facet

register_facet(
    "models", "Number of models", field="number_of_models",
    dataset_value=lambda dataset: ..., order=20,
)
```

A facet with a label is a range of the page, and the API takes its `<key>_min` and `<key>_max`. One without a label only adds its value to the hits. In uvlhub, uvl registers the number of UVL models of a dataset and the feature model of each file, factlabel the number of features, and rating the votes, as facets without a label that only the result cards read. The orders are a registry too, `register_sort`: explore has the best match, the newest and the oldest, and rating adds the most liked first.

## The search API

`/api/v1/search` checks what it is asked against a declared schema before asking the index, and answers a request that breaks it with a 400 that names each parameter.

```json
{"error": "invalid_request", "message": "The search request is not valid.",
 "fields": {"size": "Must be a whole number from 1 to 50."}}
```

`q` takes up to 200 characters, `size` 1 to 50 and `tags` up to ten. The answer is `{schema_version, results, total, page, size, facets, next}`, where `next` is where the following page starts, past the first 10000 results that pages reach.

The service is `SearchService`, registered under that name and, until the next minor, under `UvlhubSearchService`, its name up to 0.5.0.

## The catalog's search

explore declares the datasets as a source of the framework's search registry, so a product that also installs `search` gets them in its box, resolved against the database whenever a hit shows. Such a product sets `EXPLORE_HEADER_SEARCH = false`.

## On other pages

The explore entry of the `site` menu section, the header search box (`layout.header.menu`), and the "Explore more datasets" link of dataset's home section (`dataset.home.actions`).

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `EXPLORE_HEADER_SEARCH` | bool | `true` | derivation | Whether the header carries explore's search box. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:explore reindex` | Reindexes all datasets and hubfiles into the search index. |
| `splent feature:explore reset` | Deletes and recreates the search index, then reindexes all documents. |

## See also

- [statistics](/catalog/statistics), the other registry the features of a kind of hub fill.
- [Compose](/foundations/extensibility/refine-extend-or-compose#compose), how a feature fills a registry it does not depend on.
