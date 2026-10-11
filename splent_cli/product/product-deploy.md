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

Run the product from its deploy bundle, `deploy/`, the same way a host that cloned the product's repository runs it.

{: .note }
> [Build, deploy and release](/foundations/build-deploy-release) tells this command apart from `product:build` and `product:release` and shows how the three fit together.

---

## The deploy bundle

[`product:build`](/cli/product/build) writes everything a host needs to run the product into `<product>/deploy/`, and the product's repository versions it. A host that has Docker with the Compose plugin, and nothing else, runs the product with three commands.

```bash
git clone <the product's repository> && cd <product>/deploy
cp .env.example .env      # then fill in the required values
docker compose up -d
```

No SPLENT workspace, no CLI, no framework checkout and no network created beforehand. The compose file names its own project, `<product>_deploy`, Compose creates the project's network, and the web service runs the image the product's releases publish, or builds it from the repository when no release publishes one. Every secret is empty in `.env.example`, and `docker compose up` refuses to start until each one is set in `.env`, naming the one that is missing. The bundle's own `README.md` says the same for whoever runs the server. See [Deploying from a clone](/foundations/build-deploy-release#deploying-from-a-clone) for what is in the bundle and how a host upgrades.

`product:deploy` runs that same `docker compose up` from your workspace, and adds what a person would otherwise do by hand.

- It creates `deploy/.env` from `deploy/.env.example`, and on later deploys merges the new template into it while keeping every value you set.
- It asks for every required value that is still empty, with a random suggestion for anything that is a secret, and generates `SECRET_KEY` without asking. With `--ci` it takes them from the environment or generates them.
- It checks that no other container holds the ports the deployment publishes.
- It marks the product as deployed, so the CLI works against the production database.
- It pulls a registry image before starting, waits for the app to answer and prints its URL.
- It moves the settings of a deployment made before the bundle, `docker/.env.deploy`, into `deploy/.env`.

---

## Usage

```
splent product:deploy [--ci] [--down] [--image REF]
```

## Options

