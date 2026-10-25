---
layout: default
title: curation
parent: Feature catalog
permalink: /catalog/curation
feature: splent_feature_curation
---

# curation
{: .no_toc }

The review queue of a hub: what a curator looks at before the hub acts on it. It is the reviewer of dataset's publication policy, so a hub whose `DATASET_PUBLISH_POLICY` is `curated` installs it, or does not start.

- **Package** [`splent-io/splent_feature_curation`](https://git.splent.io/splent-io/splent_feature_curation)
- **Requires** auth, dataset 0.8.0 or later
- **Works with** mail
- **In the OpenHubs line** optional, in `repositorio`. `publish_curated => curation`

## What it reviews

- **Publications.** On a curated hub, an account curation does not trust sends its dataset to review instead of publishing it. It waits, `submitted`, and nothing reaches the provider until a curator approves it; then it is published in the background through the provider its owner chose. A rejection takes it back to a draft, and its owner can take it back from review too. While it waits nobody changes it, so what is approved is what is published.
- **Withdrawals.** The owner of a published dataset asks for it to be withdrawn from its page (dataset's `dataset.view.actions` slot), saying why. A curator withdraws it, and its DOI answers with a tombstone that says why, 451 for a legal reason, or rejects the request.
- **The queue**, under Administration in the panel, for the roles in `CURATION_REVIEWER_ROLES`, with the count of what waits on its menu entry. Every decision carries a note, which the owner is mailed, and the reviewers are mailed when something new waits.

curation implements dataset's `PublicationReviewer` and registers itself with `register_publication_reviewer`. It changes datasets only through dataset's services, and keeps the requests and who decided them in its own table, `curation_request`.

## Who is trusted

| `CURATION_TRUSTED_ACCOUNTS` | Publishes without review |
|-----------------------------|--------------------------|
| `none` | No account: every publication is reviewed |
| `published` | An account with a dataset published on the hub |
| `carried_over` | An account carried over from an older site with a dataset published |

Whatever the value, a curator is trusted, and an account one of whose datasets was withdrawn as spam or malware is not. A trusted account still confirms its address first, as `verified` asks.

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `CURATION_TRUSTED_ACCOUNTS` | enum | `"published"` | derivation | Which accounts publish without review on a curated hub: none, those with a published dataset, or those carried over from an older site with one. One of `none`, `published`, `carried_over`. |
| `CURATION_REVIEWER_ROLES` | list | `["admin"]` | derivation | Roles of the accounts that review publications and withdrawals. Items among `admin`, `staff`. |
| `CURATION_NOTIFY_REVIEWERS` | bool | `true` | derivation | Whether the reviewers are mailed when something new waits for them. |

## See also

- [dataset](/catalog/dataset#who-publishes), the policy it reviews for.
