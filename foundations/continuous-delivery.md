---
layout: default
title: Continuous delivery
parent: Foundations
permalink: /foundations/continuous-delivery
nav_order: 13
---

# Continuous delivery
{: .no_toc }

A product of a line is a configuration of released features, and SPLENT delivers it as one. Every change is checked against the line, a new feature release reaches each product as a pull request that proves the new combination valid, and a product release publishes an image to a channel. Production follows that channel through the `autodeploy` feature, which backs up the database, swaps the container and rolls back a release that does not start.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## The loop

<figure class="splent-figure">
<svg viewBox="0 0 760 270" role="img" aria-labelledby="cd-fig1-title">
  <title id="cd-fig1-title">From a feature release to the running product</title>
  <defs>
    <marker id="cd-arrow-1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="24" width="132" height="128" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="86" y="52" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">feature:release</text>
  <text x="86" y="86" text-anchor="middle" font-size="18" font-weight="700" fill="var(--fg-strong)">Feature</text>
  <text x="86" y="108" text-anchor="middle" font-size="12" fill="var(--fg-muted)">A tag on the forge</text>
  <text x="86" y="126" text-anchor="middle" font-size="12" fill="var(--fg-muted)">and on PyPI</text>

  <line x1="155" y1="88" x2="168" y2="88" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cd-arrow-1)"/>

  <rect x="172" y="24" width="132" height="128" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="238" y="52" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">splent-upgrade</text>
  <text x="238" y="86" text-anchor="middle" font-size="18" font-weight="700" fill="var(--fg-strong)">Pull request</text>
  <text x="238" y="108" text-anchor="middle" font-size="12" fill="var(--fg-muted)">New pins, checked</text>
  <text x="238" y="126" text-anchor="middle" font-size="12" fill="var(--fg-muted)">against the model</text>

  <line x1="307" y1="88" x2="320" y2="88" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cd-arrow-1)"/>

  <rect x="324" y="24" width="132" height="128" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="390" y="52" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">product:release</text>
  <text x="390" y="86" text-anchor="middle" font-size="18" font-weight="700" fill="var(--fg-strong)">Release</text>
  <text x="390" y="108" text-anchor="middle" font-size="12" fill="var(--fg-muted)">Image tagged with</text>
  <text x="390" y="126" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the version and stable</text>

  <line x1="459" y1="88" x2="472" y2="88" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cd-arrow-1)"/>

  <rect x="476" y="24" width="132" height="128" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="542" y="52" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">autodeploy</text>
  <text x="542" y="86" text-anchor="middle" font-size="18" font-weight="700" fill="var(--fg-strong)">Deploy</text>
  <text x="542" y="108" text-anchor="middle" font-size="12" fill="var(--fg-muted)">Backup, swap,</text>
  <text x="542" y="126" text-anchor="middle" font-size="12" fill="var(--fg-muted)">health check</text>

  <line x1="611" y1="88" x2="624" y2="88" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cd-arrow-1)"/>

  <rect x="628" y="24" width="112" height="128" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="684" y="86" text-anchor="middle" font-size="18" font-weight="700" fill="var(--fg-strong)">Running</text>
  <text x="684" y="108" text-anchor="middle" font-size="12" fill="var(--fg-muted)">Migrated once,</text>
  <text x="684" y="126" text-anchor="middle" font-size="12" fill="var(--fg-muted)">ready on /readyz</text>

  <path d="M 520 156 v 30 H 564 v -26" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#cd-arrow-1)"/>
  <text x="542" y="208" text-anchor="middle" font-size="12" fill="var(--fg)">Does not start, so the previous</text>
  <text x="542" y="224" text-anchor="middle" font-size="12" fill="var(--fg)">version and its database come back</text>

  <path d="M 20 244 v 8 H 304 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="162" y="266" text-anchor="middle" font-size="12" fill="var(--fg)">Automatic, checked against the line</text>
  <path d="M 324 244 v 8 H 456 v -8" fill="none" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="390" y="266" text-anchor="middle" font-size="12" fill="var(--fg)">A person decides</text>
  <path d="M 476 244 v 8 H 740 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="608" y="266" text-anchor="middle" font-size="12" fill="var(--fg)">Automatic, safe to fail</text>
