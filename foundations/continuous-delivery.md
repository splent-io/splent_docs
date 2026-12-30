---
layout: default
title: Continuous delivery
parent: Foundations
permalink: /foundations/continuous-delivery
nav_order: 13
---

# Continuous delivery
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Every push to your product is checked against its line, a new feature release arrives as a pull request, and a product release publishes an image that production can follow. You decide two things, merging the pull request and running `product:release`.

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
</figure>

## Continuous integration
{: #continuous-integration }

[`product:create`](/cli/product/create#continuous-integration) gives your product the CI of the host its repository is on. Write it for a product that lacks it, or that has moved to another host, with [`product:sync-template --ci`](/cli/product/sync-template).

```bash
splent product:sync-template my_product --ci
```

| Workflow | When | What it does |
|----------|------|--------------|
| `splent-validate.yml` | Every push to `main`, or `branch` under `[tool.splent.ci]`, and every pull request, unless only the product's `README.md` changed | Checks the product against its line, lints it and runs the tests |
| `splent-upgrade.yml` | Every day at 06:00 UTC, or `upgrade_schedule` under `[tool.splent.ci]` | Runs `feature:upgrade --yes` and opens a pull request on `splent/feature-upgrades` when the pins change |

Neither workflow releases or deploys. The runner clones the public features over HTTPS.

### On each host
{: #ci-on-each-host }

The host is the one of the remote `origin`. The checks are the same on all of them.

| `origin` is on | Files | What you set up |
|----------------|-------|-----------------|
| git.splent.io, or another Forgejo | `.forgejo/workflows/` | A runner, if the host has none for you |
| GitHub | `.github/workflows/` | In a fork, turn Actions on in its Actions tab. For the upgrades, let Actions create pull requests in Settings, Actions, General |
| GitLab | `.gitlab/ci/splent.yml`, included from `.gitlab-ci.yml` | For the upgrades, a pipeline schedule and the variable `SPLENT_CI_TOKEN` |

On GitLab the jobs are `splent-validate`, `splent-lint`, `splent-test` and `splent-upgrade`, and `upgrade_schedule` is not read. The upgrades run in the schedules of Build, Pipeline schedules. `SPLENT_CI_TOKEN` is a project access token with the scope `write_repository`, kept as a masked variable in Settings, CI/CD.

`.gitlab-ci.yml` is yours. It is written when there is none, and never changed after that. If you have your own, add the line that the command prints.


### What the validate workflow checks
{: #what-the-validate-workflow-checks }

| Job | Runs | Fails when |
|-----|------|------------|
| `validate` | `product:resolve --prod --strict`, `product:validate`, `product:build --no-image` | One of them fails, or the build changes anything versioned (`deploy/`, `docker/requirements.lock`, `docker/frontend.lock.json`, `splent.contracts.json`, `docker/spl/`) |
| | [`product:frontend-audit`](/cli/product/frontend-audit) | A bundle has a critical vulnerability. It also keeps their SBOM |
| | [`check:images --strict`](/cli/check/images) | Never. It marks its step failed when an image is deployed by a tag instead of a digest |
| | [`check:vendor`](/cli/check/vendor) | It finds Keenthemes code |
| `lint` | [`splent lint --target app`](/cli/testing/linter) | Your product's code does not pass |
| `test` | The features' tests in your configuration, then your product's own | A test fails. See [below](#the-features-tests) |

Runs on `main` queue and each runs to the end. A newer push to a pull request cancels that pull request's previous run.

{: .note }
> The validate job installs no feature packages, so the menus phase of `product:validate` only warns there. Check menus where the product runs, with `splent product:validate --only menus --strict`.

### When a workflow fails
{: #when-a-workflow-fails }

When a run on `main` fails, the `alert` job opens an issue on the product's repository, for example "SPLENT validate is failing on main". Later failures comment on it, and the first run that passes closes it. Pull requests and cancelled runs change nothing.

Watch the repository to be notified. On GitLab there is no such job, because GitLab emails whoever pushed. The job uses [splent_ci_alert](https://git.splent.io/splent-io/splent_ci_alert) and the workflow's own token, so there is nothing to set up.

---

## Testing the features in your product
{: #the-features-tests }

The `test` job runs the features' tests again with the releases you pin, the refiners you select and your configuration. Then it runs your product's own `tests/`.

The job stands in for your web container, with a MariaDB 11.4 service called `db`. It

1. installs the framework and CLI that `[tool.splent.runtime]` pins, with `docker/requirements.lock` as constraints,
2. resolves the features with `product:resolve --dev --strict`,
3. installs them with [`feature:pip-install`](/cli/feature/pip-install),
4. fetches the line's model with [`spl:fetch`](/cli/spl/fetch), so features load in the model's order,
5. applies every migration to an empty database with `db:upgrade`,
6. runs [`product:test`](/cli/product/test).

A product with no tests passes. To leave the job out, set `tests = false`, then run `product:sync-template --ci`.

```toml
[tool.splent.ci]
tests = false
```

{: .note }
> If `[tool.splent.runtime]` pins splent_cli 1.36.0 or earlier, its `product:test` skips your product's own tests, and `product:sync-template --ci` warns you.

---

## Giving the tests the servers they need
{: #the-servers-the-features-need }

When the workflow is written, the CLI reads each feature's development compose file and decides per service.

| The service runs | In the test job |
|------------------|-----------------|
| `redis`, `elasticsearch` or `mailhog` | A service with the same name and image, a health check, and the URL variables the feature's `docker/.env.example` names (`REDIS_URL`, `ELASTICSEARCH_URL`, or `MAIL_HOST`, `MAIL_PORT` and `MAIL_USE_TLS` for Mailhog) |
| `nginx` or `phpmyadmin` | Nothing, no test needs them |
| Anything else | Nothing, and the test job is left out |

```yaml
      splent_feature_cache:
        image: redis:7.4
        options: >-
          --health-cmd "redis-cli ping" --health-interval 5s
          --health-timeout 5s --health-retries 30
    env:
      REDIS_URL: redis://splent_feature_cache:6379
```

When a service is unknown, the job is left out and the CLI tells you how to bring it back.

```
  The test job is left out of splent-validate.yml. splent_feature_ldap runs splent_feature_ldap (image osixia/openldap:1.5.0), a service the CI does not know how to run.
  To run the tests anyway, set tests = true under [tool.splent.ci].
  If they need splent_feature_ldap, add [tool.splent.ci.services.splent_feature_ldap] with image = "osixia/openldap:1.5.0".
```

Declare the service yourself, with its `image` and optionally `env` and `options`. No service may be called `db`.

```toml
[tool.splent.ci]
tests = true

[tool.splent.ci.services.splent_feature_ldap]
image = "osixia/openldap:1.5.0"
env = { LDAP_ORGANISATION = "Test" }
options = "--health-cmd \"ldapsearch -x -H ldap://localhost\" --health-retries 30"
```

For a server the CLI already runs, declaring only `image` swaps the image and keeps its environment, health check and URL variables. Any `env` you add goes on top. Use it when the runner cannot boot the image development uses. A kernel without seccomp, for example, stops Elasticsearch 8.15 and later at startup.

```toml
[tool.splent.ci.services.splent_feature_fulltext]
image = "elasticsearch:8.14.3"
```

---

## Keeping the workflows in step
{: #keeping-the-workflows-in-step }

Every command that changes the selection or the pins rewrites the workflows when it succeeds. These are [`product:configure`](/cli/product/configure), [`product:resolve`](/cli/product/resolve), [`product:derive`](/cli/product/derive), [`product:missing --add`](/cli/product/missing#add), [`feature:install`](/cli/feature/install), `feature:add`, `feature:remove`, `feature:attach`, `feature:detach`, `feature:upgrade`, `feature:pin`, `feature:unlock` and `feature:rename`.

```
  Updated .forgejo/workflows/splent-validate.yml for the product's features.
```

Look at the diff and commit it with the change that brought it. The file is written whole with the templates of the CLI you run, so a different CLI may change more than the services.

Only a file SPLENT wrote and nobody edited is rewritten. Its first line holds the sha256 of the rest.

```yaml
# splent-generated sha256 <hash>
```

An edited file is left alone, and the command tells you so. [`product:drift`](/cli/product/drift) shows what SPLENT would write, and `product:sync-template --ci` rewrites it.

After you edit `[tool.splent.ci]`, run `splent product:sync-template <product> --ci` yourself.

### When a feature is not in the workspace yet
{: #features-not-in-the-workspace }

The CLI cannot read the compose files of a feature that is not there, so it writes nothing and names the command that fetches it.

```
  .forgejo/workflows/splent-validate.yml is updated once splent product:resolve fetches splent_feature_notes, splent_feature_shop and 5 more.
```

For an editable feature, the command is `feature:install <namespace>/<feature> --editable`. Until then `product:sync-template --ci` exits 1 and writes nothing. The upgrade pull request commits `pyproject.toml` alone, so a new pin that brings a server reaches `splent-validate.yml` at the next `product:resolve`.

---

## Following the release channel
{: #the-release-channel }

[`product:release`](/cli/product/release#image-registries) publishes your image with two tags. The version tag never moves. The `stable` tag moves to every release, and only a release moves it.

A production host follows the channel through [`SPLENT_IMAGE`](/cli/product/deploy#running-a-published-image) in `deploy/.env`. The [deploy bundle](/foundations/build-deploy-release#deploying-from-a-clone) that each release commits already sets it.

```
SPLENT_IMAGE=git.splent.io/splent-io/my_product:stable
```

`docker compose up` on the host, or `product:deploy`, then pulls the image instead of building one.

---

## Deploying automatically
{: #automatic-deployment }

A feature of the line can deploy each release. It brings the deploying agent, usually a container in the production stack, and your product gets it by selecting the feature.

1. Add the feature to the line's model as optional and publish it with [`spl:publish`](/cli/spl/publish).
2. Attach the feature to your product and release it with [`product:release`](/cli/product/release).
3. On the server, clone (or pull) the product's repository, copy `deploy/.env.example` to `deploy/.env`, fill in the required values, and run `docker compose up -d` in `deploy/`. From a workspace, `product:deploy` does the same.

From then on, every release is deployed.

{: .warning }
> Whoever holds the Docker socket is root on the host. An agent that holds it should run no code it is sent, publish no port, accept nothing without a shared secret, and run only on a host that serves this product.

If you write such a feature, build it on these.

| Use | For |
|-----|-----|
| `SPLENT_IMAGE` | The channel to follow. `stable` points at the last [`product:release`](/cli/product/release#the-stable-tag) |
| `splent db:upgrade`, in a one-off container of the new image | Migrating before the new version serves |
| `/readyz` | Knowing it is ready. It answers 200 once every readiness check the features add passes |
| A dump of the database, made before migrating | Going back when it does not become ready. MariaDB commits DDL as it goes |

The feature's settings reach `deploy/.env.example` like any other. A required one is `"<SET>"`, and `product:deploy` offers a random value when its name ends in `_SECRET` or `_PASSWORD`.

---

## Who decides what

| Step | Who |
|------|-----|
| Checking every change against the line | The forge, on every push |
| Proposing newer feature releases | The forge, on a schedule |
| Accepting them | You, by merging the pull request |
| Publishing a version | You, with `product:release` |
| Deploying it | The agent |
| Undoing a version that does not start | The agent, database included |
