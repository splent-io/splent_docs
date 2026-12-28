---
layout: default
title: whoami
command: whoami
parent: Marketplace
grand_parent: SPLENT CLI
permalink: /cli/marketplace/whoami
nav_order: 3
---

# whoami
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`whoami` shows who you are on the SPLENT marketplace and which token the CLI is using. Run it when a publish is refused, or when CI and your machine disagree.

```bash
splent whoami
```

```
  Registry   https://marketplace.splent.io (default)
  Identity   dev@example.com
  Scopes     read_spl, write_spl
  Token      splent-cli@laptop
  Expires    2026-10-26T10:00:00+00:00 (in 90 days)
  Source     file /workspace/.splent/credentials.json
```

| Line | Shows |
|------|-------|
| Registry | The marketplace and who chose it, `--registry`, `SPLENT_MARKETPLACE_URL` or `default`. Each registry has its own token |
| Source | Where the token came from, the credential file or `SPLENT_MARKETPLACE_TOKEN`, which always wins |

It exits 0 only when the marketplace confirms who you are.

---

## When the marketplace does not answer

```
  Marketplace unreachable at https://marketplace.splent.io
  Connection refused
  You are still logged in locally, this is not a logout.

  Registry   https://marketplace.splent.io (default)
  Identity   dev@example.com (cached)
  ...
```

Your token is kept. It shows the identity it saved last time and exits 1. A rate limit is reported the same way, with how long to wait. A token from `SPLENT_MARKETPLACE_TOKEN` has no cached identity.

---

## Reference

| Option | Description |
|--------|-------------|
| `--registry URL` | The marketplace to ask. Defaults to `SPLENT_MARKETPLACE_URL`, then `https://marketplace.splent.io` |

| What you see | What it means |
|--------------|---------------|
| `Not logged in to <url>` | No token for this registry. Run [`login`](/cli/marketplace/login) |
| `Your marketplace token has expired.` or `... was revoked on the server.` | The stored token is removed. Log in again |
| `The token comes from SPLENT_MARKETPLACE_TOKEN, so unset or replace it there.` | The marketplace refused the token in the environment. The CLI never removes that one |
