---
layout: default
title: The OpenHubs line
parent: Feature catalog
permalink: /catalog/openhubs
nav_order: 1
---

# The OpenHubs line
{: .no_toc }

`openhubs_spl` is the product line of open research data hubs: a generic repository core (datasets, files, publication, discovery) with pluggable artifact types, of which UVL feature models are the first, and the identity, site and platform features every hub picks from. uvlhub is one product of it, `uvlhub_splent`.
{: .fs-4 .fw-300 }

| | |
|---|---|
| Model | `openhubs_spl.uvl`, in [`splent-io/splent_spl_openhubs`](https://git.splent.io/splent-io/splent_spl_openhubs) |
| Published | Version 9 on [UVLHub](https://www.uvlhub.io), DOI [10.5281/zenodo.23639256](https://doi.org/10.5281/zenodo.23639256) |
| Needs | splent_cli 1.40.0 or later, which reads [parameter nodes](#parameter-nodes) |
| Products | `uvlhub_splent`, uvlhub 3.0, and `filehub_splent`, a hub of files of any kind in progress (see [A second hub](/tutorials/second-hub)) |

```bash
splent spl:fetch openhubs_spl
splent product:create my_hub --spl openhubs_spl
```

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The tree

```
openhubs_spl
├── plataforma                 mandatory
│   ├── theme, settings, public            mandatory
│   ├── session                            mandatory, alternative: session_filesystem | session_redis
│   └── admin, mail, redis, nginx, elasticsearch, autodeploy, backup,
│       observability, audit, analytics, mailhog, phpmyadmin      optional
├── identidad                  mandatory
│   ├── auth                               mandatory
│   └── profile (academic_profile), signup, reset, confirmemail,
│       identities (or: orcid | github),
│       captcha (alternative: recaptcha | cloudflare | captcha_image),
│       apikeys                            optional
├── repositorio                mandatory
│   ├── dataset, hubfile                   mandatory
│   ├── publicacion                        mandatory, or: zenodo | local_publication
│   ├── tipo_artefacto                     mandatory, or: uvl (factlabel, generator)
│   └── curation, legacy_urls, apidocs, rating, explore, search,
│       statistics, citation               optional
└── sitio                      optional
    └── team, media, legal, about          optional
```

- **The core holds any file.** dataset and hubfile name no artifact type. The type is a feature of `tipo_artefacto` that registers itself in hubfile's [registry of file types](/catalog/hubfile#the-file-types-a-hub-takes), and `uvl` is the first. Version 9 still has `uvl` as the only child of `tipo_artefacto`, so a hub without UVL is not yet one of its configurations. explore and statistics name none either: uvl, factlabel and rating fill [their registries](/foundations/extensibility/refine-extend-or-compose#compose) when the product has them.
- **Publication is an interface.** `publicacion` is an or-group of dataset's [publication providers](/catalog/dataset#publishing-through-a-provider): `zenodo` deposits on Zenodo with a DOI, `local_publication` publishes on the hub under an identifier of its own. A product installs one or both.
- **The concrete parents** (`profile`, `identities`, `captcha`) are features with code of their own, which their children import.

## Parameter nodes
{: #parameter-nodes }

A node with a `param` attribute and no package stands for a value of a feature's parameter, one the feature marks `uvl = true` in its `[tool.splent.config_schema]`. `product:validate` selects it from the product's `[tool.splent.config]` before solving, so a constraint can hold a value to the feature it needs. See [In the feature model](/foundations/feature-settings#in-the-feature-model).

| Parameter | Nodes | What they ask |
|-----------|-------|---------------|
| `OBSERVABILITY_BACKEND` | `errors_glitchtip`, `errors_sentry`, `errors_email`, `errors_none` (alternative) | `errors_email => mail` |
| `OBSERVABILITY_ALERT_CHANNELS` | `alerts_email`, `alerts_matrix`, `alerts_telegram` (or) | `alerts_email => mail` |
| `CAPTCHA_PROTECTED_FORMS` | `captcha_on_signup`, `captcha_on_login`, `captcha_on_reset` (or) | `captcha_on_signup => signup`, `captcha_on_reset => reset` |
| `DATASET_HOME_ORDER` | `home_newest`, `home_most_items`, `home_most_rated` (alternative) | `home_most_rated => rating` |
| `DATASET_PUBLISH_POLICY` | `publish_open`, `publish_verified`, `publish_curated` (alternative) | `publish_curated => curation` |

A product that asks for the best rated datasets first without rating, or a curated hub without curation, does not validate.

## Constraints

Most constraints put a feature after the one it imports or extends, since the load order and the import check read the constraints alone. The children of the concrete parents repeat what the tree says for the same reason.

| Constraint | Why |
|------------|-----|
| `theme => settings`, `session_redis => redis`, `mailhog => mail` | The feature reads what the other one sets |
| `admin => auth`, `audit => auth`, `legacy_urls => auth`, `autodeploy => admin` | Their screens are for administrators |
| `dataset => auth`, `dataset => apikeys` | dataset carries the REST API, which takes tokens, until `dataset_api` splits it out. [dataset_api's patch](https://git.splent.io/splent-io/splent_feature_dataset_api/src/branch/main/docs/openhubs_spl.uvl.patch) replaces the second with `dataset_api => apikeys`, `auth` and `dataset`, and adds `dataset_api` to `repositorio`, optional |
| `hubfile => dataset`, `uvl => dataset`, `uvl => hubfile` | uvl extends hubfile's `Hubfile` and asks dataset who may read a model |
| `zenodo => dataset`, `local_publication => dataset`, `curation => dataset` | They implement dataset's interfaces (`DepositionProvider`, `PublicationReviewer`) |
| `explore => dataset`, `explore => hubfile`, `explore => elasticsearch`, `search => elasticsearch` | The index holds datasets and files, in Elasticsearch. [explore's patch](https://git.splent.io/splent-io/splent_feature_explore/src/branch/main/docs/openhubs_spl.uvl.patch) drops `explore => elasticsearch`: without it, explore answers from the database |
| `statistics => dataset`, `citation => dataset`, `rating => dataset` | They count, cite and rate datasets |
| `factlabel => hubfile`, `factlabel => dataset`, `team => media` | factlabel reads the models' files, team draws media's images |

## The product: uvlhub_splent

uvlhub 3.0 selects every platform feature, with its sessions on Redis and `mailhog` and `phpmyadmin` in its `features_dev` only; every identity feature, with `captcha_image` as its captcha; `zenodo` as its provider, `uvl` with `factlabel` and `generator`, and every optional repository feature but `search`; and `team` and `media` of the site. It decides these parameters:

| Parameter | uvlhub's value |
|-----------|----------------|
| `DATASET_HOME_ORDER` | `items`, the datasets with the most UVL models first |
| `DATASET_PUBLISH_POLICY` | `curated`, so it installs `curation` |
| `CAPTCHA_PROTECTED_FORMS` | `["signup"]`, with `captcha_image` |
| `OBSERVABILITY_BACKEND` | `glitchtip` |
| `OBSERVABILITY_ALERT_CHANNELS` | `["email", "matrix"]` |

Its `pyproject.toml` is the reference for the exact selection and pins, and [`product:validate`](/cli/product/validate) passes its six phases on it against version 9 of the model.

## Changing the model

The model is edited in its working copy, from a [detached workspace](/cli/product/deselect) or with an empty `SPLENT_APP=` for one command, checked against a product before it is published with [`product:validate --model`](/cli/product/validate#a-candidate-pyproject-or-model), and published as a new version through the marketplace with [`spl:publish`](/cli/spl/publish). Each feature that asks for a change of the line ships it as `docs/openhubs_spl.uvl.patch` in its repository. Products move to a new version with [`spl:pin`](/cli/spl/pin), and [`spl:outdated`](/cli/spl/outdated) lists those that have not.
