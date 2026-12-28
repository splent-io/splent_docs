---
layout: default
title: Archetypes
parent: Feature anatomy
grand_parent: Foundations
permalink: /foundations/feature-anatomy/archetypes
nav_order: 1
---

# Feature archetypes
{: .no_toc }

There are four kinds of feature. [`feature:create`](/cli/feature/create) scaffolds the one you ask for with `--type`, and `full` when you do not say.

```bash
splent feature:create splent-io/splent_feature_mailer --type service
```

| Type | Use it for | Examples | Key files |
|------|------------|----------|-----------|
| **full** | A domain feature with its own table and UI | notes, shop | models, routes, services, repositories, hooks, templates, migrations, seeders |
| **light** | UI without tables of its own. It may show another feature's data | dashboard, landing | routes, hooks, templates |
| **config** | Configuring an external service. It may ship a compose file for it | cache, proxy | `config.py`, whose `inject_config()` puts environment variables into `app.config` |
| **service** | Backend logic without UI, such as sending mail, processing queues or calling APIs | mailer, indexer | services, config, commands, signals |
{: #overview }

[`feature:contract`](/cli/feature/contract) infers the archetype from the source and records it in the contract. Its own models or migrations make a feature `full`, routes alone make it `light`, implemented services make it `service`, and anything else is `config`.

[Directory structure](/foundations/feature-anatomy/directory-structure) shows the files.
