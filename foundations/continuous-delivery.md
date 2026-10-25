---
layout: default
title: Continuous delivery
parent: Foundations
permalink: /foundations/continuous-delivery
nav_order: 13
---

# Continuous delivery
{: .no_toc }

A product of a line is a configuration of released features, and SPLENT delivers it as one. Every change is checked against the line, a new feature release reaches each product as a pull request that proves the new combination valid, and a product release publishes an image to a channel. Production can follow that channel through a feature of the line that deploys each release, so how a product is delivered is decided like anything else it has.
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
  <text x="542" y="52" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">SPLENT_IMAGE</text>
  <text x="542" y="86" text-anchor="middle" font-size="18" font-weight="700" fill="var(--fg-strong)">Deploy</text>
  <text x="542" y="108" text-anchor="middle" font-size="12" fill="var(--fg-muted)">The host follows</text>
  <text x="542" y="126" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the channel</text>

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
- **The line for DevOps.** Deploying itself can be a feature of the line. A product that selects a feature that deploys it gets whatever that feature brings, such as an agent next to the web container and a page in the admin panel. A product that does not is deployed by hand. The UVL decides, as it does for everything else a product has.

## Continuous integration

[`product:create`](/cli/product/create#continuous-integration) gives a product two Forgejo workflows, and [`product:sync-template --ci`](/cli/product/sync-template) adds them to a product that lacks them. The commands that change the features keep them in step, see [below](#keeping-the-workflows-in-step).

| Workflow | When | What it does |
|----------|------|--------------|
| `splent-validate.yml` | Every push to `main`, every pull request | Three jobs. `validate` runs `product:resolve --prod --strict`, then `product:validate`, then `product:build --no-image`, and fails when the build changes the versioned `deploy/`, `docker/requirements.lock`, `docker/frontend.lock.json`, `splent.contracts.json` or `docker/spl/`. Then [`product:frontend:audit`](/cli/product/frontend-audit) audits what the features' bundles ship, as one set, failing on a critical advisory, and keeps their CycloneDX SBOM with the run. Then it resolves the features of development too, `product:resolve --dev --strict`, after the build so that the build sees the production set alone, and runs [`check:vendor`](/cli/check/vendor), which fails on Keenthemes (Metronic) code in the product or in any feature it pins. A product that fails is not a valid product of its line. `lint` runs [`splent lint --target app`](/cli/testing/linter) on the product's own code with the Ruff the CLI pins. `test` runs the features' tests in this configuration once `validate` passes, then the product's own tests, see [below](#the-features-tests) |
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

A feature that brings a server, such as a Redis or an Elasticsearch, declares it in its docker compose file, and the code that uses it reaches it by the compose service's name, through a URL in the feature's `docker/.env.example` (`REDIS_URL=redis://splent_feature_cache:6379`). When the workflow is written, the CLI reads the development compose file (`docker-compose.dev.yml`, else `docker-compose.yml`) of every feature in `features` and `features_dev`, and decides for each service.

| The service runs | In the test job |
|------------------|-----------------|
| `redis`, `elasticsearch` or `mailhog` (by the image name) | A service with the compose service's name and image, `docker.elastic.co/elasticsearch/elasticsearch:<tag>` pulled as Docker Hub's official `elasticsearch:<tag>` (the same image, which a runner that reaches Docker Hub alone can pull), the literal values of its compose `environment` and a health check. The variables of the feature's `docker/.env.example` that name the service go into the job's environment, `REDIS_URL` and `ELASTICSEARCH_URL` when the file has none. For `mailhog` the job also gets `MAIL_HOST` (the service), `MAIL_PORT=1025` and `MAIL_USE_TLS=false`, the settings a feature that sends mail reads |
| `nginx` or `phpmyadmin` | Nothing, since no test reaches a reverse proxy or a database UI |
| Anything else | Nothing, and the test job is left out, see below |

A feature whose compose files are all for production runs nothing in the job. So a product with `splent_feature_cache`, whose compose file runs `redis:7.4`, gets that service with `REDIS_URL`, a product with a feature that runs Elasticsearch gets it with `ELASTICSEARCH_URL`, and a product with a feature that runs Mailhog gets it too, with the mail settings that point at it.

```yaml
      splent_feature_cache:
        image: redis:7.4
        options: >-
          --health-cmd "redis-cli ping" --health-interval 5s
          --health-timeout 5s --health-retries 30
    env:
      ...
      REDIS_URL: redis://splent_feature_cache:6379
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
  .forgejo/workflows/splent-validate.yml is updated once splent product:resolve fetches splent_feature_notes, splent_feature_shop and 5 more.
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

With it, `docker compose up` on the host, or `product:deploy`, pulls the image instead of building one, and a feature that deploys the product knows which channel to watch.

## Automatic deployment

Deploying can be a feature of the line too. A feature that follows the channel brings whatever does the deploying, usually an agent container in the production stack, and a product gets it by selecting the feature. SPLENT gives such a feature what it needs to deploy a release and to undo one that does not start.

- **A channel only a release moves.** `stable` points at the image of the last [`product:release`](/cli/product/release#the-stable-tag), so following it never picks up a build nobody released. Once pulled, the image is best named by its digest, which no push can move.
- **The channel's name.** `SPLENT_IMAGE` in `deploy/.env` says which image the host runs, and the feature reads the same variable.
- **The migrations, apart.** `splent db:upgrade` applies them in a one-off container of the new image, with the web container's environment and mounts, before the new version serves.
- **A readiness probe.** The framework answers `/readyz` with 200 once every readiness check the features add passes (splent_framework 1.22.0 and later), and the image's healthcheck tells Docker the same.
- **A state to go back to.** MariaDB commits DDL as it goes, so a migration that fails can leave half of it behind. Dump the database before migrating, and restore the dump when the new version does not become ready.

The settings of such a feature are declared in its `[tool.splent.config]` like any other, so they reach `deploy/.env.example`, and from there `deploy/.env`, with the rest. A setting it cannot run without, such as a secret it shares with the web container, is `"<SET>"` there, and `product:deploy` offers a random value for it.

### Turning it on

1. Add the feature to the product line's model as an optional feature and publish the model with [`spl:publish`](/cli/spl/publish).
2. Attach the feature to the product and release the product with [`product:release`](/cli/product/release).
3. On the server, run the bundle the release committed. Clone the product's repository (or pull it), copy `deploy/.env.example` to `deploy/.env`, fill in the required values, and run `docker compose up -d` in `deploy/`. The bundle already runs the release's `stable` image. From a workspace, `product:deploy` does the same.

From then on, publishing a release is deploying it.

{: .warning }
Whoever holds the Docker socket is root on the host. An agent that holds it should run no code it is sent, publish no port and accept nothing without a shared secret, and it should run only on a host that serves this product.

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
