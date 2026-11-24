---
layout: default
title: feature:clone
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/clone
nav_order: 2
---

# feature:clone
{: .no_toc }

## Introduction

`feature:clone` copies a released version of a feature from the forge into `.splent_cache`, as a read-only snapshot. It adds the feature to no product, and [`feature:attach`](/cli/feature/attach) runs it for you when a version is missing.

```bash
splent feature:clone splent-io/splent_feature_notepad@v1.2.7
```

```
⬇️ Cloning splent-io/splent_feature_notepad@v1.2.7
✅ Feature 'splent-io/splent_feature_notepad@v1.2.7' cloned successfully (ssh://git@git.splent.io:2223/splent-io/splent_feature_notepad.git).
🔒 Cached (read-only) at: /workspace/.splent_cache/features/splent_io/splent_feature_notepad@v1.2.7
```

A namespace written `splent_io` works too. It is tried as written, then with `_` turned into `-`.

---

## Cloning the latest release

```bash
splent feature:clone splent-io/splent_feature_notepad
```

Without `@<version>` it looks up the latest semver tag on the forge. A repository with no tags, or one it cannot reach, is an error.

When the repository is reachable but the version you asked for does not exist, it warns `Version '<v>' not found. Cloning default branch instead.`

---

## How it connects

It tries SSH first, then HTTPS, for each repository.

| Situation | Transport |
|-----------|-----------|
| SSH works | The forge's SSH URL, `ssh://git@git.splent.io:2223/<org>/<repo>.git` on the default forge |
| SSH fails, `SPLENT_FORGE_TOKEN` set | HTTPS with the token, sent as a header for the forge host, never written to the URL or `.git/config` |
| SSH fails, no token | Anonymous HTTPS, for public repositories |

`GITHUB_TOKEN` is read when `SPLENT_FORGE_TOKEN` is unset. On a machine with no SSH key, such as a CI runner, set `SPLENT_CLONE_TRANSPORT=https` to skip SSH.

A host that refuses this machine's key (`Permission denied (publickey)`), or that SSH cannot connect to, refuses every repository on it. The command says so once and clones the rest of its repositories over HTTPS without asking SSH again. A key the host accepts but that cannot read one repository is still decided per repository.

{: .note }
> An attempt gives up when a transfer stays below 1000 bytes/s for 30 seconds, or after 600 seconds, and the next one is tried.

---

## Reference

| Argument | Description |
|----------|-------------|
| `FULL_NAME` | `<namespace>/<repo>`, with an optional `@<version>` |

| Message | What to do |
|---------|------------|
| `Repository '<ns>/<repo>' not found or not accessible (tried SSH and HTTPS).` | Check the name, your network and your access, an SSH key or a `SPLENT_FORGE_TOKEN` with read scope. Exits 1 |
| `Could not fetch tags for <ns>/<repo>.` | Give a version, or check that the repository has tags. Exits 1 |
| `Folder already exists: <path>` | The snapshot is already cached. Nothing is cloned |
| `Invalid format. Use <namespace>/<repo>[@version]` | Add the namespace |

---

## See also

- [`feature:attach`](/cli/feature/attach) pins a released version in the product.
- [`feature:fork`](/cli/feature/fork) forks a feature into your account.
- [`feature:delete`](/cli/feature/delete) removes a snapshot from the cache.
