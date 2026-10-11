---
layout: default
title: logout
command: logout
parent: Marketplace
grand_parent: SPLENT CLI
permalink: /cli/marketplace/logout
nav_order: 4
---

# logout
{: .no_toc }

Revokes the stored marketplace token on the server and removes it from this machine. Revoking is best effort and removing is guaranteed, so a marketplace that is down never leaves a token stuck on your laptop.

---

## Example

```
splent logout

  Token revoked on the server.
  Logged out of https://marketplace.splent.io
  Removed the stored token from /workspace/.splent/credentials.json
```

## Options

| Option | Description |
|--------|-------------|
| `--registry URL` | The marketplace to log out of. Defaults to `SPLENT_MARKETPLACE_URL`, then `https://marketplace.splent.io`. |

---

## What it does

1. Revokes the token on the server. When that fails for a reason other than a dead token, it says so and asks you to remove the token from the marketplace by hand if it is still listed.
2. Removes the entry for that registry from the store, whatever step 1 did. Other registries are left alone.

Having nothing stored is not an error, so scripts can call `logout` every time.

## Special cases

- **A token from `SPLENT_MARKETPLACE_TOKEN`.** The CLI does not own it, so it is reported, not revoked. Until you unset the variable, the next command is still authenticated. The line drops `still` when nothing was stored.
  ```
    A token is still coming from SPLENT_MARKETPLACE_TOKEN. Unset it to finish logging out.
  ```
- **A store that is not valid JSON, or has an unexpected layout.** `logout` resets the whole store and exits 0. That drops the token of every registry, and nothing can be revoked.
  ```
    The credential store at /workspace/.splent/credentials.json is not valid JSON. Delete the file and run splent login again.
    The unreadable credential store at /workspace/.splent/credentials.json was reset.
    This removed the stored token of every registry, not only https://marketplace.splent.io.
    Nothing could be revoked on the server. Revoke any token still listed there from the marketplace.
  ```
- **A store it cannot read**, for example one written as root from the CLI container. It is never overwritten, and the command exits 1. It also exits 1 when the store cannot be rewritten.
  ```
    Could not read the credential store at <path> (<reason>). Check the file permissions, or set SPLENT_CREDENTIALS to another path.
  ```

## See also

- [`login`](/cli/marketplace/login) logs in and stores the token.
- [`whoami`](/cli/marketplace/whoami) shows which credential is in use.
