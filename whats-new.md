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

### Not released yet

- **An editable product's version is its checkout's.** `get_app_version()` reads the `[project].version` an editable install's checkout declares, not the version pip recorded the day the container was built. See [The product's version](/framework/configuration#the-products-version).
- **The framework names what a feature does, not which feature does it.** `SessionManager` asks for a feature whose `inject_config` sets `SESSION_TYPE`, and rq mode for one that sets `REDIS_TASKS_URL` or `REDIS_URL`. See [Framework defaults](/framework/configuration#framework-defaults).

### 1.28

- **A feature's bundle, drawn from its manifest.** `feature_script(feature, entry)` and `feature_style(feature, entry)` draw what the toolchain built, with `?v=` its content hash, `integrity` from a production build, the request's nonce, and the bundles of the features it consumes from first; `window.SPLENT.ready(feature)` settles once that feature's bundles have run. A legacy feature keeps the tag it had. See [A feature's bundle](/cli/feature/assets#a-features-bundle).
- **`register_asset` takes `scope`, `type` and `integrity`**, a bundle takes them from its manifest, and `render_assets` writes the tags. See [`register_asset`](/cli/feature/assets#register_asset).
- **A Content-Security-Policy per page**, composed from the features the page drew and what the product approves of what they ask for in `[tool.splent.csp]`, with the nonce, report-only for now. See [Content-Security-Policy per page](/framework/configuration#content-security-policy-per-page).

### 1.27

- **Another feature's menu entry, current on a feature's screens.** `register_menu_match(key, prefix)` makes an entry a feature does not own light up for its screens, whichever loads first. See [The current entry](/framework/menus-and-shells#the-current-entry).
- **A list without choices in the feature model.** `uvl = true` applies to a `list` without `choices`, whose node is selected when the list is not empty. See [In the feature model](/foundations/feature-settings#in-the-feature-model).
- **A model of a feature the app does not load cannot break every query.** One that fails to configure is left out of the mappers, with a warning that names the feature, instead of failing every later query of the run. See [A model of a feature the app does not load](/framework/database#a-model-of-a-feature-the-app-does-not-load).

### 1.26

- **A key per purpose.** With `SPLENT_DERIVED_KEYS` on, sessions, CSRF tokens, one-time tokens and signed URLs each sign with a key derived from `SECRET_KEY`, and `purpose_key` and `serializer` give a feature its own. Off by default, since turning it on ends every session. See [Keys per purpose](/framework/configuration#keys-per-purpose).

### 1.25

- **The audit API.** `record_event` writes an audit trail any feature fills without depending on its store, which a feature registers with `register_audit_recorder`. See [Audit and reports](/framework/audit-and-reports).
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

### Not released yet

- **A revision id longer than 32 characters is refused** by `feature:release`, its dry run and `feature:contract`, before anyone releases a migration no database can record. See [Migrations](/cli/feature/release#migrations).
- **`feature:contract`**: a link under `has_endpoint` makes its feature optional, and so does an import under an `if` that asks whether the product has the feature; `import_module` reads a name built at run time when the feature's own segment is spelled out. See [Optional dependencies](/cli/feature/contract#optional-dependencies).
- **The neutral app finds its platform by what each piece does**: the feature that sets `SESSION_TYPE`, the one that sets up the login manager, and the one that ships the public shell, never a name the CLI knows. See [The platform](/cli/feature/test#the-platform).
- **`feature:translate` works on any working copy**, declared by the product or not, with no product selected when a feature is named. See [`feature:translate`](/cli/feature/translate).
- **`product:deploy`'s proxy advice** reads `SPLENT_TRUSTED_PROXIES` from the `[tool.splent.config]` of the proxy feature in front of the app. See [Behind a proxy](/cli/product/deploy#the-trusted-proxies-warning).
- **A command that moves to the web container** prints nothing of the build that failed in the CLI's container first. See [Database commands](/cli/database).
- **The templates of the CLI that runs.** A CLI installed from PyPI writes from its own templates, never from a checkout of `splent_cli` in the workspace. See [The CLI](/overview/workspace-and-cli#the-cli).

### 1.48

- **`F-CSP-UNAPPROVED` gives one line per directive** to approve, as `[tool.splent.csp]` is written (1.48.2). See [Phase 7. Frontend](/cli/product/validate#phase-7-frontend).

- **Every build lints the feature's own code** with eslint's `no-undef`, against the globals of the page it declared (its peers, its shell capabilities, what it provides and consumes, `SPLENT`), and a line `// splent-global: <name> <why>` for any other. An undeclared global stops the build at `feature:compile` and at the release. See [Globals of the page](/cli/feature/compile#globals-of-the-page).
- **Vendored wheels are fetched and checked.** An entry of `splent.vendored` served from `dist/` is fetched with `pip download`, from PyPI or the URL its source gives, for the platform its tags name, checked against its sha256 and copied into `assets/dist` by the build; one the feature keeps in `frontend/` names it in `from`. The release fetches them again. See [Vendored wheels](/cli/feature/compile#vendored-wheels).
- **`F-CDN` is an error for a feature with `frontend/`**, unless the host is one it asks for in `splent.csp`, and the product approves what each feature asks to add to the policy of its pages (`F-CSP-UNAPPROVED`, `F-CSP-FORBIDDEN`). A legacy feature and the product's templates still only warn. See [Phase 7. Frontend](/cli/product/validate#phase-7-frontend).
- **The feature that is the shell bundles the singleton it provides**, and only it: its `splent.provides` names the singleton's capability under the registry's global. See [A feature with `frontend/`](/cli/feature/compile#a-feature-with-frontend).
- **`splent.licenseTexts` takes a list of files**, and a vendored wheel's licence files come from its `.dist-info`.
- **`feature:contract`**: a slot a template opens through a helper of the feature is in `extensible.hooks`. See [What is scanned](/cli/feature/contract#what-is-scanned).

### 1.47

- **`product:validate` checks the features' bundles**, in a seventh phase, `--only frontend`: the peers and shell capabilities of each feature with `frontend/` against the product's shell at a version in range, an API one feature consumes against the one that provides it, a singleton in two bundles, the licences of what they ship, and each release's bundle against its manifest. A legacy feature, and anything loaded from another origin, only warns. The pre-flight of `product:derive` and `product:build` stops on its errors. See [Phase 7. Frontend](/cli/product/validate#phase-7-frontend).
- **`docker/frontend.lock.json`**, which `product:build` and `product:release` write and a pin change rewrites: every bundle the image installs, its manifest and what it ships. The production Dockerfile checks every installed bundle against it with `feature:compile --verify`, and builds the product's own frontend only when it has a build script. See [`docker/frontend.lock.json`](/cli/product/build#dockerfrontendlockjson).
- **`product:frontend:audit`** audits what the bundles ship, as one set, against npm's advisories, and writes their CycloneDX SBOM; the product's CI runs it. See [`product:frontend:audit`](/cli/product/frontend-audit).
- **The toolchain image builds from a CLI installed from PyPI**: its build context is package data now. See [The toolchain](/cli/feature/compile#the-toolchain).
- **`splent.licenseTexts`** gives a package published without its licence file the one the feature keeps for it, and LPPL is a licence to review. See [Licences and audit](/cli/feature/release#licences-and-audit).

### 1.46

- **A feature's own JavaScript dependencies.** A feature declares them in `frontend/package.json`, at the root of its repository, with a lock of its own, and the SPLENT toolchain image (Node 24, npm 11, webpack and the SPLENT preset, built here and named after its content) builds its bundle against its own `node_modules` and nothing of the product's. A feature without `frontend/` builds exactly as before, in legacy mode, until CLI 2.0. See [A feature with `frontend/`](/cli/feature/compile#a-feature-with-frontend).
- **`feature:compile`** builds such a feature in the toolchain, offline and without a product, writes `assets/meta/manifest.json` with what the bundle ships, watches in a container of its own, and `--verify` checks the manifest against the files and the lock. See [`feature:compile`](/cli/feature/compile).
- **`feature:npm`** runs npm in a feature's `frontend/`, in the toolchain, with exact versions and no install script, and **`feature:frontend:init --adopt-vendor`** moves a legacy feature there, its vendored npm packages turned into dependencies. `feature:create --frontend` starts a new one with it. See [`feature:npm`](/cli/feature/npm), [`feature:frontend:init`](/cli/feature/frontend-init) and [With `--frontend`](/cli/feature/create#with---frontend).
- **The release builds and gates the bundle.** In production mode, before the tests: a licence the feature's own does not allow, or that nobody knows, stops it unless an exception with an expiry lets it through, and so does a critical vulnerability in `npm audit`. The release commits `assets/meta` with the bundle, the licence texts and a CycloneDX SBOM, and the contract gets `[tool.splent.contract.frontend]`. `--dry-run` rehearses all of it. See [Licences and audit](/cli/feature/release#licences-and-audit).
- **The scaffold's `base_template.html` shows what a view flashed**, in a new product and in the neutral app a feature's tests run in. See [`product:create`](/cli/product/create).
- **`feature:contract`**: a hook slot the feature's Python opens, not only its templates, is in `extensible.hooks`. See [`feature:contract`](/cli/feature/contract).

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
