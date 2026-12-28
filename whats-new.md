---
layout: default
title: What's new
permalink: /whats-new
nav_order: 12
---

# What's new
{: .no_toc }

What changed in the framework and the CLI, newest first, with the page that explains each change. Releases are tagged on [git.splent.io](https://git.splent.io/splent-io) and published on PyPI. Your product takes a release by pinning it under `[tool.splent.runtime]`, which [`product:build`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) writes.

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## splent_framework

### 1.38

- **The app reads the product's `[tool.splent.config]` itself when it starts.** A key no variable sets goes into its environment, so a deployment whose `.env` predates a key the product added still runs on the product's value. A variable that is set still wins. See [Setting a value in your product](/framework/configuration#product-configuration).
- **`TIMEZONE` defaults to `UTC`**, no longer `Europe/Madrid`. A product that relied on that default names its zone in `[tool.splent.config]`, for example `TIMEZONE = "Europe/Madrid"`, and the step above carries it to every deployment. See [Site](/framework/site).

### 1.37

- **The scheduled jobs run on the product's time zone.** `SCHEDULE_TIMEZONE` names it, else the site's `TIMEZONE`. Where daylight saving skips or repeats a time, a job at that fixed time runs once. See [On which clock](/framework/schedule#on-which-clock).

### 1.36

- **1.36.1: the readiness probe starts the scheduler too**, so a site nobody visits still runs its jobs: the container's healthcheck asks every 30 seconds.
- **Scheduled jobs.** A feature declares its periodic commands in `[tool.splent.schedule]` and the product's own app runs them: no crontab on the host. The product moves a job, changes its timeout or turns it off under the same table. One server process leads, by a lock in Redis or in a file; a failed or stopped run is reported as degraded. `SPLENT_SCHEDULER` turns it on or off, and it is on in production only. See [Scheduled jobs](/framework/schedule).

### 1.34

- **Cheap password hashes in tests.** The framework's fixtures make werkzeug hash with `pbkdf2:sha256:1` in the test process. See [Fixtures](/foundations/feature-testing/fixtures#framework-fixtures).
- **`MARIADB_TEST_HOSTNAME`**, a database server for the tests alone. See [Test environment](/foundations/feature-testing/environment#environment-variables).
- **`SPLENT_APP_DIR`**, the folder of the workspace the product is checked out in, when it is not called like the product. See [Environment variables](/framework/configuration#environment-variables).

### 1.33

- **`/version`** names the product and the release it is running. See [Which release is running](/framework/application-initialization#version).

### 1.30

- **Storage per feature.** Each feature keeps its files in a folder of its own. See [Storage](/framework/storage).
- **HTTP APIs.** problem+json errors, cursor pages, ETag and deprecation headers, and `accepted()` for work that runs later. See [HTTP APIs](/framework/http-apis).
- **Background tasks** report their progress, and `run_isolated` runs heavy work in a child process with a time and memory limit. See [Background tasks](/framework/tasks).
- **A shared rate limit** for every feature, and `form_guard` for public forms. See [Rate limits and forms](/framework/rate-limits-and-forms).
- **Safe fetching** of an address someone else chose, with a total time limit. See [Fetching URLs](/framework/fetch).
- **Search** fields, facets and sorts one feature adds to another's. See [Search](/framework/search).
- **Content helpers** such as `unique_slug`, `summary()`, `page_of()` and `pager()`, and a sitemap built from what features register. See [Content helpers](/framework/content).
- **The site's own address and time zone**, with `site_root()`, `absolute_url()`, `site_name()` and `local_now()`. See [The site](/framework/site).
- **`feature_cache`**, the product's Redis or each process's memory. See [Cache](/framework/cache).
- **Every template escapes**, and `| safe` trusts only markup. See [Template system](/framework/template-system).
- **Icons, empty states and page behaviours** (`icon()`, `empty_state`, `data-confirm`, `data-copy`, `data-reveal`) on every shell.
- **`optional_module` and `optional_attr`**, for a feature the product may not have.

### 1.29

- **An editable product's version is its checkout's.** See [The product's version](/framework/configuration#the-products-version).
- **The framework names what a feature does, not which feature does it**, for sessions and task queues. See [Framework defaults](/framework/configuration#framework-defaults).

### 1.28

- **A feature's bundle, drawn from its manifest**, with `feature_script` and `feature_style`. See [A feature's bundle](/cli/feature/assets#a-features-bundle).
- **`register_asset` takes `scope`, `type` and `integrity`.** See [`register_asset`](/cli/feature/assets#register_asset).
- **A Content-Security-Policy per page**, from the features the page drew. See [Content-Security-Policy per page](/framework/configuration#content-security-policy-per-page).

### 1.27

- **`register_menu_match`** lights another feature's menu entry on your screens. See [The current entry](/framework/menus-and-shells#the-current-entry).
- **A `list` without choices** can select a node of the feature model. See [Letting a value select features](/foundations/feature-settings#in-the-feature-model).
- **A model of a feature the app does not load** cannot break every query. See [Database](/framework/database#a-model-of-a-feature-the-app-does-not-load).

### 1.26

- **A key per purpose** with `SPLENT_DERIVED_KEYS`. See [Keys per purpose](/framework/configuration#keys-per-purpose).

### 1.25

- **The audit API**, `record_event` and `register_audit_recorder`. See [Audit and reports](/framework/audit-and-reports).
- **`report_degraded`, `request_id`** and readiness listeners.

### 1.24

- **`MARIADB_PORT`** in every config class. See [Environment variables](/framework/configuration#environment-variables).

### 1.23

- **`has_role`** in every template. See [Access control](/framework/access-control).
- **`param()` reads a runtime value** whichever API stored it. See [Reading a parameter](/foundations/feature-settings#reading-a-parameter).
- **Protected files are denied by default.** See [Protected files](/framework/access-control#protected-files).
- **Tests start on an empty database** and keep their files apart. See [Fixtures](/foundations/feature-testing/fixtures).

### 1.22

- **Typed parameters** in `[tool.splent.config_schema]`. See [Typing a setting](/foundations/feature-settings#typed-parameters).

### 1.21

- **A stronger configuration layer wins.** See [Configuration](/framework/configuration#configuration-hierarchy).
- **Background tasks**, `@task` and `enqueue`. See [Background tasks](/framework/tasks).
- **Health probes**, `/healthz` and `/readyz`. See [Health probes](/framework/application-initialization#health-probes).
- **SameSite from the environment.** See [SameSite](/framework/configuration#samesite).
- **The `site` menu section.** See [Menus and shells](/framework/menus-and-shells).

---

## splent_cli

### 1.76

**One name for each command.** Every command went through a review, and the ones that did the same as another, or sat in the wrong group, are gone. The old names do not work any more.

| Before | Now |
|--------|-----|
| `spl:compare` | [`product:compare`](/cli/product/compare) |
| `export:puml` | [`product:diagram`](/cli/product/diagram) |
| `tokens:setup` | [`env:tokens`](/cli/env/tokens) |
| `locust`, `locust:stop` | [`product:locust`](/cli/product/locust), `product:locust --stop` |
| `product:auto-require` | [`product:missing --add`](/cli/product/missing#add) |
| `cache:orphans` | [`cache:prune --dry-run`](/cli/cache/prune#dry-run) |
| `feature:delete <name> <version>` | [`cache:clear --feature <name>@<version>`](/cli/cache/clear), which now says who uses it |
| `env:show` | [`env:list`](/cli/env/list), which now shows both values when they differ |
| `check:deps` | [`product:validate --only deps`](/cli/product/validate#phase-3-dependencies) |
| `feature:search` | [`marketplace:search`](/cli/marketplace/search) |
| `coverage`, `selenium` | [`feature:test --cov`](/cli/feature/test#measuring-coverage) and [`feature:test --e2e`](/cli/testing/selenium) |
| `check:github`, `feature:frontend:init`, `feature:hook:add`, `feature:hook:remove`, `product:frontend:audit` | `check:forge`, `feature:frontend-init`, `feature:hook-add`, `feature:hook-remove`, `product:frontend-audit` |

### 1.75

- **`product:test-matrix` is now [`spl:test`](/cli/spl/test)**, because it tests a line and not a product. The old name is gone. The options and the result are the same. The logs are in `.splent_cache/spl_test/`.

### 1.74

- **`product:test-matrix --strategy random` is now uniform**, every product as likely as any other, with flamapy's sampling. It says what part of the line fails and with what margin, and `--failing 5` works out how many products to test. With the same `--seed`, the sample is not the one 1.73 gave. See [What part of the line fails](/cli/spl/test#random).
- **The number of products `product:test-matrix` shows** no longer counts the same product twice when the model has nodes without a package or parameters.

### 1.73

- **[`product:test-matrix`](/cli/spl/test)** tests a line instead of a product. It picks a few products in which every pair of features appears, runs their tests and says which feature a failure depends on. See [Testing a whole product line](/foundations/testing-a-line), from scratch.
- **[`feature:impact --products`](/cli/feature/impact#across-products)** says which products a version of a feature would break, before you release it.
- **The configurator gives you the product**, as a zip that starts with Docker alone, without the CLI or a terminal. See [The product you download](/marketplace/configurator#download).

### 1.72

- **A push that only changes a product's `README.md` no longer runs its tests** (1.72.1). `splent product:sync-template --ci` brings the change to a product you already have. See [Continuous delivery](/foundations/continuous-delivery).
- **[`marketplace:index`](/cli/marketplace/index) lists the products too**, each with its line, its features and the `README.md` of its repository, which is the page the marketplace shows. Those of the organisations are found on their own, and `--product` adds one from elsewhere. See [Trying a product](/marketplace/browsing#products).
- **A new product's `README.md`** says how to try it on your computer and how to put it in production, step by step.
- **`make preflight` no longer suggests deleting `~/.gitconfig`**, only removing it when it is an empty directory.

### 1.71

- **1.71.1:** `schedule:list` shows the last run of each job on the same clock as its next run, the product's time zone, instead of the container's.
- **`schedule:list` says which clock the times are on**, and [`product:validate`](/cli/product/validate#phase-6-parameters) refuses a `SCHEDULE_TIMEZONE` the system does not know. See [On which clock](/framework/schedule#on-which-clock).

### 1.70

- **1.70.1:** with a framework older than 1.36.0, the `schedule:*` commands name the version the jobs need instead of failing with a traceback.
- **`schedule:list` and `schedule:run`** show the product's [scheduled jobs](/framework/schedule) with their next and last runs, and run one now. `schedule:list --check` is for a monitor. See [Scheduled jobs](/cli/schedule).
- **Jobs carried and checked.** [`product:build`](/cli/product/build) writes each feature's `[tool.splent.schedule]` into `splent.contracts.json`. [`feature:contract`](/cli/feature/contract) and `feature:release` refuse a job that cannot run, and [`product:validate`](/cli/product/validate#phase-6-parameters) checks the jobs and the product's decisions in its parameters phase.

### 1.69.3

- **`feature:test --cov` and `product:test --cov`** measure how much of each feature's code the tests run, and print it per feature with the total. The HTML and JSON reports stay in `.splent_cache/coverage/<product>/`. See [Measuring coverage](/cli/feature/test#measuring-coverage).

### 1.69.2

- **`product:up --dev` merges a stale `docker/.env` again.** When a value of the product's `[tool.splent.config]` changed after the last merge, the stack started with the old one. See [Before you start](/cli/product/up#before-you-start).
- **`product:release --skip-ui-audit`** leaves out the UI audit and nothing else. Before, `--skip-checks` was the only way past a failing audit, and it skipped lint and every test too. See [Releasing in an emergency](/cli/product/release#releasing-in-an-emergency).

### 1.69.1

- **The image is named after the product's repository on the forge, whatever the clone calls `origin`.** A checkout that kept, as `origin`, the fork it was cloned from, with the forge's repository under another remote, wrote `deploy/` with the image under the fork's owner, which the registry does not have. See [`product:build`](/cli/product/build#what-it-writes).
- **`product:release` refuses an `origin` off the forge** when another remote is on it, and prints the `git remote set-url` that points `origin` at the forge's repository. See [Errors](/cli/product/release#errors).

### 1.69

- **A checkout whose repository the forge deleted is `gone`, not `failed`.** `workspace:sync` and `feature:pull` ask the forge when a fetch fails, name each such folder and say what to do with it, and do not end in error for it. See [A repository the forge no longer has](/cli/workspace/sync#gone).
- **A host that refuses the SSH key is said once.** The rest of the run clones over HTTPS without asking SSH again, instead of one warning and one SSH attempt per repository. See [How it connects](/cli/feature/clone#how-it-connects).

### 1.68

- **Releases say which images are not reproducible.** `feature:release` and `product:release` warn, before they change anything, about each image run by a tag or `latest` instead of a digest, and name the feature it comes from. See [An image by a tag](/cli/feature/release#floating-images).
- **`check:images`** lists the images a product would deploy by a tag, and the validate workflow runs it. Bring the step to an existing product with `product:sync-template --ci`. See [`check:images`](/cli/check/images).

### 1.66

- **The test job installs features whose dependencies the overrides lift.** It installs uv, which applies `docker/requirements.overrides`. Without uv the install fell back to pip, which cannot. Bring it to an existing product with `product:sync-template --ci`.
- **Another image for a server the CI already runs.** Declare `image` under `[tool.splent.ci.services.<service>]` and the rest stays. See [Giving the tests the servers they need](/foundations/continuous-delivery#the-servers-the-features-need).

### 1.65

- **The validate workflow of a product whose default branch is not `main`.** Set `branch` under `[tool.splent.ci]` and run `product:sync-template --ci`. See [Continuous integration](/cli/product/create#continuous-integration).
- **The validate workflow checks out the tags**, so the deploy artifacts it compares name the image a release published, as on your machine, instead of building one. Bring it to an existing product with `product:sync-template --ci`.
- **The deploy files of a product in a folder of another name name the product.** `product:build` writes its name, never its folder, in `deploy/` and the README it generates, so the bundle a server runs matches the one the CI generates.

### 1.64

- **`spl:add-feature` takes a feature like every other command**, as `reports`, `splent_feature_reports` or `acme/splent_feature_reports`, reads its code wherever the workspace or the cache holds it, and `--yes` skips the question. See [`spl:add-feature`](/cli/spl/add-feature).
- **A product line's working copy may have any folder name.** Its `metadata.toml` says which line it is. See [Where a model lives](/cli/spl#where-a-model-lives).
- **What a folder is comes from what it holds**, never from its name. A feature is one by its `[tool.splent.contract]`, a product by its `[tool.splent]` features, a product line by its `metadata.toml`. See [What each folder is](/cli/workspace#what-each-folder-is).
- **A product in a folder of another name.** `SPLENT_APP` is the product's name and `SPLENT_APP_DIR` its folder; `product:select` takes either and writes both. Containers, images and Compose projects get a name Docker takes. See [A product in a folder of another name](/cli/workspace#product-folder).
- **`workspace:status`** shows the products, features and product lines of the workspace, and which products use each feature, editable or pinned. See [`workspace:status`](/cli/workspace/status).
- **A pinned feature is tested at the version the product pins**, even when the workspace holds a working copy of it. `--with` names a working copy to test, found by what it holds. See [Which copy is tested](/cli/feature/test#which-copy-is-tested).
- **`product:ui-audit` uses several browsers at once**, as many as the grid's Chrome node offers, which a new product's development compose sets from this machine (`SPLENT_BROWSER_SESSIONS`). It measures each page once less, and the report reads as before. `--sessions` uses fewer. See [Several browsers at once](/cli/product/ui-audit#sessions).
- **`product:test-profile`** runs the product's tests and shows where their time goes, per feature, test and fixture, and how much is password hashing, sleeping, the network or the database, with what to do about each. See [`product:test-profile`](/cli/product/test-profile).
- **The tests' own database server.** A new product's development compose has `<product>_db_test`, in memory and without durable commits, and the tests use it through `MARIADB_TEST_HOSTNAME`. See [Test environment](/foundations/feature-testing/environment#environment-variables).
- **`product:upgrade`** upgrades a product's features and keeps only what the running product passes with: it installs, migrates, validates and runs the tests for the whole plan, then for one upgrade at a time when the plan fails, and brings the product back when nothing passes. See [`product:upgrade`](/cli/product/upgrade).
- **`feature:upgrade` takes tags PyPI does not serve**, checking them through their dependencies, keeps the version requirements of every contract, and validates the planned product in every phase before it changes anything. `--pypi-only` plans from PyPI alone. See [`feature:upgrade`](/cli/feature/upgrade).
- **`workspace:sync`** brings the whole workspace up to date: it fast-forwards every checkout, the framework and the CLI included, and clones the features, product lines and products of the marketplace the workspace lacks. What it cannot update safely it leaves alone and reports. See [`workspace:sync`](/cli/workspace/sync).
- **`feature:pull` updates like `workspace:sync`.** A feature with uncommitted changes or local commits is skipped and reported instead of failing, no product needs to be selected, and `--dry-run` shows what is behind. See [`feature:pull`](/cli/feature/pull).
- **`feature:create` and `product:create` give what they create to the owner of the workspace**, not to uid 1000. A host user with another uid can edit the new feature, and git trusts its repository. See [The git repository](/cli/feature/create#the-git-repository).
- **`product:drift --check`** exits 1 when a SPLENT-owned file drifted, so a CI job can stop on it. See [Failing a CI job on drift](/cli/product/drift#failing-a-ci-job-on-drift).
- **A failing product workflow opens an issue.** `splent-validate.yml` and `splent-upgrade.yml` end with an `alert` job that opens an issue on the product's repository while the workflow fails on `main` and closes it when it passes again. Bring it to an existing product with `product:sync-template --ci`. See [When a workflow fails](/foundations/continuous-delivery#when-a-workflow-fails).

### 1.63

- **`feature:release` lists the feature in the marketplace** when you are signed in, and `marketplace:index` reads those listings. No pull request to the index. See [Listing in the marketplace](/cli/feature/release#listing-in-the-marketplace).

### 1.54

- **`product:ui-audit`** opens every page in a real browser, at five widths and in both themes, and fails on what leaves the screen, is cut off or covered, text too faint to read and pictures that fade away. `product:test` runs it when the product asks. See [`product:ui-audit`](/cli/product/ui-audit).
- **A command's name has one colon.** `feature:hook-add`, `feature:hook-remove`, `feature:frontend-init` and `product:frontend-audit` replace the names with two, which keep working.

### 1.50

- **SQL and XSS sinks.** A command reads a feature's sources for them, `product:validate` checks them in an eighth phase, and `feature:release` refuses a feature that has one.
- **The product's storage** in one volume, migrated at start.
- **`feature:contract`** reads the framework's `optional_module` and `optional_attr` as optional dependencies.

### 1.49

- **`feature:release` refuses a revision id longer than 32 characters.** See [Migrations](/cli/feature/release#migrations).
- **`feature:contract`** makes a link under `has_endpoint` an optional dependency. See [Optional dependencies](/cli/feature/contract#optional-dependencies).
- **The neutral app finds its platform by what each piece does.** See [The platform](/cli/feature/test#the-platform).
- **`feature:translate` works on any working copy.** See [`feature:translate`](/cli/feature/translate).
- **The CLI writes from its own templates**, never a checkout in the workspace. See [The CLI](/overview/workspace-and-cli#the-cli).

### 1.48

- **`F-CSP-UNAPPROVED` gives one line per directive** to approve. See [Phase 7. Frontend](/cli/product/validate#phase-7-frontend).
- **Every build lints a feature's globals** against the page it declared. See [Globals of the page](/cli/feature/compile#globals-of-the-page).
- **Vendored wheels are fetched and checked.** See [Vendored wheels](/cli/feature/compile#vendored-wheels).
- **`F-CDN` is an error** for a feature with `frontend/`.
- **The shell bundles the singleton it provides.** See [A feature with `frontend/`](/cli/feature/compile#a-feature-with-frontend).

### 1.47

- **`product:validate` checks the features' bundles** in a seventh phase. See [Phase 7. Frontend](/cli/product/validate#phase-7-frontend).
- **`docker/frontend.lock.json`** records every bundle the image installs. See [`docker/frontend.lock.json`](/cli/product/build#dockerfrontendlockjson).
- **`product:frontend-audit`** audits the bundles and writes their SBOM. See [`product:frontend-audit`](/cli/product/frontend-audit).
- **`splent.licenseTexts`** gives a package its licence file. See [Licences and audit](/cli/feature/release#licences-and-audit).

### 1.46

- **A feature's own JavaScript dependencies** in `frontend/`, built in the SPLENT toolchain image. See [A feature with `frontend/`](/cli/feature/compile#a-feature-with-frontend).
- **`feature:compile`, `feature:npm` and `feature:frontend-init`.** See [`feature:compile`](/cli/feature/compile), [`feature:npm`](/cli/feature/npm) and [`feature:frontend-init`](/cli/feature/frontend-init).
- **The release builds and gates the bundle**, its licences and its audit. See [Licences and audit](/cli/feature/release#licences-and-audit).

### 1.45

- **`spl:publish` with a product selected.** See [`spl:publish`](/cli/spl/publish#publishing-quotas).
- **The deploy artifacts follow the pins.** See [After a pin changes](/cli/product/build#after-a-pin-changes).
- **`product:validate --model` and `--pyproject`** check candidates. See [A candidate pyproject or model](/cli/product/validate#a-candidate-pyproject-or-model).
- **`product:derive --dev --skip-validate`.** See [Deriving past a failed pre-flight](/cli/product/derive#deriving-past-a-failed-pre-flight).
- **Nothing of root's in the working copies.** See [Startup scripts](/cli/product/create#startup-scripts).

### 1.44

- **`SPLENT_APP=<product> splent <command>`** for another product. See [Another product for one command](/cli/product/select#another-product-for-one-command).

### 1.43

- **A feature's tag carries its frontend bundle.** See [`feature:release`](/cli/feature/release).
- **The CI test job fetches the line's model.** See [Continuous delivery](/foundations/continuous-delivery#continuous-integration).

### 1.42

- **A product's own commands**, `splent product:<name>`. See [`product:commands`](/cli/product/commands).
- **`[tool.splent.test] env`** for a product's own tests. See [`product:test`](/cli/product/test).

### 1.41

- **`product:params`.** See [`product:params`](/cli/product/params).
- **`SPLENT_MIGRATE_ON_START`** and `db:status --check`. See [Startup script integration](/framework/database#startup-script-integration).

### 1.40

- **Parameter nodes** in the feature model. See [Letting a value select features](/foundations/feature-settings#in-the-feature-model).

### 1.39

- **`product:validate` checks parameters** in a sixth phase. See [Phase 6](/cli/product/validate#phase-6-parameters).
- **A breaking schema change needs a major version.** See [Parameters](/cli/feature/release#parameters).

### 1.38

- **A feature's tests run in a neutral app** when the product does not declare it. See [The neutral app](/cli/feature/test#the-neutral-app).

### 1.37

- **`product:test` runs the product's own tests.**
- **`check:vendor`** finds Keenthemes code. See [`check:vendor`](/cli/check/vendor).
- **The start migrates once**, under a database lock. See [`db:upgrade`](/cli/database/upgrade#two-replicas-at-once).
- **`clear:uploads`** empties the protected uploads. See [`clear:uploads`](/cli/clear/uploads).
