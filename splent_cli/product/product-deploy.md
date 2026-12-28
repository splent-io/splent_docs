---
layout: default
title: product:deploy
parent: Product Release & Deploy
grand_parent: SPLENT CLI
permalink: /cli/product/deploy
nav_order: 2
---

# product:deploy
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:deploy` runs your product in production on this machine, from the bundle [`product:build`](/cli/product/build) wrote in `deploy/`.

```bash
splent product:build
splent product:deploy
```

```
  env      creating deploy/.env from deploy/.env.example
  secret   SECRET_KEY generated
  Value required for MARIADB_PASSWORD [YpVeEV2Wrd6hFfeErFbxK3gzbMHm33t9]:
  Value required for MARIADB_ROOT_PASSWORD [uhmhXDdtCW0NjzLEMD6MWVTReUIaVSHM]:

  deploying my_first_app (prod)...

  health   waiting for app to respond...
  health   ready

  URL: http://localhost:5591
  done.
```

Press Enter to take each suggested value. A value only you know, such as a mail host, has no suggestion.

| You want | Run |
|----------|-----|
| Deploy, answering questions | `splent product:deploy` |
| Deploy from CI, with no questions | `splent product:deploy --ci` |
| Run another image, once | `splent product:deploy --image my_first_app:latest` |
| Stop the deployment and keep its data | `splent product:deploy --down` |

[Build, deploy and release](/foundations/build-deploy-release) explains how it fits with `product:build` and [`product:release`](/cli/product/release).

## What a deploy does

<figure class="splent-figure">
<svg viewBox="0 0 760 290" role="img" aria-labelledby="pd-fig-title">
  <title id="pd-fig-title">Two ways to run the deploy bundle</title>
  <defs>
    <marker id="pd-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">ON A SERVER, WITH GIT AND DOCKER ONLY</text>
  <g font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)" text-anchor="middle">
    <rect x="20" y="38" width="150" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="95" y="76">git clone</text>
    <rect x="192" y="38" width="190" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="287" y="66">cp .env.example .env</text>
    <rect x="404" y="38" width="170" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="489" y="76">docker compose up -d</text>
  </g>
  <text x="287" y="87" text-anchor="middle" font-size="11.5" fill="var(--fg-muted)">then fill in the secrets</text>
  <line x1="172" y1="70" x2="188" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pd-arrow)"/>
  <line x1="384" y1="70" x2="400" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pd-arrow)"/>

  <text x="20" y="144" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FROM YOUR WORKSPACE</text>
  <rect x="20" y="158" width="554" height="112" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="38" y="184" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">splent product:deploy</text>
  <g font-size="12" fill="var(--fg-strong)" text-anchor="middle">
    <rect x="38" y="200" width="96" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
    <text x="86" y="222" font-weight="600">deploy/.env</text>
    <text x="86" y="240" font-size="11" fill="var(--fg-muted)">create, merge</text>
    <rect x="144" y="200" width="96" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
    <text x="192" y="222" font-weight="600">Secrets</text>
    <text x="192" y="240" font-size="11" fill="var(--fg-muted)">ask or generate</text>
    <rect x="250" y="200" width="96" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
    <text x="298" y="222" font-weight="600">Ports</text>
    <text x="298" y="240" font-size="11" fill="var(--fg-muted)">free them</text>
    <rect x="356" y="200" width="96" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
    <text x="404" y="222" font-weight="600">Pull</text>
    <text x="404" y="240" font-size="11" fill="var(--fg-muted)">a registry image</text>
    <rect x="462" y="200" width="96" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
    <text x="510" y="222" font-weight="600">Up</text>
    <text x="510" y="240" font-size="11" fill="var(--fg-muted)">and wait</text>
  </g>

  <path d="M 576 70 H 600 V 120" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pd-arrow)"/>
  <path d="M 576 214 H 600 V 172" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pd-arrow)"/>
  <rect x="604" y="112" width="136" height="68" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="672" y="140" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;product&gt;_deploy</text>
  <text x="672" y="160" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the same containers</text>
</svg>
<figcaption>Both start the same Compose project from the same bundle. The command adds the steps a person would do by hand.</figcaption>
</figure>

1. Creates `deploy/.env` from `deploy/.env.example`, or [merges the new template](#environment-sync-strategy) into it.
2. Asks for every `# required` value still empty. `SECRET_KEY` is always generated.
3. Checks the ports, and offers to stop and remove the containers that hold them. Your own running deployment is never a conflict.
4. Sets `SPLENT_ENV=prod` in `docker/.env`, so the CLI works [against production](#the-cli-while-production-is-deployed).
5. Pulls the web image when it names a registry.
6. Starts the bundle and waits up to about 90 seconds for the app to answer.

```
docker compose -p <product>_deploy --project-directory deploy -f deploy/docker-compose.yml --env-file deploy/.env up -d --build
```

The containers come back after a reboot or a crash. Only `docker stop` or `product:deploy --down` keeps them down.

---

## Deploying on a server without SPLENT
{: #the-deploy-bundle }

```bash
git clone <the product's repository> && cd <product>/deploy
cp .env.example .env
docker compose up -d
```

Fill in the required values in `.env` before the last command. `docker compose up` refuses to start until every one is set, and names the one missing. See [Deploying from a clone](/foundations/build-deploy-release#deploying-from-a-clone).

---

## Running a published image
{: #running-a-published-image }

```
SPLENT_IMAGE=git.splent.io/my-org/my_first_app:stable
```

Once a release publishes an image, `deploy/.env` names the `stable` tag of the first registry and the web service runs it. `stable` moves only when [`product:release`](/cli/product/release#the-stable-tag) publishes, and a feature that [deploys the product](/foundations/continuous-delivery#automatic-deployment) follows the same tag. A product never released builds its image from the repository.

For a private image, run `docker login <registry host>` on the host once. The deploy never logs in itself.

`--image` runs another image for one deploy and leaves `deploy/.env` as it is. [`product:derive --prod`](/cli/product/derive) uses it to rehearse the image `product:build` just made.

---

## Deploying from CI

```bash
export MARIADB_PASSWORD=secret
export MARIADB_ROOT_PASSWORD=rootsecret
splent product:deploy --ci
```

`--ci` takes a missing value from the environment variable of the same name.

| Without that variable | Result |
|-----------------------|--------|
| A password, a secret or a database name | Generated, and reported as `secret   <KEY> generated` |
| Anything else, such as a third party's key | The deploy fails and names it |

A port held by another stack fails the deploy too.

---

## Keeping your settings across deploys
{: #environment-sync-strategy }

A value you never changed follows the new template, and a value you changed stays. Each deploy records the template it merged in `deploy/.env.base` to tell them apart.

| Template | Your `deploy/.env` | Result |
|---|---|---|
| `SITE_NAME=Two`, was `One` | `SITE_NAME=One`, never edited | Updated |
| `MAIL_SERVER=` | `MAIL_SERVER=smtp.example.org` | Kept |
| `MARIADB_PASSWORD=`, required | `MARIADB_PASSWORD=secret123` | Kept |
| `SPLENT_ENV=prod` | missing | Added |
| gone | `OLD_FEATURE_SETTING=x` | Dropped |
| not in it | `GUNICORN_WORKERS=3`, uncommented by you | Kept |

```
  env      updated 1 variable(s) from the template: SITE_NAME
  env      kept your value for 1 variable(s) the template sets differently: MAIL_SERVER
  env        delete a line from deploy/.env to take the template's value
  env      dropped 1 variable(s) the template no longer has: OLD_FEATURE_SETTING
```

A deleted `# user-tunable` key stays deleted, so the compose default applies. The [optional settings](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv) you have not set come last, commented out.

---

## Running behind a proxy
{: #the-trusted-proxies-warning }

```
SPLENT_TRUSTED_PROXIES=1
```

Set `SPLENT_TRUSTED_PROXIES` in `deploy/.env` to the number of proxies whose `X-Forwarded` values reach the app. Without it every visitor shares one address, links use `http://` and cookies lack `Secure`.

| In front of the app | Value |
|---------------------|-------|
| A TLS front on the host (nginx, Caddy, Traefik) | `1` |
| A reverse-proxy feature of the product, alone or behind a TLS front | What the feature declares, usually `1` |
| Several proxies, each adding its own values | One per proxy |
| Nothing | `0` |

{: .warning }
> Trusting a proxy that is not there lets any client forge its address. The deploy never sets the number for you.

It warns you while the setting is missing.

```
  SPLENT_TRUSTED_PROXIES is not set in deploy/.env, so the app believes no X-Forwarded header.
  Behind a reverse proxy set it to the number of proxies in front (1 behind the usual TLS front). Set it to 0 when nothing is in front.
  Change it in deploy/.env and run product:deploy again.
```

A proxy feature declares its number as `SPLENT_TRUSTED_PROXIES = 1` in its own `[tool.splent.config]`. The deploy also warns when your value is higher than that, because the app would ignore the headers.

### HTTPS and cookies
{: #https-and-cookies }

Cookies are `Secure` when the request arrived over HTTPS, which behind a proxy needs `SPLENT_TRUSTED_PROXIES`. `SPLENT_COOKIE_SECURE=true` forces it for every cookie, and `false` never sets it. See [Cookies](/framework/configuration#cookies).

---

## Serving one canonical host
{: #one-canonical-host }

Set `SERVER_NAME` and `TRUSTED_HOSTS` in the production class of your `config.py`, so a forged `Host` never reaches a password reset link. The framework sets neither.

```python
class ProductionConfig(BaseProd):
    def __init__(self):
        super().__init__()
        self.SERVER_NAME = os.environ["SERVER_NAME"]
        self.TRUSTED_HOSTS = [self.SERVER_NAME, "localhost"]
```

Flask builds every absolute link with `SERVER_NAME`, and answers 400 to a `Host` outside `TRUSTED_HOSTS`. `/healthz` and `/readyz` take any `Host`, so the healthcheck still works.

In the reverse proxy, forward only the `Host` it matched and redirect the site's other names to the main one.

---

## Keeping uploads and data
{: #backups }

{: .warning }
> Files the app writes outside a named volume are lost on the next deploy.

Mount every directory the app writes to in the product's `docker-compose.prod.yml`, and give the app the path from the same expression as the mount.

```yaml
environment:
  PROTECTED_UPLOADS_DIR: ${PROTECTED_UPLOADS_DIR:-/workspace/<product>/protected_uploads}
volumes:
  - <product>_web_deploy_protected_uploads:${PROTECTED_UPLOADS_DIR:-/workspace/<product>/protected_uploads}
```

The deploy warns when `SPLENT_STORAGE_DIR`, `PROTECTED_UPLOADS_DIR` or `ARCHIVE_DIR` is set and no volume mounts it. The CLI makes no backups. Copy the database and every volume to another machine with a feature or from the host.

---

## Using the CLI against production
{: #the-cli-while-production-is-deployed }

```bash
splent feature:notes export-notes
```

While the product is deployed, the CLI reads `deploy/.env` and joins the bundle's network, so a feature's own commands work on the deployment. On the first deploy, use it for the first steps your features ask for, such as creating the first account.

[`db:seed`](/cli/database/seed), [`db:reset`](/cli/database/reset) and [`db:rollback`](/cli/database/rollback) refuse to run against production.

---

## Reference

| Option | Description |
|--------|-------------|
| `--ci` | Never prompt. Missing values come from the environment or are generated, and a port conflict fails |
| `--down` | Stop the deployment instead of starting it. The volumes stay |
| `--image REF` | Run this image for this deploy only, without changing `deploy/.env` |

It needs a selected product (`SPLENT_APP`), built with [`product:build`](/cli/product/build), and Docker.

| Message | What to do |
|---------|------------|
| `deploy/<file> not found. Run 'splent product:build' first.` | Run [`product:build`](/cli/product/build) |
| `Missing required variables: <keys>` | Set them in the environment, or run without `--ci` |
| `<n> port conflict(s) found` | Stop the listed containers, or answer yes to stop and remove them |
| `Could not pull <image>.` | Check `SPLENT_IMAGE` in `deploy/.env`, and `docker login` for a private image. No container was touched |
| `Deployment failed.` | Read the Docker output below it. Exits 1 |
| `app not responding` | Read `docker logs <product>_web_deploy`. The containers are up and the command exits 0 |
| `<VAR> is set to '<path>' but no volume ... mounts that path.` | Add a named volume for it to `docker/docker-compose.prod.yml` and build again |

`deploy/.env` and `deploy/.env.base` hold secrets, so they are written with mode 0600 and owned by the owner of `deploy/`.
