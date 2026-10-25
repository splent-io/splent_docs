---
layout: default
title: apikeys
parent: Feature catalog
permalink: /catalog/apikeys
feature: splent_feature_apikeys
---

# apikeys
{: .no_toc }

Developer API tokens, and the only place in a product where a password is exchanged for a credential a machine can carry. It owns tokens and nothing else: the features that guard routes with a token register the scopes they check, and credentials are checked through auth's `AuthenticationService`.

- **Package** [`splent-io/splent_feature_apikeys`](https://git.splent.io/splent-io/splent_feature_apikeys)
- **Requires** auth 1.25.0 or later
- **Works with** mail, for the expiry notices
- **In the OpenHubs line** optional, in `identidad`. [dataset_api](/catalog/dataset-api) requires it, and so does dataset in version 9 of the model, while it carries the REST API

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Tokens

A token looks like `splent_<64 hex characters>`. `ApiToken` keeps its sha256, never the plaintext, and its first 15 characters, indexed, so verifying is one lookup. `ApiTokenService.mint(user, name, scopes, ttl_days=...)` returns the plaintext once, and nothing can produce it again.

| | |
|---|---|
| Life | `APIKEYS_DEFAULT_TTL_DAYS` when none is asked, at most `APIKEYS_MAX_TTL_DAYS`. One that never expires only where `APIKEYS_ALLOW_NO_EXPIRY` |
| How many | At most `APIKEYS_MAX_ACTIVE_TOKENS` usable tokens an account, `TooManyTokens` past it (a 409 on the endpoint) |
| Where it travels | `Authorization: Bearer <token>`, or raw in a header of `APIKEYS_HEADER_ALIASES` such as `X-API-Key` |
| A scope that writes | Only for an account that [may act sensitively](/catalog/auth#accounts-carried-over), `EmailUnconfirmed` (a 403) for one carried over that has not confirmed its address |

## Scopes

A scope belongs to the feature that checks it, which registers it from its `init_feature` with the label the token form shows.

```python
from flask_babel import lazy_gettext as _l
from splent_io.splent_feature_apikeys.scopes import register_api_scope


def init_feature(app):
    register_api_scope("read_reports", _l("Read the published reports"))
    register_api_scope("write_reports", _l("Publish and withdraw reports"), default=False)
```

A scope that lets a token change things is registered with `default=False`, so a token gets it only when its creator asks. apikeys registers `read_spl` and `write_spl`, the scopes of the SPLENT CLI. `APIKEYS_SCOPES` narrows what the product hands out and `APIKEYS_DEFAULT_SCOPES` what a token gets when nobody chooses; the token form, `POST /api/v1/auth/tokens` and `mint` all read them, and a token keeps the scopes it was minted with.

A scope can be an **alias** of others, the name an older API gave what a feature now splits (`alias_of=[...]`): a token that carries it has every scope it stands for, a caller that asks for it is granted them, and a product setting that names it names them. It is never offered on the form. [dataset_api](/catalog/dataset-api) keeps the two scopes of uvlhub 2.12's keys this way.

## Limiting a token

A feature registers a kind of resource a token can be limited to, with the choices an account has, and asks whether a token reaches one as it acts:

```python
from splent_io.splent_feature_apikeys.resources import register_api_resource, token_allows

register_api_resource("dataset", _l("Datasets"), choices=lambda user: [(4, "My model")])

if not token_allows(g.api_token, "dataset", dataset.id):
    ...
```

The token form lists the choices under "Limit it to", and `POST /api/v1/auth/tokens` takes `"resources": {"dataset": [4]}`, each one of the account's own. A token limited to none reaches whatever its owner does. The rows are in `api_token_resource`, and go with their token.

## Guarding a route

```python
from splent_io.splent_feature_apikeys.decorators import require_token


@some_bp.route("/api/v1/spls", methods=["POST"])
@require_token("write_spl")
def publish():
    g.api_user    # the owner
    g.api_token   # the presenting token
```

`resolve_token(scope)` does the same for a route where a token is one of several ways in. `require_token(scope, public=True)` lets a caller without a token through as nobody (`g.api_user` is None), counted per address in auth's shared table: past `APIKEYS_PUBLIC_READS_PER_MINUTE` it is answered 429 `rate_limited`, and 0 asks every caller for a token. A token that is presented is checked as on any route.

| Method | Path | Auth |
|--------|------|------|
| `POST` | `/api/v1/auth/tokens` | Email and password, throttled on three budgets in auth's shared table |
| `GET` | `/api/v1/auth/whoami` | Bearer token |
| `DELETE` | `/api/v1/auth/tokens/current` | Bearer token |

A revoked token is refused with 403, the code `token_revoked` and a `reason`. `/developer/tokens` lists an owner's tokens with a "Revoke all", and `/admin/tokens` lets an administrator find an account and revoke its tokens.

## Lifecycle

A token outlives neither the password it was issued under nor the account being switched off. auth announces both from the database session (`user-password-changed`, `user-disabled`), and apikeys revokes the account's tokens in the same transaction, with the reason, for what `APIKEYS_REVOKE_ON` names. A [service account](/framework/signals#service-accounts) keeps its tokens on both, and an account that is deleted takes its tokens with it.

`notify-expiring` mails each owner once per threshold of `APIKEYS_EXPIRY_NOTICE_DAYS`, claiming each notice in the database first so two runs never send it twice, and `purge` deletes what was revoked or expired more than `APIKEYS_PURGE_AFTER_DAYS` ago. Neither runs by itself.

```
40 3 * * * docker exec -u splent <product>_web_deploy splent feature:apikeys notify-expiring
50 3 * * 0 docker exec -u splent <product>_web_deploy splent feature:apikeys purge
```

`import_token` stores a key another system issued so it keeps working, revoked already when it has no scope or has gone unused too long; a migration without an app computes the same row with `services.imported_token_fields`.

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `APIKEYS_DEFAULT_TTL_DAYS` | int | `90` | derivation | Days a key issued without an explicit expiry is good for. From `1` to `365`. |
| `APIKEYS_MAX_TTL_DAYS` | int | `365` | derivation | The longest life a token may be given, in days. Not below APIKEYS_DEFAULT_TTL_DAYS. From `1` to `365`. |
| `APIKEYS_ALLOW_NO_EXPIRY` | bool | `false` | derivation | Whether a token may be issued that never expires. |
| `APIKEYS_EXPIRY_NOTICE_DAYS` | list of int | `[30, 7]` | derivation | Days before a token expires its owner is mailed, once per threshold. Empty mails nothing. |
| `APIKEYS_MAX_ACTIVE_TOKENS` | int | `50` | derivation | Tokens one account may hold that are neither revoked nor expired. 0 turns the cap off. At least `0`. |
| `APIKEYS_PURGE_AFTER_DAYS` | int | `90` | deploy | Days a revoked or expired token is kept before the purge command removes it. At least `1`. |
| `APIKEYS_REVOKE_ON` | list | `["password_changed", "account_disabled"]` | derivation | What happening to an account revokes its tokens. Items among `password_changed`, `account_disabled`. |
| `APIKEYS_MAX_LOGIN_ATTEMPTS` | int | `5` | deploy | Failed exchanges allowed from one address against one account in a window. At least `0`. |
| `APIKEYS_LOGIN_WINDOW_SECONDS` | int | `300` | deploy | The window the three budgets are counted over, in seconds. At least `1`. |
| `APIKEYS_MAX_ACCOUNT_ATTEMPTS` | int | `20` | deploy | Failed exchanges allowed against one account from every address together. At least `0`. |
| `APIKEYS_MAX_ADDRESS_ATTEMPTS` | int | `200` | deploy | Failed exchanges allowed from one address against every account together. At least `0`. |
| `APIKEYS_THROTTLE_MAX_KEYS` | int | `10000` | deploy | Counters one worker holds while auth's shared table is missing. At least `1`. |
| `APIKEYS_MAX_BODY_BYTES` | int | `8192` | deploy | Largest body accepted on the token endpoints, in bytes. At least `1`. |
| `APIKEYS_PUBLIC_READS_PER_MINUTE` | int | `60` | deploy | Calls a client without a token may make each minute from one address to the public routes. 0 asks every caller for a token. From `0` to `100000`. |
| `APIKEYS_SCOPES` | list | `[]` | derivation | The registered scopes this product hands out. Empty offers every one. |
| `APIKEYS_DEFAULT_SCOPES` | list | `[]` | derivation | What a token gets when its creator does not choose. Empty grants the offered scopes registered as a default. |
| `APIKEYS_HEADER_ALIASES` | list | `[]` | derivation | Request headers besides Authorization: Bearer that carry the raw token. Matches `` [A-Za-z0-9!#$%&'*+.^_`\|~-]+ ``. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:apikeys notify-expiring` | Mail the owners of tokens about to expire (APIKEYS_EXPIRY_NOTICE_DAYS). |
| `splent feature:apikeys purge` | Remove the tokens revoked or expired more than APIKEYS_PURGE_AFTER_DAYS ago. |
| `splent feature:apikeys revoke-all EMAIL` | Revoke every token of ANY account, by email. |

## See also

- [auth](/catalog/auth), whose signals revoke tokens.
- The [README](https://git.splent.io/splent-io/splent_feature_apikeys) for the menus, the developer links slot and the importing of uvlhub 2's keys.
