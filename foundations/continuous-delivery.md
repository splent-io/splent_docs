---
layout: default
title: Continuous delivery
parent: Foundations
permalink: /foundations/continuous-delivery
nav_order: 13
---

# Continuous delivery
{: .no_toc }

A product of a line is a configuration of released features. SPLENT delivers it as one. Every change is checked as a configuration of the line, a new feature release reaches each product as a pull request that already proves the new combination is valid, a product release publishes an image to a channel, and production follows that channel through a feature of the line, `autodeploy`, which backs up the database, swaps the container and rolls back when a release does not start.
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
  <text x="684" y="108" text-anchor="middle" font-size="12" fill="var(--fg-muted)">Migrations</text>
  <text x="684" y="126" text-anchor="middle" font-size="12" fill="var(--fg-muted)">applied at start</text>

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

The line goes in both directions.

- **DevOps for the line.** Continuous integration knows the product is a configuration of a line. It resolves the releases the product pins, checks the selection against the line's UVL model, and makes the contracts, refiners and dependencies of the features agree, on every push. A new feature release does not reach a product as a version bump somebody has to trust. It arrives as a pull request with the newer combination already resolved by pip, already checked against the model, and with the migrations it brings listed.
- **The line for DevOps.** Deploying itself is a capability of a product, so it is a feature of the line. A product that selects `autodeploy` in its configuration gets the agent, its settings and a Deployments page in its admin panel. A product that does not select it is deployed by hand, as before. The UVL decides, like it decides everything else a product has.

## Continuous integration

A product gets two Forgejo workflows from [`product:create`](/cli/product/create#continuous-integration), and an existing one gets them with [`product:sync-template --ci`](/cli/product/sync-template).

| Workflow | When | What it does |
|----------|------|--------------|
| `splent-validate.yml` | Every push to `main`, every pull request | `product:resolve --prod --strict`, then `product:validate`, then `product:build --no-image`. A product that fails is not a valid product of its line |
| `splent-upgrade.yml` | On a schedule, Mondays at 06:00 UTC unless `upgrade_schedule` under `[tool.splent.ci]` says otherwise | `feature:upgrade --yes`. When the pins change it pushes them to the branch `splent/feature-upgrades` and opens a pull request with the upgrade plan |

Neither workflow releases or deploys. The features are public, so the runner clones them anonymously and over HTTPS (`SPLENT_CLONE_TRANSPORT=https`).

## The release channel

[`product:release`](/cli/product/release#image-registries) publishes the image to the registries the product lists, the forge's own container registry by default, with two tags. The version tag never moves. The `stable` tag moves to every new release, and only a release moves it. A host that runs `<image>:stable` therefore runs exactly what somebody released, and nothing else.

A production host follows the channel through [`SPLENT_IMAGE`](/cli/product/deploy#running-a-published-image) in `deploy/.env`. Once a product's releases publish an image, the [deploy bundle](/foundations/build-deploy-release#deploying-from-a-clone) that `product:build` writes and every release commits already runs the channel, and its `.env.example` sets the variable.

```
SPLENT_IMAGE=git.splent.io/splent-io/my_product:stable
```

With it, `docker compose up` on the host, or `product:deploy`, pulls the image instead of building one, and the `autodeploy` feature knows which channel to watch.

## Automatic deployment

`splent_feature_autodeploy` adds an agent container to the product's production stack. It holds the Docker socket, publishes no port, and answers on the deployment's own network only, to requests that carry the shared secret. Every few minutes it looks at the channel, and when `stable` points to a new image it deploys it.

1. **Pull** the channel image. When it is the image the web container already runs there is nothing to do.
2. **Skip** an image that failed before, until the channel points elsewhere. Honour the pause switch and the update window.
3. **Back up** the database with `mariadb-dump`, inside the database container, with the credentials that container holds. No complete dump, no deploy.
4. **Swap** the web container for one on the new image, with the same name, environment, labels, mounts, ports, networks, restart policy and healthcheck. The old one is renamed and stopped, not removed.
5. **Wait** for the new container to be healthy. It applies every new migration of every feature as it starts, so the healthcheck covers the migrations too.
6. **Keep** it when it is healthy, and record which features changed version.
7. **Roll back** when it is not. The new container goes, the database is dropped and restored from the backup, the previous container is renamed back and started, and the image is held so it is never tried again.

The agent saves each step, so an agent stopped in the middle of a deploy finishes or undoes it when it starts again.

The admin panel shows a Deployments page with the channel, the running image and product version, the agent's state, the update window, and the latest deploys with the feature versions each one moved. A rolled back deploy shows the last log lines of the version that failed. From the page an administrator can check right away, which deploys at once even outside the update window, and pause or resume automatic updates. The same actions are commands.

```bash
splent feature:autodeploy status
splent feature:autodeploy history
splent feature:autodeploy check
splent feature:autodeploy pause
splent feature:autodeploy resume
```

### Settings

The feature declares its settings in `[tool.splent.config]`, so they land in `deploy/.env.example`, and from there in `deploy/.env`, with the rest.

| Setting | Default | Meaning |
|---------|---------|---------|
| `AUTODEPLOY_IMAGE` | empty, `SPLENT_IMAGE` is used | The channel to follow |
| `AUTODEPLOY_INTERVAL` | `300` | Seconds between checks, 30 at least |
| `AUTODEPLOY_WINDOW` | empty, any time | `HH:MM-HH:MM` in UTC. A window may wrap past midnight |
| `AUTODEPLOY_HEALTH_TIMEOUT` | `600` | Seconds a new version has to become healthy, migrations included |
| `AUTODEPLOY_KEEP_BACKUPS` | `5` | Database backups kept |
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
| Undoing a version that does not start | The agent, database included |

## See also

- [Build, deploy and release](/foundations/build-deploy-release)
- [`product:release`](/cli/product/release)
- [`product:deploy`](/cli/product/deploy)
- [`feature:upgrade`](/cli/feature/upgrade)
