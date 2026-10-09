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

Remove the stored SPLENT marketplace token and revoke it on the server.

---

## Usage

```
splent logout [--registry URL]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--registry URL` | Marketplace to log out of. Defaults to `SPLENT_MARKETPLACE_URL`, then `https://marketplace.splent.io`. |

---

## Description

Revoking on the server is **best effort**, deleting locally is
**guaranteed**. A marketplace that is down must not leave a token wedged
on the laptop, so a failed revoke is reported and the local delete happens
anyway. When the revoke fails for a reason other than a dead token, the
command tells you to remove it from the marketplace by hand if it is still
listed there.

Having nothing stored is not an error, so scripts can call `logout`
unconditionally.

Only the entry for that one registry is removed. Other registries in the
file are left alone.

```
splent logout

  Token revoked on the server.
  Logged out of https://marketplace.splent.io
  Removed the stored token from /workspace/.splent/credentials.json
```

### A store it cannot parse

A store that is not valid JSON, or has an unexpected layout, holds no
entry the command can find. The local delete is still guaranteed, so
`logout` resets the whole store and exits with code 0. That drops the
token of every registry at once, and nothing can be revoked on the
server.

```
  The credential store at /workspace/.splent/credentials.json is not valid JSON. Delete the file and run splent login again.
  The unreadable credential store at /workspace/.splent/credentials.json was reset.
  This removed the stored token of every registry, not only https://marketplace.splent.io.
  Nothing could be revoked on the server. Revoke any token still listed there from the marketplace.
```

A store that exists but cannot be read is never overwritten. That
happens with file permissions, for example a store written as root from
the CLI container. The command exits with code 1.

```
  Could not read the credential store at <path> (<reason>). Check the file permissions, or set SPLENT_CREDENTIALS to another path.
```

It also exits with code 1 when the store cannot be rewritten.

---

## The environment variable is not managed here

A token coming from `SPLENT_MARKETPLACE_TOKEN` does not belong to the CLI,
so it is reported rather than revoked.

```
  A token is still coming from SPLENT_MARKETPLACE_TOKEN. Unset it to finish logging out.
```

When nothing was stored for the registry the line reads `A token is coming from SPLENT_MARKETPLACE_TOKEN. Unset it to finish logging out.`, without `still`. Either way, until the variable is unset the next command is still authenticated.

---

## See also

- [`login`](/cli/marketplace/login). Authenticate and store the token
- [`whoami`](/cli/marketplace/whoami). Which credential is in use right now