| Option | Description |
|--------|-------------|
| `--ci` | Non-interactive mode for CI/CD pipelines. Required values still missing are read from system environment variables instead of prompting, and generated when the environment does not set them and a value can be made up. A port held by another stack fails the deploy instead of prompting. |
| `--down` | Stop the running deployment instead of starting it, with the same `<product>_deploy` project, compose file and `deploy/.env` it was started with. |
| `--image REF` | Run the image `REF` instead of the one `SPLENT_IMAGE` in `deploy/.env` names, for example `<product>:latest`, the one `product:build` just made. `deploy/.env` is not changed. See [Running a published image](#running-a-published-image). |

---

## Description

This command deploys the active product from the bundle `product:build` wrote. It does the following.

1. **Moves an older deployment's settings.** A product deployed before the bundle kept them in `docker/.env.deploy`. When that file exists and `deploy/.env` does not, it is moved to `deploy/.env` with every value and its permissions, its recorded template `docker/.env.deploy.base` becomes `deploy/.env.base`, and a link `docker/.env.deploy` pointing at `../deploy/.env` is left for a `docker-compose.prod.yml` that still names the old file. The deploy prints `env      moved docker/.env.deploy to deploy/.env, with every value in it`. See [A deployment made before the bundle](#a-deployment-made-before-the-bundle).
2. **Requires** `deploy/.env.example` and `deploy/docker-compose.yml`. Without either it prints `<file> not found. Run 'splent product:build' first.` and exits 1.
3. **Creates** `deploy/.env` from `deploy/.env.example` if it does not exist (`env      creating deploy/.env from deploy/.env.example`). The file holds secrets, so it is written with mode 0600 and owned by the owner of `deploy/`.
4. **Syncs** `deploy/.env` with `deploy/.env.example` in a three-way merge (see [below](#environment-sync-strategy)). A value the template changed and you never touched is updated, and every value you set is kept, secrets included. This means you can re-run `product:build` and `product:deploy` without losing your passwords or your settings. The template it merged is recorded in `deploy/.env.base` for the next deploy.
5. **Asks** for every value that is still missing, which is a value marked `# required` and still empty, or one still set to `<SET>`. It offers an answer wherever one can be made up, so the ordinary deploy is Enter, Enter, Enter. `SECRET_KEY` is generated without asking. Passwords and other secrets (a key ending in `_PASSWORD`, `_SECRET` or `_ROOT_PASSWORD`) get a random default. `MARIADB_DATABASE`, `MARIADB_USER` and `MARIADB_TEST_DATABASE` default to `<product>_db`, `<product>_db_user` and `<product>_db_test`, although `product:build` already writes those names into the template. Values only the operator knows (a mail host, keys issued by a third party) are asked without a default. In `--ci` mode every missing value is read from the system environment variable of the same name instead, and one the environment does not set gets the default the interactive deploy would have offered. Only a value nobody can make up stops the deploy.
6. **Writes** `deploy/.env`, with mode 0600, keeping the `# required` and `# user-tunable` marker comments so the file itself says which keys it needs and which ones are yours, and appending the [optional settings](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv) it does not set, commented out.
7. **Checks for port conflicts** on the ports that `deploy/.env` publishes. The product's own running deployment (the `<product>_deploy` project) is not a conflict, because Compose replaces it. Interactively, it offers to stop and remove the conflicting containers, and it stops with `Could not remove <name> (docker <stop|rm> failed): ...` if Docker refuses. With `--ci` it never stops anything. It lists the conflicts, prints the lines below and exits 1. A deploy refused here leaves `docker/.env` untouched.

   ```
     Cannot proceed with conflicts unresolved.
     --ci does not stop other containers. Free the ports, or run without --ci to be asked.
   ```
8. **Sets `SPLENT_ENV=prod`** in the product's `docker/.env`, and creates the file when it does not exist (a fresh clone has none), so the workspace knows the active environment. This happens only once the port conflicts are settled, so a refused deploy never leaves the dev product marked as prod.
9. **Pulls the web image** when the image to run names a registry (a value with a `/`), whether it comes from `--image` or from `SPLENT_IMAGE` in `deploy/.env`, with `docker compose ... pull <product>_web_deploy`. See [Running a published image](#running-a-published-image).
10. **Deploys** exactly as a host would, from the bundle.

    ```
    docker compose -p <product>_deploy --project-directory deploy -f deploy/docker-compose.yml --env-file deploy/.env up -d --build
    ```

    The project name is the one the compose file declares, so two products deployed on one host stay apart, and containers still running under the old shared `docker` project are reported with the command to remove them. `--build` builds the services that have a `build:` entry, the web service when no release publishes its image, and the feature services whose build context `product:build` copied into `deploy/features/`. No network is created beforehand, since Compose creates the project's own. Compose prefers the shell environment over the env file when it fills in the compose file, and the CLI has the product's development `.env` loaded in its own process. So Compose runs with the CLI's environment minus every variable that `deploy/.env` or `deploy/.env.example` sets, and a development value never reaches a production setting. Only `--image` is handed over that way, on purpose.
11. **Health checks** the app (up to about 90 seconds, inside `<product>_web_deploy`) and shows the URL.

The containers run with the restart policy and healthchecks that [`product:build`](/cli/product/build) wrote into the bundle, so they come back by themselves after a host reboot, a Docker daemon restart or a crash, and `docker ps` shows the web container as `healthy` once it answers. Only `docker stop` or `product:deploy --down` keeps them down.

### Environment sync strategy

When `deploy/.env` already exists from a previous deploy, the command merges the latest `deploy/.env.example` into it. The merge is three-way. Every deploy records the template it merged in `deploy/.env.base`, next to `deploy/.env`, and the next deploy compares against that record. A value that still equals the recorded template was never touched, so it follows the new template. Any other value is yours and stays.

| Variable in template | Variable in existing deploy/.env | Result |
|---|---|---|
| `SITE_NAME=Two` (was `One` at the last deploy) | `SITE_NAME=One` (never edited) | **Updated** from template |
| `SPL_REGISTRY_PUBLISHING_ENABLED=false` | `SPL_REGISTRY_PUBLISHING_ENABLED=true` (operator-edited) | **Preserved** |
| `MAIL_SERVER=` (shipped empty) | `MAIL_SERVER=smtp.example.org` (operator-set) | **Preserved** |
| `# required` + `MARIADB_PASSWORD=` | `MARIADB_PASSWORD=secret123` (filled in) | **Preserved** |
| `SPLENT_ENV=prod` | (missing) | **Added** |
| `REDIS_HOST_PORT=6971` | `REDIS_HOST_PORT=6971` (same) | No change |
| `# user-tunable` + `SPLENT_WEB_BIND_HOST=127.0.0.1` | `SPLENT_WEB_BIND_HOST=0.0.0.0` (operator-edited) | **Preserved** as written |
| `# user-tunable` + `SPLENT_WEB_BIND_HOST=127.0.0.1` | (deleted by the operator) | **Left out**, the compose default applies |
| (no longer in the template) | `OLD_FEATURE_SETTING=x` | **Dropped**, and named in the output |
| (not in the template) | `GUNICORN_WORKERS=3` (an optional setting the operator uncommented) | **Preserved**, written with the `# user-tunable` marker |
| (not in the template) | (not set) | Appended **commented out** with its explanation, under `# Optional settings. Uncomment a line to use it.` |

So the operator owns every value they changed, every required or `<SET>` value they filled in, and every key the template marks with a `# user-tunable` comment (`product:build` keeps those markers). A marked key the operator deleted stays deleted, so removing it to fall back to the compose default works. Any other key that went missing is restored from the template, which is also how you take the template's value back for a key you edited. Delete the line and deploy again. The markers are carried over into `deploy/.env`, so the file itself says which keys are yours to edit and which ones it needs.

An env file written by a CLI older than 1.28.2 has no recorded template, so nothing tells an edit from an old default. In that case every value that differs from the template is kept. The exception is the handful of keys the CLI derives for the product itself (`SPLENT_APP`, `FLASK_APP`, `PYTHONPATH`, `WORKING_DIR`, `MARIADB_HOSTNAME`, `RUN_DB_SEED`, `SPLENT_ENV` and `SPLENT_NETWORK`), which follow the template as before. From that deploy on, the record exists and the merge is three-way.

The deploy says what the merge did, by key name only, since many of the values are passwords and keys.

```
  env      updated 1 variable(s) from the template: SITE_NAME
  env      kept your value for 2 variable(s) the template sets differently: MAIL_SERVER, SPL_REGISTRY_PUBLISHING_ENABLED
  env        delete a line from deploy/.env to take the template's value
  env      dropped 1 variable(s) the template no longer has: OLD_FEATURE_SETTING
```

Before 1.28.2 the template won every disagreement except `<SET>` values and user-tunable keys. A setting the operator had changed, such as turning publishing on in the marketplace or an API key the template ships empty, was silently undone on every deploy.

The [optional settings](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv) (`SPLENT_TRUSTED_PROXIES`, `GUNICORN_WORKERS`, `GUNICORN_TIMEOUT`, `SPLENT_COOKIE_SECURE`, `SPLENT_IMAGE`, `SPLENT_WEB_PORT`, `SPLENT_DB_PORT`, `MAX_CONTENT_LENGTH`) need no live line in any template. One the operator set stays, so uncommenting it in `deploy/.env` lasts beyond the next deploy, and every one that is not set is appended at the end of the file, commented out with what it does.

### The trusted proxies warning

When `deploy/.env` does not set `SPLENT_TRUSTED_PROXIES`, the deploy says so twice. A first notice, worded differently, comes right after the file is written. Since in a CI log it scrolls away under the Compose output, the deploy repeats it as the last thing it prints, in the words below.

```
  SPLENT_TRUSTED_PROXIES is not set in deploy/.env, so the app believes no X-Forwarded header.
  Uncomment '# SPLENT_TRUSTED_PROXIES=1' there (2 with the nginx feature behind the TLS front, 0 when nothing is in front) and run product:deploy again.
```

Without the setting the app takes the proxy for the caller. Every client shares the proxy's address (the [login throttle](#failed-logins), other rate limits and the logs see one visitor), and the app does not believe the `https` the proxy reports, so it builds `http://` links, never sends HSTS and leaves the cookies without `Secure`. The deploy never sets it on its own, because on a host that publishes the app port beyond itself it would let any client forge `X-Forwarded-For`. A product created with CLI 1.28.0 or later has `SPLENT_TRUSTED_PROXIES=1` in its template and never sees the warning. An explicit `SPLENT_TRUSTED_PROXIES=0`, for a deployment with nothing in front, silences it.

### HTTPS and cookies

Every cookie the app sets is `Secure`, sent over HTTPS only, when the request arrived over HTTPS, and not when it arrived over plain HTTP (see [Cookies](/framework/configuration#cookies)). Behind the usual TLS proxy the app knows the request was HTTPS once `SPLENT_TRUSTED_PROXIES` is set, which the template of a product created with CLI 1.28.0 or later already does (an older one gets the warning above). A deployment served over plain HTTP needs nothing either, people sign in as they would anywhere else. `SPLENT_COOKIE_SECURE=true` in `deploy/.env` forces `Secure` on every cookie, and `false` never sets it.

### Running a published image
{: #running-a-published-image }

The web service of the bundle runs `${SPLENT_IMAGE:-<image>}`, and `product:build` chooses `<image>`.

- When the product's releases publish an image, it is the `stable` tag of the first registry the product lists, the forge's own by default, as in `git.splent.io/my-org/my_first_app:stable`. `deploy/.env.example` also sets `SPLENT_IMAGE` to that image as a live line marked `# user-tunable`, since the [autodeploy](/foundations/continuous-delivery#automatic-deployment) agent reads it too. The bundle then carries `docker-compose.build.yml` for a host that wants to build the image from the repository instead.
- Otherwise, for a product that has not been released yet, it is `<product>:<version>`, and the web service has a `build:` entry that builds it from the repository, with `..` as context and `docker/Dockerfile.<product>.prod` as Dockerfile.

The `stable` tag is the one to follow, since it moves only when [`product:release`](/cli/product/release#the-stable-tag) publishes. To run another image, set `SPLENT_IMAGE` in `deploy/.env`. The operator owns that line, so it stays across deploys.

```
SPLENT_IMAGE=git.splent.io/my-org/my_first_app:stable
```

`--image REF` runs `REF` for one deploy without touching `deploy/.env`. The deploy hands it to Compose as `SPLENT_IMAGE` in the environment, and Compose prefers the shell environment over the env file when it fills in the compose file. [`product:derive --prod`](/cli/product/derive) passes `--image <product>:latest`, so it rehearses the image [`product:build`](/cli/product/build) just made in the workspace rather than the last one a release published.

When the image to run names a registry image, which is any value with a `/`, every deploy pulls it before starting the containers. Compose only pulls an image it does not have, so without the pull a host that already ran an older build of the same tag would start that one again.

```
  image    pulling git.splent.io/my-org/my_first_app:stable
  deploying my_first_app (prod)...
```

A pull that fails stops the deploy with exit 1, before any container is started or replaced. It prints the last lines Docker wrote, up to five.

```
  Could not pull git.splent.io/my-org/my_first_app:stable.
    <the last lines of the docker compose output>
  Check SPLENT_IMAGE in deploy/.env, and docker login to that registry when the image is private.
```

The deploy never logs into a registry itself. For a private image, run `docker login <registry host>` on the host once.

### Failed logins

A product with the auth feature counts failed logins on its login form and refuses a caller who has made too many. The counts live in the product's database, in the table `auth_throttle_failure`, so every gunicorn worker of every container shares one count. Each worker used to count on its own, and seventeen workers gave a guesser seventeen budgets.

Only wrong credentials are counted. The right password on an account that is not active yet counts for nothing. Three budgets are kept, all over the same window.

| Budget | Counts the failures of | Checked |
|--------|------------------------|---------|
| Address | one client address against one account | before the password is verified |
| Account | one account from every address together | only after the credentials turned out wrong |
| Source | one client address against every account together | before the password is verified |

The order is what keeps the throttle from becoming a way to lock someone out. The account budget is the one a stranger could fill for somebody else's account, so it is consulted only once the password has already been found wrong. Whoever types the right password gets in, however much noise a stranger has made against their account. The address and source budgets are checked first, because verifying a password is the work worth refusing, and only failures from that same address spend them, so a guesser spends them on themselves. A successful login clears the address and account budgets. The source budget stays, so someone spraying one password over many accounts cannot reset it by logging in to an account of their own. Once it is spent it refuses everyone behind that address, right password or not, which is why its default sits far above what a campus or office behind one address gets wrong.

An account is counted however its address is spelled. The database compares addresses under its collation, and MariaDB's ignores case, accents and full-width letters, so `ÜSER1@example.com` logs in to the account of `user1@example.com`. The budgets count against the account the database finds, never against the typed text, so another spelling brings no fresh budget. An address no account holds is counted as typed, normalised (NFKC) and casefolded.

Nothing the caller typed is stored. Each row holds an HMAC-SHA256 of what it counts against, keyed by the product's `SECRET_KEY`, and the moment it leaves its window. The writes that follow remove the expired rows, so no cron job is needed.

A refusal is the login form again with status `429`, a `Retry-After` header and the message `Too many failed attempts. Wait a few minutes and try again.`

| Variable | Default | Meaning |
|----------|---------|---------|
| `AUTH_LOGIN_MAX_ATTEMPTS` | 10 | Failed logins from one address against one account in a window |
| `AUTH_LOGIN_MAX_ACCOUNT_ATTEMPTS` | 50 | Failed logins against one account from every address in a window |
| `AUTH_LOGIN_MAX_ADDRESS_ATTEMPTS` | 200 | Failed logins from one address against every account in a window |
| `AUTH_LOGIN_WINDOW_SECONDS` | 900 | The window all three are counted over, in seconds |

Setting one of the three budgets to `0` turns that check off. A value that is blank, negative or not a whole number falls back to the default, so a typo in an env file neither stops the app nor takes the throttle away. The defaults are chosen for a campus or an office where hundreds of people share one public address. Ten failures in fifteen minutes is more than anyone needs to remember their own password, and it holds a single guesser to forty attempts an hour against one account. Two hundred is a lab of a hundred people each mistyping twice in the same quarter of an hour. A product behind one very large NAT, such as a whole university leaving through one address, may want `AUTH_LOGIN_MAX_ADDRESS_ATTEMPTS` higher.

To change one, declare it in the product's `[tool.splent.config]` (see [Feature settings](/foundations/feature-settings)), then run [`product:build`](/cli/product/build), which writes it to `deploy/.env.example`, and `product:deploy`, which brings it into `deploy/.env`. A value typed only into `deploy/.env` stays on that host, since the deploy [keeps every value you changed](#environment-sync-strategy), but no template carries it, so a host that starts from `deploy/.env.example` does not get it.

The client address is the one the app sees. Behind a reverse proxy that is the proxy itself unless `SPLENT_TRUSTED_PROXIES` is set (see [the trusted proxies warning](#the-trusted-proxies-warning)). Without it every visitor shares the proxy's address, so the source budget is spent by everyone together, and once two hundred failed logins have come in within fifteen minutes nobody can sign in until slots free up.

#### The table and its migration

The migration `auth0003_throttle` creates `auth_throttle_failure`. It ships with auth v1.19.0 and needs no decision, since nothing is backfilled. In production the container applies the migrations when it starts, so a deploy of an image with the new auth creates the table by itself. In development run `splent db:upgrade`.

#### When the table is missing

The login never fails because of the throttle. Until the table exists (an image started before its migration ran, or a product nobody has migrated yet), and whenever the database does not answer, each worker counts failed logins in its own memory, as it did before, with at most ten thousand counters per worker. The log says so once.

```
The login throttle cannot find the auth_throttle_failure table (<error>), so each worker counts failed logins on its own until it exists. Run splent db:upgrade.
```

Only a table that is really missing sends you to `db:upgrade`. Any other database error (a lock conflict, a dropped connection) is reported as `could not reach` the table, without that advice. As soon as the database answers again the throttle counts in the table again and logs `The login throttle counts in the auth_throttle_failure table again.`, and a later fallback is reported again.

#### API tokens

The token endpoint of the apikeys feature, `POST /api/v1/auth/tokens`, takes a password too. It counts in the same table, through auth's throttle, with the same three budgets in the same order and the same rule for spellings, but with buckets and settings of its own, so failures on one never spend the budget of the other. As on the login form, the budget of one address against every account is checked before the password, spent by every wrong credential and never cleared, so issuing a token resets only the address and account budgets and a caller spraying one password over many accounts cannot reset it with a token of their own. A refusal is a JSON `429` with the code `rate_limited` and a `Retry-After` header, and no token is issued.

| Variable | Default | Meaning |
|----------|---------|---------|
| `APIKEYS_MAX_LOGIN_ATTEMPTS` | 5 | Failed attempts from one address against one account in a window |
| `APIKEYS_MAX_ACCOUNT_ATTEMPTS` | 20 | Failed attempts against one account from every address in a window |
| `APIKEYS_MAX_ADDRESS_ATTEMPTS` | 200 | Failed attempts from one address against every account in a window |
| `APIKEYS_LOGIN_WINDOW_SECONDS` | 300 | The window, in seconds |
| `APIKEYS_THROTTLE_MAX_KEYS` | 10000 | Counters one worker keeps while auth's table is missing |

apikeys needs an auth that ships the shared throttle and `auth0003_throttle`, so v1.19.0 or later. Release auth first and pin the two together. With an older auth the app stops at startup on an `ImportError`.

### Redeploying a product built before framework 1.18.0

The image installs the framework version [`[tool.splent.runtime]`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) pins in `pyproject.toml`, which `product:build` takes from the workspace's `splent_framework` checkout. A product that was running before framework 1.18.0 therefore picks up its production defaults the next time it is built and deployed. Each one is a safer default, and each one can change what an existing deployment does. Check these before redeploying.

- **Cookies.** Every cookie becomes `Secure` when the request arrived over HTTPS. Behind a TLS proxy that takes `SPLENT_TRUSTED_PROXIES`, without which the app never sees the `https`. A deployment reached over plain HTTP keeps signing people in with no setting. See [Cookies](/framework/configuration#cookies).
- **Large uploads.** Request bodies are capped at 16 MB. A product whose features take bigger files, such as an import of a whole site or a media library, raises `MAX_CONTENT_LENGTH` in its `config.py` or in `deploy/.env`. See [Request size](/framework/configuration#request-size).
- **Pages embedded by another site.** `X-Frame-Options` is `SAMEORIGIN`, so another site can no longer show the product in a frame. Set `SPLENT_FRAME_OPTIONS=off` if one has to. See [Security headers](/framework/configuration#security-headers).
- **Embedded maps and devices.** The Permissions-Policy turns off geolocation, camera, microphone, payment and USB, so an embedded map loses its location button. Allow what a page needs with `SPLENT_PERMISSIONS_POLICY`.
- **HSTS.** Once `SPLENT_TRUSTED_PROXIES` is set and the proxy reports `https`, every response tells browsers to use HTTPS for that host name for a year. Make sure the name will stay on HTTPS, or lower `SPLENT_HSTS_MAX_AGE` first, since a browser that has seen the header refuses plain HTTP until it expires.
- **The forbidden page.** A product created with an older CLI still has its own `templates/403.html`, which wins over the framework page and has no sidebar. Delete it to get the [framework page](/framework/application-initialization#forbidden-page), unless the product changed it on purpose.

### A deployment made before the bundle

A product built before the bundle kept its deploy files in `docker/`, as `docker-compose.deploy.yml`, `.env.deploy.example`, `features/` and the operator's `.env.deploy`. The next `product:build` writes the bundle into `deploy/` and removes the three generated ones from `docker/`. It never touches `docker/.env.deploy`, which holds the passwords the running database was created with. The next `product:deploy`, or `product:env --merge --prod`, moves that file to `deploy/.env` with every value in it, as described in the first step [above](#description), and from then on the deployment's settings live in `deploy/.env`.

The deployment keeps its data. The bundle names its project `<product>_deploy`, the project earlier deploys ran under, so the named volumes keep their names. Its services now meet on the project's own network, `<product>_deploy_default`, which Compose creates, instead of the product's external network.

An older product also needs the new production Dockerfile, because the old one copies `splent_framework/` from a build context that is now the product alone, or installs `docker/requirements.prod.txt`, which the build replaced with [`[tool.splent.runtime]`](/cli/product/build#toolsplentruntime-in-pyprojecttoml). `product:build` stops before the image while the Dockerfile is the old one. `splent product:sync-template <product> --docker` brings the current one and its ignore file. Then make sure the product's `.gitignore` does not leave out `deploy/`, `docker/requirements.lock`, `splent.contracts.json` or `docker/spl/`. `product:build` warns when it does, and [`product:release`](/cli/product/release) refuses to run.

---

### The CLI while production is deployed

While the product is deployed (`SPLENT_ENV=prod` in `docker/.env`), the CLI builds the **production** app. It reads `deploy/.env` over `docker/.env` (or `docker/.env.deploy`, for a deployment that has not been moved yet), so it has the production `SECRET_KEY` and the production database settings, and a command that builds the app puts the CLI container on the bundle's network, `<product>_deploy_default`, where the production database answers. That is what lets a feature's own commands work on the deployment exactly as in development, for instance creating the first user of a database that starts empty.

```
splent feature:auth create-user admin@example.com --role admin
```

Commands that rewrite or invent data, [`db:seed`](/cli/database/seed), [`db:reset`](/cli/database/reset) and [`db:rollback`](/cli/database/rollback), refuse to run against production and say how to go back to development. Inside the production image itself, the entrypoint still seeds when `RUN_DB_SEED=true` is set in `deploy/.env`. If `deploy/.env` is missing while the product is marked as deployed, commands that build the app say so instead of failing with a traceback.

### File ownership

The CLI runs as root in its container. `product:build` gives `deploy/` to the owner of the product directory and writes every file in it as that owner. `deploy/.env`, `deploy/.env.base` and the `docker/.env` a deploy marks as prod are written as the owner of their directory, so they stay editable from the host.

`deploy/.env` holds secrets, so it is written with mode 0600, and so is `deploy/.env.base`. A file that an earlier version left world readable is tightened on the next deploy. The `deploy/.env.bak` that `product:env --merge --prod` leaves next to it is never more readable than 0600.

---

## Workflow

Typical deployment flow from a workspace.

```
splent product:build
splent product:deploy
splent feature:auth create-user admin@example.com --role admin   # first deploy only
```

On a host without SPLENT, `git pull` and `docker compose up -d` in `deploy/` take the place of the first two (see [the deploy bundle](#the-deploy-bundle)).

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- You must run `splent product:build` before deploying, so that `deploy/.env.example` and `deploy/docker-compose.yml` exist.

---

## CI/CD example

```bash
export MARIADB_PASSWORD=secret
export MARIADB_ROOT_PASSWORD=rootsecret
splent product:build
splent product:deploy --ci
```

In `--ci` mode, every value still missing in `deploy/.env`, empty and marked `# required` or still `<SET>`, is resolved from the system environment variable of the same name. `SECRET_KEY` is always generated. Any other missing value the environment does not set gets the default the interactive deploy would have offered. That is a random value for a key ending in `_PASSWORD`, `_SECRET` or `_ROOT_PASSWORD` (`AUTODEPLOY_SECRET`, for instance), and `<product>_db`, `<product>_db_user` or `<product>_db_test` for the database names. Each generated value is reported as `secret   <KEY> generated`. A variable with no possible default, a mail host or a key issued by a third party, fails the command with an error listing the missing names. Before CLI 1.29.0 only `SECRET_KEY` was generated, so a feature that ships a secret stopped every unattended deploy.
