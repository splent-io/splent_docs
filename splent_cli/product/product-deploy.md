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

Runs the product in production from its deploy bundle, `deploy/`, the way a server that cloned the repository runs it. On top of that it does what you would otherwise do by hand. It writes `deploy/.env`, asks for the missing secrets, checks the ports, and waits until the app answers.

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

{: .note }
> [Build, deploy and release](/foundations/build-deploy-release) tells this command apart from `product:build` and `product:release`.

---

## Example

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

Press Enter to take each suggested value. On the first deploy, create the first user.

```bash
splent feature:auth create-user admin@example.com --role admin
```

## Options

| Option | Description |
|--------|-------------|
| `--ci` | Never prompt. Missing values come from environment variables of the same name, or are generated when a value can be made up. A port held by another stack fails the deploy. |
| `--down` | Stop the deployment instead of starting it. |
| `--image REF` | Run the image `REF` for this deploy only, without changing `deploy/.env`. See [Running a published image](#running-a-published-image). |

---

## What it does
{: #description }

1. **Writes `deploy/.env`.** It creates it from `deploy/.env.example` the first time, and afterwards merges the new template into it, keeping every value you set (see [below](#environment-sync-strategy)). The file is written with mode 0600.
2. **Asks for missing values**, those marked `# required` and still empty. `SECRET_KEY` is generated, a password or secret gets a random suggestion, and a value only you know (a mail host, a third party's key) is asked with no suggestion.
3. **Checks the ports** the deployment publishes. Interactively it offers to stop the containers that hold them. The product's own running deployment is never a conflict.
4. **Marks the product as deployed** (`SPLENT_ENV=prod` in `docker/.env`), so the CLI works against the production database (see [below](#the-cli-while-production-is-deployed)).
5. **Pulls the web image** when it names a registry, so a new `stable` is not missed.
6. **Starts the bundle**, exactly as a server would.
   ```
   docker compose -p <product>_deploy --project-directory deploy -f deploy/docker-compose.yml --env-file deploy/.env up -d --build
   ```
7. **Waits for the app** (about 90 seconds at most) and prints its URL.

The containers come back by themselves after a reboot or a crash. Only `docker stop` or `product:deploy --down` keeps them down.

### On a server, without SPLENT
{: #the-deploy-bundle }

```bash
git clone <the product's repository> && cd <product>/deploy
cp .env.example .env      # then fill in the required values
docker compose up -d
```

`docker compose up` refuses to start until every required value is set, and names the one that is missing. See [Deploying from a clone](/foundations/build-deploy-release#deploying-from-a-clone).

---

## Configuration

### How `deploy/.env` is kept across deploys
{: #environment-sync-strategy }

Each deploy records the template it merged in `deploy/.env.base`. On the next deploy, a value still equal to that record was never touched and follows the new template. Any other value is yours and stays.

| Template | Your `deploy/.env` | Result |
|---|---|---|
| `SITE_NAME=Two` (was `One` last time) | `SITE_NAME=One`, never edited | **Updated** |
| `MAIL_SERVER=` | `MAIL_SERVER=smtp.example.org` | **Kept** |
| `# required` + `MARIADB_PASSWORD=` | `MARIADB_PASSWORD=secret123` | **Kept** |
| `SPLENT_ENV=prod` | missing | **Added** |
| no longer there | `OLD_FEATURE_SETTING=x` | **Dropped**, and named |
| not in the template | `GUNICORN_WORKERS=3`, uncommented by you | **Kept** |

To take the template's value back for a key you edited, delete the line and deploy again. Keys marked `# user-tunable` are yours even if you delete them, so deleting one falls back to the compose default. The output names the keys it changed, never their values.

```
  env      updated 1 variable(s) from the template: SITE_NAME
  env      kept your value for 1 variable(s) the template sets differently: MAIL_SERVER
  env      dropped 1 variable(s) the template no longer has: OLD_FEATURE_SETTING
```

The [optional settings](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv) you have not set (proxies, gunicorn workers and timeout, cookie security, the image, the ports, the upload size) are appended at the end, commented out, each with its explanation.

### Behind a proxy
{: #the-trusted-proxies-warning }

Behind a reverse proxy, set `SPLENT_TRUSTED_PROXIES` to the number of proxies whose `X-Forwarded` values reach the app, each proxy adding one. Without it the app takes the proxy for the caller. Every visitor shares one address, so the login throttle counts them together, and the app does not see the `https` the proxy reports, so it builds `http://` links and leaves cookies without `Secure`. `0` says nothing is in front. The deploy never sets it for you, since trusting a proxy that is not there lets any client forge its address.

| In front of the app | `SPLENT_TRUSTED_PROXIES` |
|---------------------|--------------------------|
| The [nginx feature](https://git.splent.io/splent-io/splent_feature_nginx), as the edge | `1` |
| The nginx feature behind a TLS front on the host (nginx, Caddy, Traefik) | `1` |
| A TLS front on the host that forwards to the app's port, without the nginx feature | `1` |
| Several proxies, each adding its value to `X-Forwarded-For` and `X-Forwarded-Proto`, without the nginx feature | one per proxy |
| Nothing | `0` |

With the nginx feature the number stays `1` whatever is in front of nginx. From `splent_feature_nginx` 1.4.0, nginx is the only hop the app talks to: it decides with `NGINX_TRUSTED_PROXY_CIDRS` whether to believe the TLS front, and forwards one `X-Forwarded-For` (the client), one `X-Forwarded-Proto` and one `X-Forwarded-Host`. With `2` the app looks for two values in each header, finds one and ignores them all, so the links are `http://`, the cookies lack `Secure` and HSTS is never sent. The feature's README says how to set nginx behind a TLS front.

The deploy reads whether the product deploys the nginx feature (`features` or `features_prod`) and says what to set, before the compose run and again at the end, while the value is unset, and, with the nginx feature, while it is above `1`.

```
  SPLENT_TRUSTED_PROXIES is not set in deploy/.env, so the app believes no X-Forwarded header.
  Behind a reverse proxy set it to the number of proxies in front (1 behind the usual TLS front). Set it to 0 when nothing is in front.
  Change it in deploy/.env and run product:deploy again.
```

```
  SPLENT_TRUSTED_PROXIES is 2 in deploy/.env, and the app talks to nginx alone, which forwards one value of each X-Forwarded header.
  The app looks for 2, finds one and ignores them all: http:// links, cookies without Secure, no HSTS. Set it to 1.
  Change it in deploy/.env and run product:deploy again.
```

An nginx feature older than v1.4.0 still adds the TLS front to `X-Forwarded-For`, so behind one the app takes the front for the client, and the deploy says to upgrade it. Without the nginx feature a number above `1` is left alone.

### One canonical host
{: #one-canonical-host }

A site reached by more than one name should answer by one, so that the links it mails, the OAuth callbacks and the addresses a search engine keeps all name the same host, and so that a forged `Host` never gets into a reset link. Three settings in `deploy/.env` do it.

| Variable | Set by | Does |
|----------|--------|------|
| `NGINX_SERVER_NAME` | the [nginx feature](https://git.splent.io/splent-io/splent_feature_nginx) | The name nginx serves the site by. A `default_server` closes the connection of any other `Host` (444) |
| `NGINX_REDIRECT_SERVER_NAMES` | the nginx feature, after 1.4.0 | The site's other names (the bare domain of a `www.` site), sent with a 301 to the first name of `NGINX_SERVER_NAME`, path and query included |
| `SERVER_NAME` | the product | The public host in the app. Flask builds every absolute link with it, inside a request too |

nginx forwards the `Host` the request matched, never an `X-Forwarded-Host` a client sent through the TLS front, so the app only hears a name of `NGINX_SERVER_NAME`. The app can check again with Flask's `TRUSTED_HOSTS`: a request with any other `Host` gets a 400 and no page. Since Flask 3.1, `SERVER_NAME` no longer limits which hosts are routed, so it takes both. The framework sets neither, and a product sets them in the production class of its `config.py`. `uvlhub_splent` takes them from the environment, with `TRUSTED_HOSTS` defaulting to `SERVER_NAME` and `localhost`:

```python
class ProductionConfig(BaseProd):
    def __init__(self):
        super().__init__()
        self.SERVER_NAME = os.environ["SERVER_NAME"]
        self.TRUSTED_HOSTS = [self.SERVER_NAME, "localhost"]
```

`/healthz` and `/readyz` are answered before Flask and take any `Host`, so Docker's healthcheck, the wait of `product:deploy` and the autodeploy agent, which all ask `/readyz`, are not affected. `/` is: with `TRUSTED_HOSTS` set it answers 400 to a request for `127.0.0.1`, which is why no probe asks it any more.

### Backups
{: #backups }

[`splent_feature_backup`](https://git.splent.io/splent-io/splent_feature_backup) takes the backups a deployment needs to survive the loss of its host: a consistent `mariadb-dump` of the database and a tar of every storage root (`BACKUP_PATHS`, the protected uploads directory by default), with one stamp, each part encrypted with [age](https://age-encryption.org) to public keys whose private halves never reach the server, sent to a directory mounted from another machine or to an S3-compatible bucket (`BACKUP_DESTINATION`), and pruned by `BACKUP_RETENTION_DAYS`. Its commands run in the web container, as the app's user.

```bash
docker exec -u splent <product>_web_deploy splent feature:backup run --tag daily
docker exec -u splent <product>_web_deploy splent feature:backup verify
ssh <server> 'docker exec -i -u splent <product>_web_deploy splent feature:backup restore latest --identity-file -' < backup.key
```

`verify` checks every row that names a file (`BACKUP_VERIFY_FILES`, such as `Hubfile.get_full_path:size`) against the disk. `restore` is the drill: it restores into a scratch database and directory, runs the same check there, and removes both. Over the live database and files it takes `--live --yes`, in a one-off container of the web service with the web container stopped. A cron line on the host takes the daily backup, and the autodeploy agent takes one before every deploy. Elasticsearch is not backed up: it is derived from the database and the files, and is rebuilt after a restore.

Every storage root has to be the target of a named volume, or its files live in the container's layer and go with it on the next deploy. The product's `docker-compose.prod.yml` gives the app the path from the same expression as the mount, so the two cannot disagree:

```yaml
environment:
  PROTECTED_UPLOADS_DIR: ${PROTECTED_UPLOADS_DIR:-/workspace/<product>/protected_uploads}
volumes:
  - <product>_web_deploy_protected_uploads:${PROTECTED_UPLOADS_DIR:-/workspace/<product>/protected_uploads}
```

### HTTPS and cookies
{: #https-and-cookies }

Cookies are `Secure` when the request arrived over HTTPS, which behind a proxy needs `SPLENT_TRUSTED_PROXIES`. `SPLENT_COOKIE_SECURE=true` forces it for every cookie, and `false` never sets it. See [Cookies](/framework/configuration#cookies).

### Running a published image
{: #running-a-published-image }

When the product's releases publish an image, the web service runs the `stable` tag of the first registry the product lists, for instance `git.splent.io/my-org/my_first_app:stable`, and `deploy/.env` names it.

```
SPLENT_IMAGE=git.splent.io/my-org/my_first_app:stable
```

`stable` moves only when [`product:release`](/cli/product/release#the-stable-tag) publishes, and the [autodeploy](/foundations/continuous-delivery#automatic-deployment) agent follows the same line. Change it to run another image. A product never released builds its image from the repository instead.

Every deploy pulls a registry image first. A pull that fails stops the deploy before any container changes. For a private image, run `docker login <registry host>` on the host once, since the deploy never logs in itself. `--image REF` runs another image for one deploy. [`product:derive --prod`](/cli/product/derive) uses it to rehearse `<product>:latest`, the image `product:build` just made.

### Failed logins
{: #failed-logins }

With the auth feature, failed logins are counted in the database, table `auth_throttle_failure`, so every worker and container shares the count. A caller over a budget gets the form again with status `429`. Three budgets are kept over one window.

| Variable | Default | Meaning |
|----------|---------|---------|
| `AUTH_LOGIN_MAX_ATTEMPTS` | 10 | Failed logins from one address against one account in a window |
| `AUTH_LOGIN_MAX_ACCOUNT_ATTEMPTS` | 50 | Failed logins against one account from every address in a window |
| `AUTH_LOGIN_MAX_ADDRESS_ATTEMPTS` | 200 | Failed logins from one address against every account in a window |
| `AUTH_LOGIN_WINDOW_SECONDS` | 900 | The window all three are counted over, in seconds |

The account budget is checked only after a wrong password, so a stranger cannot lock someone out, and `0` turns a budget off. Change a value in the product's `[tool.splent.config]`, then build and deploy, so every host gets it. A product where a whole campus shares one public address may want a higher `AUTH_LOGIN_MAX_ADDRESS_ATTEMPTS`.

The table comes with the migration `auth0003_throttle` (auth v1.19.0), which the production container applies when it starts. In development run `splent db:upgrade`. Until the table exists, each worker counts on its own and the log says so once.

### API tokens
{: #api-tokens }

The apikeys token endpoint, `POST /api/v1/auth/tokens`, is throttled the same way, with budgets of its own. A refusal is a JSON `429` with the code `rate_limited`.

| Variable | Default | Meaning |
|----------|---------|---------|
| `APIKEYS_MAX_LOGIN_ATTEMPTS` | 5 | Failed attempts from one address against one account in a window |
| `APIKEYS_MAX_ACCOUNT_ATTEMPTS` | 20 | Failed attempts against one account from every address in a window |
| `APIKEYS_MAX_ADDRESS_ATTEMPTS` | 200 | Failed attempts from one address against every account in a window |
| `APIKEYS_LOGIN_WINDOW_SECONDS` | 300 | The window, in seconds |
| `APIKEYS_THROTTLE_MAX_KEYS` | 10000 | Counters one worker keeps while auth's table is missing |

apikeys needs auth v1.19.0 or later.

---

## The CLI while production is deployed
{: #the-cli-while-production-is-deployed }

While the product is deployed, the CLI builds the production app. It reads `deploy/.env` and joins the bundle's network, so a feature's own commands work on the deployment, such as `splent feature:auth create-user`. Commands that rewrite or invent data, [`db:seed`](/cli/database/seed), [`db:reset`](/cli/database/reset) and [`db:rollback`](/cli/database/rollback), refuse to run against production.

`deploy/.env` and `deploy/.env.base` hold secrets, so they are written with mode 0600 and owned by the owner of `deploy/`, editable from the host.

## CI/CD

```bash
export MARIADB_PASSWORD=secret
export MARIADB_ROOT_PASSWORD=rootsecret
splent product:build
splent product:deploy --ci
```

With `--ci` a missing value comes from the environment variable of the same name. `SECRET_KEY` is always generated, and so is any other secret the environment does not set, reported as `secret   <KEY> generated`. A value nobody can make up, a mail host or a third party's key, fails the deploy and names it.

---

## Special cases

- **A deploy without `deploy/`.** It stops with `<file> not found. Run 'splent product:build' first.`
- **Port held by another stack with `--ci`.** The deploy lists the conflicts and exits 1, without stopping anything.
- **A failed pull.** The deploy stops before touching any container and prints Docker's last lines.
  ```
    Could not pull git.splent.io/my-org/my_first_app:stable.
    Check SPLENT_IMAGE in deploy/.env, and docker login to that registry when the image is private.
  ```
- **`deploy/.env` missing while the product is marked as deployed.** Commands that build the app say so instead of failing.

## Requirements

- A selected product (`SPLENT_APP`), built with [`product:build`](/cli/product/build).
