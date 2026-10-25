---
layout: default
title: local_publication
parent: Feature catalog
permalink: /catalog/local-publication
feature: splent_feature_local_publication
---

# local_publication
{: .no_toc }

Publishing a hub's datasets on the hub itself, for a hub without Zenodo. It is a publication provider of dataset, a [`DepositionProvider`](/catalog/dataset#publishing-through-a-provider) next to zenodo, and owns no table and no route: what it publishes are dataset's rows, at dataset's addresses.

- **Package** [`splent-io/splent_feature_local_publication`](https://git.splent.io/splent-io/splent_feature_local_publication)
- **Requires** dataset 0.10.0 or later
- **In the OpenHubs line** in the or-group `publicacion` of `repositorio`, with zenodo

## What a publication gives a dataset

- **An identifier of the hub's own**, `pid_scheme = "local"`: the dataset's public id, the ULID it has had since it was made, 26 characters of Crockford's base 32 that name neither the dataset nor its owner. It is no DOI and never looks like one, since a DOI with a prefix nobody registered would be a false one.
- **Its landing at dataset's `/records/<public_id>/`**, which answers what `/doi/<doi>/` answers: the page, the FAIR metadata by content negotiation and the tombstone of a withdrawn dataset. The metadata names the landing as the identifier's address, never doi.org, and the pages call it an ID.
- **Its files where hubfile keeps them**, with their pages and raw addresses under the landing (`/records/<public_id>/files/<name>`). Nothing is deposited anywhere.

API v1's publish answers it with `doi` null and the identifier in `pid`, `pid_scheme` and `landing_url`. A metadata change needs no sync, since the landing reads the dataset as it is.

0.1.0 minted an identifier of its own and answered `/records/<pid>/` itself, a rule dataset declares too, which the contract check counted as a collision. Since 0.2.0 the identifier is the public id and the landing is dataset's alone.

## With zenodo too

A product that installs both publishes each dataset through one of them: the one the publication asks for, else dataset's `DATASET_PUBLICATION_PROVIDER`, else the only one installed. A dataset keeps the provider it was published through, its new versions included.