</svg>
<figcaption>Everything around the release is automatic. The release itself, merging the pull request and running product:release, stays a person's decision.</figcaption>
</figure>

SPLENT and DevOps serve each other in two ways.

- **DevOps for the line.** On every push, continuous integration resolves the releases the product pins, checks the selection against the line's UVL model, checks that the features' contracts, refiners and dependencies agree, looks for Keenthemes code in the product and its features, lints the product's code and runs the features' tests in that configuration, then the product's own. A new feature release arrives as a pull request with the newer combination resolved by pip, checked against the model, and the migrations it brings listed.
- **The line for DevOps.** Deploying itself is a feature of the line. A product that selects `autodeploy` gets the agent, its settings and a Deployments page in its admin panel. A product that does not is deployed by hand. The UVL decides, as it does for everything else a product has.

## Continuous integration

[`product:create`](/cli/product/create#continuous-integration) gives a product two Forgejo workflows, and [`product:sync-template --ci`](/cli/product/sync-template) adds them to a product that lacks them. The commands that change the features keep them in step, see [below](#keeping-the-workflows-in-step).

| Workflow | When | What it does |
|----------|------|--------------|
| `splent-validate.yml` | Every push to `main`, every pull request | Three jobs. `validate` runs `product:resolve --prod --strict`, then `product:validate`, then `product:build --no-image`, and fails when the build changes the versioned `deploy/`, `docker/requirements.lock`, `splent.contracts.json` or `docker/spl/`. Then it resolves the features of development too, `product:resolve --dev --strict`, after the build so that the build sees the production set alone, and runs [`check:vendor`](/cli/check/vendor), which fails on Keenthemes (Metronic) code in the product or in any feature it pins. A product that fails is not a valid product of its line. `lint` runs [`splent lint --target app`](/cli/testing/linter) on the product's own code with the Ruff the CLI pins. `test` runs the features' tests in this configuration once `validate` passes, then the product's own tests, see [below](#the-features-tests) |
| `splent-upgrade.yml` | On a schedule, Mondays at 06:00 UTC unless `upgrade_schedule` under `[tool.splent.ci]` says otherwise | `feature:upgrade --yes`. When the pins change it pushes them to the branch `splent/feature-upgrades` and opens a pull request with the upgrade plan |

Neither workflow releases or deploys. The features are public, so the runner clones them anonymously and over HTTPS (`SPLENT_CLONE_TRANSPORT=https`).

Left to itself, the forge cancels a run of a workflow when the next push to the same branch starts one, so a push to `main` stopped the test job of the commit before it halfway. `splent-validate.yml` sets `concurrency`: the runs of `main` queue and each runs to the end, while a newer push to a pull request still cancels that pull request's previous run.

{% raw %}
```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.event.pull_request.number || github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
```
{% endraw %}

The fifth phase of `product:validate` builds the product's app to check the keys of `[tool.splent.layout.menu]`, and the validate job installs no feature's packages, so there the app usually does not build. When the table names keys, the phase then warns that they were not checked, which does not fail the job. Check them where the product runs, with `splent product:validate --only menus --strict` (see [Phase 5. Menus](/cli/product/validate#phase-5-menus)).

### The features' tests
{: #the-features-tests }

A feature's tests passed when it was released, in whatever product it was released from. The `test` job runs them again in this product, against the releases it pins, the refiners it selects and its own configuration, which is where a combination of features breaks. Then it runs the tests the product keeps under its own `tests/`, which check what no feature's tests can, such as the URLs it promises to keep serving.

The job stands in for the product's web container. `SPLENT_CONTAINER=product` makes [`feature:test`](/cli/feature/test) and the product's own tests run in the job instead of delegating to `<product>_web`, and a MariaDB 11.4 service, `db`, holds the test database `<product>_db_test`. The servers the features run next to the product run here too, see [below](#the-servers-the-features-need).

1. **Install what the product runs.** The framework and CLI versions `[tool.splent.runtime]` pins, as the production image installs them, with the framework's `dev` extra for pytest. Third-party packages follow `docker/requirements.lock` through `PIP_CONSTRAINT`. A product with no runtime pins gets the newest releases.
2. **Resolve the features**, `product:resolve --dev --strict`, the selection `feature:test` reads with `SPLENT_ENV=dev`.
3. **Install the features and their dependencies**, [`feature:pip-install`](/cli/feature/pip-install), the same path the production image takes.
4. **Fetch the line's model**, [`spl:fetch <spl>`](/cli/spl/fetch) with no product selected, when `[tool.splent].spl` names one. The model orders the features, and so their migrations, seeders and hooks, as in development and in the image, which ships `docker/spl/`. Without it they load in `pyproject.toml` order, and a migration that names a table of a feature loaded later fails.
5. **Apply every migration** to an empty database, `db:upgrade`, as the first start of a deployment does.
6. **Run the tests**, [`product:test`](/cli/product/test), which runs `feature:test` at its default levels, unit, integration and functional, and then [the product's own tests](/cli/product/test#the-products-own-tests) when it has any. The product's `src/` goes on `PYTHONPATH` for them, since the job does not install the product.

A product whose features have no tests passes, since `feature:test` exits 0 when nothing ran, and so does one that declares no features. `tests = false` leaves the job out.

```toml
[tool.splent.ci]
tests = false
```

Run `splent product:sync-template <product> --ci` after changing it.

The job installs the CLI that `[tool.splent.runtime]` pins, and up to 1.36.0 its `product:test` ran the features' tests alone. So for a product with tests under `tests/` that pins such a CLI exactly, `product:sync-template --ci`, and every command that writes the workflow again, says that they never run there.

```
The test job installs splent_cli 1.34.1, which [tool.splent.runtime] pins, and its product:test runs only the features' tests, so the product's own under tests/ never run there. Pin a splent_cli later than 1.36.0; product:build pins the one it runs.
```

A workflow an older CLI wrote runs `feature:test` in its last step, and keeps it until it is written again (see [below](#keeping-the-workflows-in-step)).

### The servers the features need
{: #the-servers-the-features-need }

A feature that brings a server, such as `redis` or `elasticsearch`, declares it in its docker compose file, and the code that uses it reaches it by the compose service's name, through a URL in the feature's `docker/.env.example` (`REDIS_URL=redis://splent_feature_redis:6379`). When the workflow is written, the CLI reads the development compose file (`docker-compose.dev.yml`, else `docker-compose.yml`) of every feature in `features` and `features_dev`, and decides for each service.

| The service runs | In the test job |
|------------------|-----------------|
| `redis`, `elasticsearch` or `mailhog` (by the image name) | A service with the compose service's name and image, `docker.elastic.co/elasticsearch/elasticsearch:<tag>` pulled as Docker Hub's official `elasticsearch:<tag>` (the same image, which a runner that reaches Docker Hub alone can pull), the literal values of its compose `environment` and a health check. The variables of the feature's `docker/.env.example` that name the service go into the job's environment, `REDIS_URL` and `ELASTICSEARCH_URL` when the file has none. For `mailhog` the job also gets `MAIL_HOST` (the service), `MAIL_PORT=1025` and `MAIL_USE_TLS=false`, which `splent_feature_mail` sends through |
| `nginx` or `phpmyadmin` | Nothing, since no test reaches a reverse proxy or a database UI |
| Anything else | Nothing, and the test job is left out, see below |

A feature whose compose files are all for production, such as `autodeploy`, runs nothing in the job. So `diversolab_app` and `innosoft_app` get `splent_feature_redis` with `REDIS_URL`, `egc_wiki` and `isia_wiki` get `splent_feature_elasticsearch` with `ELASTICSEARCH_URL`, and `uvlhub_splent` gets both and `splent_feature_mailhog`, with the mail settings that point `splent_feature_mail` at it.

```yaml
      splent_feature_redis:
        image: redis:7.4
        options: >-
          --health-cmd "redis-cli ping" --health-interval 5s
          --health-timeout 5s --health-retries 30
    env:
      ...
      REDIS_URL: redis://splent_feature_redis:6379
```

A service the CLI cannot run leaves the test job out, because without the server the job would be red for no fault of the product. The workflow says so where the job would be, and `product:sync-template --ci` prints the same, with a line for each such service.

```
  The test job is left out of splent-validate.yml. splent_feature_ldap runs splent_feature_ldap (image osixia/openldap:1.5.0), a service the CI does not know how to run.
  To run the tests anyway, set tests = true under [tool.splent.ci].
  If they need splent_feature_ldap, add [tool.splent.ci.services.splent_feature_ldap] with image = "osixia/openldap:1.5.0".
```

A feature that is not in the workspace yet is not such a case. Its compose files cannot be read until it is there, fetched by [`product:resolve`](/cli/product/resolve) when it is pinned or cloned at the workspace root when it is editable, so no workflow is written for it, see [below](#keeping-the-workflows-in-step).

`tests = true` puts the job back, without the service. A service declared under `[tool.splent.ci.services.<service>]` runs in the job under that name, with its `image`, and optionally `env` (its container's environment) and `options` (`docker create` options, such as a health check). It is provided, so it no longer leaves the job out, and it replaces what the CLI would run for a compose service of that name. The job's environment still gets the variables of `docker/.env.example` that name it. No service may be called `db`.

```toml
[tool.splent.ci]
tests = true

[tool.splent.ci.services.splent_feature_ldap]
image = "osixia/openldap:1.5.0"
env = { LDAP_ORGANISATION = "Test" }
options = "--health-cmd \"ldapsearch -x -H ldap://localhost\" --health-retries 30"
```

### Keeping the workflows in step
{: #keeping-the-workflows-in-step }

The workflows depend on the product's features, so the commands that change the selection or the pins write again, once they succeed, each workflow whose rendering they changed, exactly as `product:sync-template --ci` would. These are [`product:configure`](/cli/product/configure), [`product:resolve`](/cli/product/resolve), [`product:derive`](/cli/product/derive), [`product:auto-require`](/cli/product/auto-require), and [`feature:install`](/cli/feature/install), `feature:add`, `feature:remove`, `feature:attach`, `feature:detach`, `feature:upgrade`, `feature:pin`, `feature:unlock` and `feature:rename`. A file that changes gets one line, and it is committed with the change that brought it. When the test job is left out, or runs without a server, the lines `product:sync-template --ci` prints about it follow.

```
  Updated .forgejo/workflows/splent-validate.yml for the product's features.
  The test job is left out of splent-validate.yml. splent_feature_ldap runs ldap (image osixia/openldap:1.5.0), a service the CI does not know how to run.
  To run the tests anyway, set tests = true under [tool.splent.ci].
  If they need ldap, add [tool.splent.ci.services.ldap] with image = "osixia/openldap:1.5.0".
```

A command that runs another one says each line once. Inside `product:derive` the line comes from `product:resolve`, which writes the file, and `product:derive` does not repeat it. `feature:install` runs `feature:add` or `feature:attach` in a process of its own with the output captured, so that command writes the file without a word and `feature:install` prints the line when it is done.

The file is written whole, with the templates of the CLI that runs the command. A command that changes nothing there, such as a dry run or a feature without servers, writes nothing, even when that CLI's templates differ from the file. A command that does change the rendering brings the CLI's templates along with the servers. On a fresh clone that is the first `product:resolve`, because the features were not there to read before it. When `splent-validate.yml` is as SPLENT wrote it, that resolve writes it again with the templates of the CLI on that machine. With the CLI that wrote it nothing changes, and with a newer or an older one more than the servers does. Look at the diff before committing it.

Only a file SPLENT wrote and nobody edited since is rewritten. Its first line, which `product:create` and `product:sync-template --ci` write, holds the sha256 of the rest of the file.

```yaml
# splent-generated sha256 <hash>
# Written by splent (product:create, product:sync-template --ci). While
```

An edited workflow, or one an older CLI wrote without that line, is left as it is, and the command says so.

```
  .forgejo/workflows/splent-validate.yml was edited by hand, so it is left as it is. splent product:drift myapp -v shows what SPLENT would write.
  .forgejo/workflows/splent-validate.yml was written by an older CLI or by hand, so it is left as it is. splent product:sync-template myapp --ci rewrites it.
```

A pinned feature that is not in the workspace yet, as after `product:configure` in a new workspace, has compose files nobody can read, so the workflow cannot be computed. Nothing is written, one line says so, and `product:resolve` writes the workflow once it has fetched the features.

```
  .forgejo/workflows/splent-validate.yml is updated once splent product:resolve fetches splent_feature_auth, splent_feature_profile and 5 more.
```

An editable feature that is not at the workspace root is not something `product:resolve` fetches, since it only links editable features from there. The line names the command that clones it, `feature:install <namespace>/<feature> --editable`, which writes the workflow once the copy is there.

```
  .forgejo/workflows/splent-validate.yml is updated once splent feature:install splent-io/splent_feature_notes --editable clones splent_feature_notes at the workspace root.
```

`product:sync-template --ci` stops there with exit code 1, writes nothing and names the same commands. Without a group flag the other groups are synced and `.forgejo/workflows/` is left as it is, with the same message and exit code 1. [`product:drift`](/cli/product/drift) does not compare `splent-validate.yml` until then, and says so instead of reporting every file up to date. The settings under `[tool.splent.ci]` are not part of the features, so after editing them run `splent product:sync-template <product> --ci`.

The pull request of `splent-upgrade.yml` commits `pyproject.toml` alone. A new pin that brings a server reaches `splent-validate.yml` when `product:resolve` has to fetch that release. When the release is already in the machine's cache, the rendering does not change and nothing is written, so `product:drift` shows the difference and `product:sync-template <product> --ci` writes it.

## The release channel

[`product:release`](/cli/product/release#image-registries) publishes the image to the registries the product lists, the forge's container registry by default, with two tags. The version tag never moves. The `stable` tag moves to every new release, and only a release moves it, so a host that runs `<image>:stable` runs exactly what somebody released.

A production host follows the channel through [`SPLENT_IMAGE`](/cli/product/deploy#running-a-published-image) in `deploy/.env`. When a product's releases publish an image, the [deploy bundle](/foundations/build-deploy-release#deploying-from-a-clone) that `product:build` writes and every release commits runs the channel, and its `.env.example` sets the variable.

```
SPLENT_IMAGE=git.splent.io/splent-io/my_product:stable
```

With it, `docker compose up` on the host, or `product:deploy`, pulls the image instead of building one, and the `autodeploy` feature knows which channel to watch.

## Automatic deployment

`splent_feature_autodeploy` adds an agent container to the production stack. It holds the Docker socket, the only container of the product that does, publishes no port, and answers only on the deployment's own network, to requests that carry the shared secret. Every few minutes it checks the channel, and when `stable` points to a new image it deploys it.

1. **Pull** the channel image. When it is the image the web container already runs there is nothing to do. Otherwise the image is named by its digest from now on, which no push can move. The agent refuses to follow `:latest`, or a name without a tag.
2. **Skip** an image that failed before, until the channel points elsewhere. Honour the pause switch and the update window.
3. **Back up.** When the product has `splent_feature_backup`, its encrypted off-host backup runs in the web container first. Then the agent dumps the database with `mariadb-dump`, inside the database container, with the credentials that container holds: that dump is the one a rollback restores. No complete backup, no deploy.
4. **Swap** the web container for one on the new image's digest, with the same name, environment, labels, mounts, ports, networks, restart policy and healthcheck. The old one is renamed and stopped, not removed.
5. **Migrate**, once, in a one-off container of the new image with the web container's environment and mounts, while neither version serves.
6. **Wait** for the new container's `/readyz` to answer 200, asked by its name on the product network. An image whose framework has no `/readyz` (before 1.22.0) is judged by its healthcheck.
7. **Keep** it when it is ready, and record which features changed version.
8. **Roll back** when the migration fails or the new version is not ready. The new container goes, the previous one is renamed back and started, and the image is held so it is never tried again. The database goes back to the dump when the migration failed (MariaDB commits DDL as it goes, so a failed migration can leave half of it behind) or when it changed the schema, which the agent tells by a fingerprint of every table's columns and every migration revision taken before the deploy. An unchanged schema stays, so nothing written while the new version tried to start is lost.

The agent records each step, so an agent stopped in the middle of a deploy finishes or undoes it when it starts again.

The admin panel's Deployments page shows the channel, the running image and product version, the agent's state, the update window, and the latest deploys with the feature versions each one moved. A rolled back deploy shows the last log lines of the version that failed. From the page an administrator can check now, which deploys at once even outside the update window, and pause or resume automatic updates. The same actions are commands.

```bash
splent feature:autodeploy status
splent feature:autodeploy history
splent feature:autodeploy check
splent feature:autodeploy pause
splent feature:autodeploy resume
```

### Settings

The feature declares its settings in `[tool.splent.config]`, so they reach `deploy/.env.example`, and from there `deploy/.env`, with the rest.

| Setting | Default | Meaning |
|---------|---------|---------|
| `AUTODEPLOY_IMAGE` | empty, `SPLENT_IMAGE` is used | The channel to follow |
| `AUTODEPLOY_INTERVAL` | `300` | Seconds between checks, 30 at least |
| `AUTODEPLOY_WINDOW` | empty, any time | `HH:MM-HH:MM` in UTC. A window may wrap past midnight |
| `AUTODEPLOY_HEALTH_TIMEOUT` | `600` | Seconds the migrations get, and then the new version to become ready |
| `AUTODEPLOY_MIGRATE_COMMAND` | `splent db:upgrade` | What the one-off migration container runs. `off` leaves the migrations to the new container's start, and a rollback then always restores the database |
| `AUTODEPLOY_READY_PATH` | `/readyz` | The readiness probe, on `AUTODEPLOY_WEB_PORT` (`5000`). `off` waits for the healthcheck alone |
| `AUTODEPLOY_BACKUP_COMMAND` | `auto` | The off-host backup before a deploy: `splent_feature_backup`'s when the product has it, `off`, or a command of your own |
| `AUTODEPLOY_KEEP_BACKUPS` | `5` | Rollback dumps kept, on the host |
| `AUTODEPLOY_REGISTRY_USER`, `AUTODEPLOY_REGISTRY_TOKEN` | empty | For a private registry |
| `AUTODEPLOY_SECRET` | empty, required | Shared by the web container and the agent. `docker compose up` refuses to start until it is set. `product:deploy` offers a random one, and `--ci` generates it |

### Turning it on

1. Add `autodeploy` to the product line's model as an optional feature (it requires `admin`) and publish the model with [`spl:publish`](/cli/spl/publish).
2. Attach the feature to the product and release the product with [`product:release`](/cli/product/release).
3. On the server, run the bundle the release committed. Clone the product's repository (or pull it), copy `deploy/.env.example` to `deploy/.env`, fill in the required values, `AUTODEPLOY_SECRET` among them, and run `docker compose up -d` in `deploy/`. The bundle already runs the release's `stable` image. From a workspace, `product:deploy` does the same.

From then on, publishing a release is deploying it.

{: .warning }
Whoever holds the Docker socket is root on the host. The agent runs no code it is sent, publishes no port, and accepts nothing without the shared secret, but it should run only on a host that serves this product.

## Who decides what

| Step | Who |
|------|-----|
| Checking every change against the line | The forge, on every push |
| Proposing newer feature releases | The forge, on a schedule, as a pull request |
| Accepting them | A person merges the pull request |
| Publishing a version | A person runs `product:release` |
| Deploying it | The agent, inside the update window, or at once when somebody asks |
| Undoing a version that does not start | The agent, database included when the deploy changed it |

## See also

- [Build, deploy and release](/foundations/build-deploy-release)
- [`product:release`](/cli/product/release)
- [`product:deploy`](/cli/product/deploy)
- [`feature:upgrade`](/cli/feature/upgrade)
