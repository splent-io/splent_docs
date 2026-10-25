---
layout: default
title: What's new
permalink: /whats-new
nav_order: 12
---

# What's new
{: .no_toc }

What changed in the framework and the CLI, newest first, with the page that explains each change. The releases themselves are tagged on [git.splent.io](https://git.splent.io/splent-io) and published on PyPI. A product takes a release by pinning it under `[tool.splent.runtime]`, which [`product:build`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) writes.
{: .fs-4 .fw-300 }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## splent_framework

### 1.27

- **Another feature's menu entry, current on a feature's screens.** `register_menu_match(key, prefix)` makes an entry a feature does not own light up for its screens, whichever loads first. See [The current entry](/framework/menus-and-shells#the-current-entry).
- **A list without choices in the feature model.** `uvl = true` applies to a `list` without `choices`, whose node is selected when the list is not empty. See [In the feature model](/foundations/feature-settings#in-the-feature-model).
- **A model of a feature the app does not load cannot break every query.** One that fails to configure is left out of the mappers, with a warning that names the feature, instead of failing every later query of the run. See [A model of a feature the app does not load](/framework/database#a-model-of-a-feature-the-app-does-not-load).

### 1.26

- **A key per purpose.** With `SPLENT_DERIVED_KEYS` on, sessions, CSRF tokens, one-time tokens and signed URLs each sign with a key derived from `SECRET_KEY`, and `purpose_key` and `serializer` give a feature its own. Off by default, since turning it on ends every session. See [Keys per purpose](/framework/configuration#keys-per-purpose).

### 1.25

- **The audit API.** `record_event` writes an audit trail any feature fills without depending on its store, which a feature registers with `register_audit_recorder` ([audit](/catalog/audit) is one). See [Audit and reports](/framework/audit-and-reports).
- **Degraded services and the request id.** `report_degraded` tells the operator a service a feature depends on failed, and `request_id` names the request in every report.
- **Readiness listeners.** `register_readiness_listener` learns which check failed after every `/readyz`.

### 1.24

- **`MARIADB_PORT`** is honoured by the database URI of every config class, `3306` by default. See [Environment variables](/framework/configuration#environment-variables).

### 1.23

- **`has_role` in every template**, for a link only some roles should see. See [Access control](/framework/access-control).
- **`param()` reads a runtime value** whichever settings API stored it. See [Feature settings](/foundations/feature-settings#reading-a-parameter).
- **Protected files are denied by default** when the object asked about does not say whether it is public. See [Protected files](/framework/access-control#protected-files).
- **Tests start on an empty test database**, and a test app keeps its files in a store of its own, never the product's. See [Fixtures](/foundations/feature-testing/fixtures).

### 1.22

- **Typed parameters.** A feature declares the type, limits and bind of each key in `[tool.splent.config_schema]`, resolved at boot with a start that refuses a wrong value. See [Typed parameters](/foundations/feature-settings#typed-parameters).

### 1.21

- **A stronger layer wins.** A feature's default no longer replaces what the product's `config.py` chose, and the trace marks as drift the environment that overrules the product. See [Configuration hierarchy](/framework/configuration#configuration-hierarchy).
- **Background tasks.** `@task` and `enqueue`, run in the caller, a thread pool or an rq worker as `TASKS_MODE` says. See [Background tasks](/framework/tasks).
- **Health probes.** `/healthz` and `/readyz`, outside every feature's hooks, with checks a feature registers. See [Health probes](/framework/application-initialization#health-probes).
- **SameSite from the environment.** `SESSION_COOKIE_SAMESITE` and `SESSION_COOKIE_SECURE`, with a warning at start for a `SameSite=None` cookie that may go out without `Secure`. See [SameSite](/framework/configuration#samesite).
- **The `site` menu section**, for everyone and without a heading, and entries that open in a new tab. See [Menus and shells](/framework/menus-and-shells).

---

## splent_cli

### 1.45

- **`spl:publish` with a product selected**, which it leaves selected, and a spent publishing quota named as one instead of as sign-in throttling. See [`spl:publish`](/cli/spl/publish#publishing-quotas).
- **What runs is what is reported.** An editable install reports its checkout's version, so `check:env`, `version` and the neutral app's version floors agree, and `release:framework` and `release:cli` refresh pip's record in the running containers. See [`release:framework`](/cli/release/framework).
- **The deploy artifacts follow the pins.** `feature:attach`, `feature:upgrade`, `product:resolve` and the other commands that change the pins write `deploy/`, `splent.contracts.json` and `docker/spl/` again, and the bundle names the forge the same on every machine, so the product's CI agrees without `SPLENT_FORGE_HOST` by hand. See [After a pin changes](/cli/product/build#after-a-pin-changes).
- **`product:validate --model`** checks a candidate model of the line, `--pyproject` a candidate pyproject in every phase, and an unsatisfiable selection names the rule it breaks. See [A candidate pyproject or model](/cli/product/validate#a-candidate-pyproject-or-model).
- **`product:derive --dev --skip-validate`** derives a product that needs a change of its line before the model is published. See [Deriving past a failed pre-flight](/cli/product/derive#deriving-past-a-failed-pre-flight).
- **`feature:contract`**: an import inside a tolerant `try:` is optional, a class handed to `register_<kind>_provider` is a provided service, comments inside the contract survive `--write`, and `--inject-config`/`--no-inject-config` answer what it used to ask without a terminal. See [`feature:contract`](/cli/feature/contract).
- **The neutral app** holds the features a feature's tests import by name and those `[tool.splent.test] features` lists. See [The neutral app](/cli/feature/test#the-neutral-app).
- **Nothing of root's in the working copies.** The CLI's container and the product's web container reap their children (`init: true`), the dev server and webpack run as the workspace's owner, the CLI runs its execs into the product as that user, and a release gives back what root left in the package. See [Startup scripts](/cli/product/create#startup-scripts) and [`make docker-up`](/cli/manage/docker-up).
- **The dev reloader** restarts the app on its code only, not on a zip it wrote, bytecode or another agent's edit to the CLI.
- **The scaffold's `base_template.html`** draws the menu registry and loads no font from Google. See [`product:create`](/cli/product/create#error-pages).
- **Smaller fixes.** `feature:attach` keeps a re-pinned entry in its place in the list; `product:routes`, `product:config`, `product:signals` and `product:console` run in the product's container where the app builds; a feature with migrations is `full`; the top-level copies of `env:set forge` and `env:set pypi` are gone.

### 1.44

- **Another product for one command.** `SPLENT_APP=<product> splent <command>` works on another product without changing the selection, and `product:create --no-select` creates a product while another one is selected. See [Another product for one command](/cli/product/select#another-product-for-one-command).

### 1.43

- **A feature's tag carries its frontend bundle**, built in production mode and committed by the release. See [`feature:release`](/cli/feature/release).
- **The CI test job** starts, fetches the line's model, and a push to `main` never cancels it. See [Continuous delivery](/foundations/continuous-delivery#continuous-integration).
- **`feature:compile`** runs webpack in the web container as the workspace's owner.

### 1.42

- **A product's own commands**, `splent product:<name>`, from `cli_commands` in its `commands.py`. See [`product:commands`](/cli/product/commands).
- **`[tool.splent.test] env`** hands a product's own tests the variables it declares. See [`product:test`](/cli/product/test).

### 1.41

- **`product:params`** shows each parameter of the product's features, its value and the layer that decided it. See [`product:params`](/cli/product/params).
- **`SPLENT_MIGRATE_ON_START`** and `db:status --check`, for a deploy agent that migrates in a step of its own. See [Startup script integration](/framework/database#startup-script-integration).
- **The web healthcheck asks `/readyz`**, and so does `product:deploy`'s wait.
- **The neutral app installs what the product's image lacks**, in a throwaway environment, for the run only. Tests run as the workspace's owner, not root.

### 1.40

- **Parameter nodes.** A parameter a feature marks `uvl = true` selects its node in the feature model (`param` and `value` attributes), so a constraint holds a value to the feature it needs. See [In the feature model](/foundations/feature-settings#in-the-feature-model).

### 1.39

- **`product:validate` checks the parameters**, a sixth phase, against the features' schemas. See [`product:validate`](/cli/product/validate#phase-6-parameters).
- **A breaking change of a schema needs a major version** at `feature:release`. See [Parameters](/cli/feature/release#parameters).
- `product:config` masks the secrets a schema declares and lists drift.

### 1.38

- **A feature's tests run in a neutral app** when the selected product does not declare it, and the release gate runs there too. See [The neutral app](/cli/feature/test#the-neutral-app).

### 1.37

- **`product:test` runs the product's own tests** after its features', locally and in the CI test job.
- **`product:validate` checks the menu keys**, a fifth phase, and **`check:vendor`** finds Keenthemes code in a product and its features. See [`check:vendor`](/cli/check/vendor).
- **The start migrates once**, under a lock of the database, and never seeds production. See [`db:upgrade`](/cli/database/upgrade#two-replicas-at-once).
- **`clear:uploads` empties the protected uploads** where the app reads them, and asks first. See [`clear:uploads`](/cli/clear/uploads).
- **`feature:create` writes a JavaScript bundle only with `--js`**. See [With `--js`](/cli/feature/create#with---js).

---

## The catalog

- **New features**: [uvl](/catalog/uvl), [curation](/catalog/curation), [observability](/catalog/observability), [audit](/catalog/audit), [analytics](/catalog/analytics), [citation](/catalog/citation), [legacy_urls](/catalog/legacy-urls), [backup](/catalog/backup), [local_publication](/catalog/local-publication), and [captcha](/catalog/captcha) as the concrete parent of `captcha_image`, `recaptcha` and `cloudflare`.
- **Retired**: featuremodel and flamapy, merged into uvl, and the `*_uvlhub` refinements, which never had a release. See [Retired features](/catalog#retired-features).
- **[The OpenHubs line](/catalog/openhubs)** is at version 9, DOI 10.5281/zenodo.23639256, with parameter nodes for the captcha's forms, the home order, the publication policy and observability's backend and channels.
