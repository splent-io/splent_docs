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

`logout` revokes your marketplace token on the server and removes it from this machine. If the server cannot be reached, the token is still removed locally.

```bash
splent logout
```

```
  Token revoked on the server.
  Logged out of https://marketplace.splent.io
  Removed the stored token from /workspace/.splent/credentials.json
```

With nothing stored it exits 0. [`whoami`](/cli/marketplace/whoami) shows which token is in use.

{: .warning }
> When the credential store is not valid JSON, or has an unexpected layout, `logout` resets the whole file and exits 0. That removes the token of every registry, and none can be revoked on the server. A store it cannot read, such as one written as root, is left alone and `logout` exits 1.

---

## Reference

| Option | Description |
|--------|-------------|
| `--registry URL` | The marketplace to log out of, as `http://localhost:5818`. The tokens of the others stay. Defaults to `SPLENT_MARKETPLACE_URL`, then `https://marketplace.splent.io` |

| What you see | What to do |
|--------------|------------|
| `A token is coming from SPLENT_MARKETPLACE_TOKEN. Unset it to finish logging out.` | Unset the variable. Until then you are still logged in. `logout` never revokes that token |
| `Could not revoke the token on the server, removing it locally anyway.` | Revoke it from the marketplace by hand if it is still listed there |
| `Could not read the credential store at <path> ...` | Fix the file's permissions, or set `SPLENT_CREDENTIALS` to another path |
