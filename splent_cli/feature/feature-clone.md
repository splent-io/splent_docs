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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:clone` copies a released version of a feature from the forge into `.splent_cache`, as a read-only snapshot. No product changes. [`feature:attach`](/cli/feature/attach) runs it for you when a version is missing.

```bash
splent feature:clone splent-io/splent_feature_notepad@v1.2.7
```

```
⬇️ Cloning splent-io/splent_feature_notepad@v1.2.7
✅ Feature 'splent-io/splent_feature_notepad@v1.2.7' cloned successfully (ssh://git@git.splent.io:443/splent-io/splent_feature_notepad.git).
🔒 Cached (read-only) at: /workspace/.splent_cache/features/splent_io/splent_feature_notepad@v1.2.7
```

| You ask for | You get |
|-------------|---------|
| `<namespace>/<repo>@<version>` | That version |
| `<namespace>/<repo>` | The latest semver tag on the forge. No tags is an error |
| A version that does not exist | The default branch, with the warning `Version '<v>' not found. Cloning default branch instead.` |

---

## How it connects

It tries SSH first, then HTTPS, for each repository.

| Situation | Transport |
|-----------|-----------|
| SSH works | The forge's SSH URL, `ssh://git@git.splent.io:443/<org>/<repo>.git` on the default forge |
| SSH fails, `SPLENT_FORGE_TOKEN` set | HTTPS with the token, sent as a header for the forge host, never written to the URL or `.git/config` |
| SSH fails, no token | Anonymous HTTPS, for public repositories |

`GITHUB_TOKEN` is read when `SPLENT_FORGE_TOKEN` is unset.

On a machine with no SSH key, such as a CI runner, set `SPLENT_CLONE_TRANSPORT=https` to skip SSH. When a host refuses your key (`Permission denied (publickey)`) or cannot be reached over SSH, the command says so once and uses HTTPS for the rest of its repositories.

An attempt gives up after 600 seconds, or when the transfer stays below 1000 bytes/s for 30 seconds.

---

## Reference

| Argument | Description |
|----------|-------------|
| `FULL_NAME` | `<namespace>/<repo>`, with an optional `@<version>`. The namespace is tried as written, then with `_` turned into `-` |

| Message | What to do |
|---------|------------|
| `Repository '<ns>/<repo>' not found or not accessible (tried SSH and HTTPS).` | Check the name, your network and your access, an SSH key or a `SPLENT_FORGE_TOKEN` with read scope. Exits 1 |
| `Could not fetch tags for <ns>/<repo>.` | Give a version, or check that the repository has tags. Exits 1 |
| `Folder already exists: <path>` | Nothing. The snapshot is already cached |
| `Invalid format. Use <namespace>/<repo>[@version]` | Add the namespace |

---

## See also

- [`feature:fork`](/cli/feature/fork) forks a feature into your account.
- [`cache:clear`](/cli/cache/clear) removes a snapshot from the cache.
