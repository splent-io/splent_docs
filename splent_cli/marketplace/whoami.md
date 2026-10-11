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

Shows who this machine is on the SPLENT marketplace and which credential won. `SPLENT_MARKETPLACE_TOKEN` always takes precedence over the credential file, which is why CI and a laptop can behave differently, so the source line is always printed.

---

## Example

```
splent whoami

  Registry   https://marketplace.splent.io (default)
  Identity   dev@example.com
  Scopes     read_spl, write_spl
  Token      splent-cli@laptop
  Expires    2026-10-26T10:00:00+00:00 (in 90 days)
  Source     file /workspace/.splent/credentials.json
```

The registry line names who chose it, `--registry`, `SPLENT_MARKETPLACE_URL` or `default`.

## Options

| Option | Description |
|--------|-------------|
| `--registry URL` | The marketplace to ask. Defaults to `SPLENT_MARKETPLACE_URL`, then `https://marketplace.splent.io`. |

---

## What it does

1. Asks the marketplace who the token belongs to.
2. Refreshes the cached identity in the store. A failed refresh never fails the command.
3. Exits 0 only when the marketplace confirmed the identity. No usable credential, a rejected token or no answer exits non-zero.

## Special cases

- **Marketplace unreachable or rate limiting.** The stored credential is untouched. It says so and shows the cached identity, marked as cached.
  ```
    Marketplace unreachable at https://marketplace.splent.io
    Connection refused
    You are still logged in locally, this is not a logout.

    Registry   https://marketplace.splent.io (default)
    Identity   dev@example.com (cached)
    ...
  ```
- **A token from `SPLENT_MARKETPLACE_TOKEN`.** No cached identity is shown, since the file describes a different token.
- **A stored token refused as expired or revoked.** The entry is dropped, so the next command says "not logged in". A 429 never drops it, and neither does a token from the environment.

## See also

- [`login`](/cli/marketplace/login) logs in and stores the token.
- [`logout`](/cli/marketplace/logout) revokes and removes it.
