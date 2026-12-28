---
layout: default
title: Framework
parent: SPLENT overview
permalink: /overview/framework
nav_order: 4
---

# Framework
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The framework is the runtime. When a product starts, it calls `create_splent_app`, which builds one application from the product and its features. You do not run it by hand.

## What it does at boot

1. Loads the configuration in layers, from weakest to strongest, the framework's defaults, each feature's settings, the product's `config.py` and the environment.
2. Sets up the database, security headers, translations and the template engine.
3. Loads the features of the product's `pyproject.toml`, in the model's order. For each one it registers its routes, models, hooks, services and commands, and applies its refinements to the features it extends.
4. Sets up sessions, the keys, the background tasks and CSRF protection, and adds the health probes, `/healthz` and `/readyz`.

Each feature migrates its own tables in the shared database, in the same order.

The framework provides the registries that features fill, such as template hooks, the service locator, signals, assets, menus, the admin panel, readiness checks and the audit trail.

In development the app runs under a development server and reloads on changes. In production it runs under gunicorn inside the image.

## See also

- [Application initialization](/framework/application-initialization)
- [Feature loading](/framework/feature-loading)
- [Configuration](/framework/configuration)
