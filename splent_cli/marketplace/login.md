---
layout: default
title: login
command: login
parent: Marketplace
grand_parent: SPLENT CLI
permalink: /cli/marketplace/login
nav_order: 2
---

# login
{: .no_toc }

Logs in to the SPLENT marketplace and stores the token, the way `docker login` does. You need it only to publish SPL models with [`spl:publish`](/cli/spl/publish).

---

## Example

```
splent login --registry http://localhost:5818

  Logging in to http://localhost:5818

  E-mail: dev@example.com
  Password:

  Logged in to http://localhost:5818
  Identity   dev@example.com
  Scopes     read_spl, write_spl
  Token      splent-cli@laptop
  Expires    2026-10-26T10:00:00+00:00 (in 90 days)
  Stored in  /workspace/.splent/credentials.json (mode 0600)
```

In CI, pipe an existing token in. There is no `--token` option, since a secret in `argv` ends up in the shell history and the process table.

```
echo "$SPLENT_MARKETPLACE_TOKEN" | splent login --token-stdin
```

## Options

| Option | Description |
|--------|-------------|
| `--registry URL` | The marketplace. Defaults to `SPLENT_MARKETPLACE_URL`, then `https://marketplace.splent.io`. |
| `--token-stdin` | Read an existing token from stdin instead of prompting. |
| `--name LABEL` | The new token's label on the server. Defaults to `splent-cli@<hostname>`. Ignored with `--token-stdin`. |

---

## What it does

1. Asks for e-mail and password and exchanges them for an API token (`POST /api/v1/auth/tokens`, with a 90 day lifetime).
2. Checks the token with `whoami` before writing anything, so a dead credential is never stored.
3. Stores it for that registry, with the identity, scopes, token name and expiry it read back.

When a token it created cannot be checked or stored, it revokes that token on the server, best effort, and says so if the revoke fails too. A token passed with `--token-stdin` is never revoked.

```
  The token created for this login could not be revoked. Revoke it from the marketplace at <url> if it is listed there.
```

## Where the token is stored
{: #where-the-token-is-stored }

| Precedence | Path |
|------------|------|
| 1 | `SPLENT_CREDENTIALS`, when set. A relative path is resolved against the current directory |
| 2 | `<WORKING_DIR>/.splent/credentials.json`, when a workspace is visible |
| 3 | `~/.splent/credentials.json`, for a CLI installed from PyPI outside a workspace |

The store sits in the workspace because it is the only path that survives `make setup-rebuild`. The container's home directory is recreated empty on every rebuild, and `.splent_cache/` may be wiped by commands.

- The file is always written with mode 0600.
- The CLI sets the directory to 0700 and adds a `.gitignore` holding `*` only for the default `.splent` store or a directory it created. An existing directory named by `SPLENT_CREDENTIALS` is left as it is.
- There is one entry per registry URL. The URL is normalised first, so `https://marketplace.splent.io` and `https://marketplace.splent.io/` are one entry.
- The token is never printed, logged or passed on a command line.

## Environment

| Variable | Effect |
|----------|--------|
| `SPLENT_MARKETPLACE_URL` | The registry when `--registry` is not given. |
| `SPLENT_MARKETPLACE_TOKEN` | A token from the environment. It wins over the stored one, so `login` warns when it is set. |
| `SPLENT_CREDENTIALS` | The path of the credential store. |

## Registry URLs

A URL without a scheme gets `https`, except local targets, which get `http`. Local targets are `localhost`, an IP address such as `192.168.1.20:5818`, and a Docker service name with no dot such as `splent_marketplace_app_web:5000`. Inside `splent_cli_container` a local marketplace is `http://splent_marketplace_app_web:5000`, and on the host `http://localhost:5818`. They are two registries for the store.

A URL that cannot be used is refused before anything is sent, with exit code 1. That covers an empty URL, whitespace, a scheme other than `http` or `https`, a missing host, a user or password in the URL, and the cases below.

```
The marketplace URL has an invalid port ('<url>'). Use a number between 1 and 65535.
The marketplace URL is malformed ('<url>', <reason>).
The marketplace URL has an IPv6 address without brackets ('<url>'). Write it in brackets, for example http://[2001:db8::1]:5818.
```

Each is printed indented and followed by `  Pass a full URL with --registry, for example http://localhost:5818`.

---

## Special cases

| Situation | What you get |
|-----------|--------------|
| Wrong e-mail or password | The marketplace rejected that e-mail and password. |
| Account not activated yet | Accounts are created inactive until an administrator activates them. Your password is fine. |
| Token expired or revoked | Run `splent login` to get a new one. |
| Missing scope | The token is valid but not allowed to do that. |
| HTTP 429 | The marketplace is rate limiting this client, for instance after too many wrong passwords (see [API tokens](/cli/product/deploy#api-tokens)), with its `Retry-After` when sent. Never reported as a credential problem. |
| Marketplace unreachable | The URL is quoted back, with the container and host URLs above. |
| Publishing switched off | Reported apart from a server error, since retrying will not help. |

## See also

- [`whoami`](/cli/marketplace/whoami) shows who this machine is and which credential won.
- [`logout`](/cli/marketplace/logout) revokes and removes the stored token.
