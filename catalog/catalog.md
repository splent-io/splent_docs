---
layout: default
title: Feature catalog
has_children: true
permalink: /catalog
nav_order: 7.5
---

# Feature catalog
{: .no_toc }

The features SPLENT publishes under `splent-io`. Each one is a repository on [git.splent.io](https://git.splent.io/splent-io), a package on PyPI and a card in [the marketplace](https://marketplace.splent.io), which shows its whole contract. [`feature:search`](/cli/feature/search) and [`feature:info`](/cli/feature/info) find them from the CLI, and [`feature:versions`](/cli/feature/versions) lists their releases.
{: .fs-4 .fw-300 }

This section groups them as [the OpenHubs line](/catalog/openhubs) does, the line of research data hubs that uvlhub is a product of, and gives a page to every feature whose design reaches past its own package: a registry other features fill, an interface providers implement, or a lifecycle other features ask about. The README of each feature, in its repository, is its full reference.

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Platform

What every hub runs on, whatever it holds.

| Feature | What it is |
|---------|------------|
| `theme`, `settings`, `public` | The public and admin shells with their design tokens, the key-value settings the panel edits, and the home page. Mandatory |
| `session_filesystem`, `session_redis` | Where the sessions are kept, one of the two |
| `admin` | The generic administration panel of every model |
| [`mail`](/catalog/mail) | Mail over SMTP for every other feature, with an outbox, retries and held mails |
| `redis`, `elasticsearch`, `nginx` | The servers: Redis with a database each for sessions, tasks and caches, a secured Elasticsearch, and the reverse proxy |
| `autodeploy` | Follows a registry image channel and redeploys the product, with a backup, a health check and a rollback |
| [`backup`](/catalog/backup) | Encrypted backups of the database and the files, off the host, with a restore drill |
| [`observability`](/catalog/observability) | Errors to GlitchTip, Sentry or mail, and alerts by mail, Matrix or Telegram |
| [`audit`](/catalog/audit) | The append-only audit trail the framework's `record_event` writes to |
| [`analytics`](/catalog/analytics) | Cookieless visit counts, Plausible or Matomo |
| `mailhog`, `phpmyadmin` | A mail trap and a database screen, for development only |

## Identity

Who signs in and how.

| Feature | What it is |
|---------|------------|
| [`auth`](/catalog/auth) | Accounts, sign-in, sessions, the password policy and My account. Mandatory |
| `profile`, `academic_profile` | The name of every account, and an affiliation on top |
| `signup`, `reset`, `confirmemail` | Sign-up, password reset, and the confirmation of an address |
| `identities`, `orcid`, `github` | The accounts of sign-in providers, and the two providers |
| [`captcha`](/catalog/captcha) | The captcha every form shares, with its providers `captcha_image`, `recaptcha` and `cloudflare` |
| [`apikeys`](/catalog/apikeys) | API tokens, the scopes features register, and their lifecycle |

## Repository

What a hub holds and publishes.

| Feature | What it is |
|---------|------------|
| [`dataset`](/catalog/dataset) | Datasets: their lifecycle, access policy, authors, versions and publication. Mandatory |
| [`dataset_api`](/catalog/dataset-api) | The REST API of the datasets and their files: scopes per kind of call, public reads, tokens limited to some datasets, versioned schemas |
| [`hubfile`](/catalog/hubfile) | The files of a dataset, stored by key, with upload sessions and a registry of file types. Mandatory |
| `zenodo`, [`local_publication`](/catalog/local-publication) | The publication providers: a DOI on Zenodo, or an identifier of the hub's own. One at least |
| [`uvl`](/catalog/uvl) | The UVL model as a file type, the artifact type of uvlhub, with `factlabel` and `generator` on top |
| [`curation`](/catalog/curation) | The review queue of a curated hub |
| [`legacy_urls`](/catalog/legacy-urls) | The addresses a hub used to answer, as redirects or gone answers |
| [`explore`](/catalog/explore) | The search page and API, over a registry of facets |
| `search` | Product-wide search over what the installed features declare searchable |
| [`statistics`](/catalog/statistics) | The dashboard, whose figures the features of a kind of hub fill in |
| [`citation`](/catalog/citation) | How a dataset is cited and described, in every format, and the hub's own Cite us |
| `rating`, `apidocs` | Votes on datasets, and the OpenAPI document of the product's routes |

## Site

The pages a hub may add about itself: `team`, `media`, `legal` and `about`.

---

## Retired features

A retired feature keeps its last release for the products that pin it, and gets no other one. See [Retiring a feature](/cli/feature/releasing#retiring-a-feature).

| Retired | Last release | Use instead |
|---------|--------------|-------------|
| `featuremodel` | 0.4.0 | [`uvl`](/catalog/uvl), which keeps its table and its migration revision, so a product moves over without migrating again |
| `flamapy` | 0.3.0 | [`uvl`](/catalog/uvl), which serves the same `/flamapy/to_*` routes |
| `auth_uvlhub`, `apikeys_uvlhub`, `profile_uvlhub`, `public_uvlhub`, `recaptcha_uvlhub`, `reset_uvlhub`, `signup_uvlhub`, `team_uvlhub` | never released | The base feature, with what only uvlhub wants in uvlhub's own templates and `[tool.splent.config]`. The image captcha is `captcha` with `captcha_image` |

A feature is named for what it does, never for a product, so [`feature:create`](/cli/feature/create#naming) and [`feature:refine`](/cli/feature/refine) refuse such a name and [`product:validate`](/cli/product/validate) warns about one a product still has.
