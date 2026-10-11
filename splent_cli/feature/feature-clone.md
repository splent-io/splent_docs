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

Clones a released version of a feature from the forge into the local cache, `.splent_cache`, as a read-only snapshot. It adds the feature to no product. [`feature:attach`](/cli/feature/attach) runs it for you when a version is missing.

---

## Example

```bash
splent feature:clone splent_io/splent_feature_notepad@v1.2.7
```

Without `@<version>` it clones the latest semver tag.

```bash
splent feature:clone splent_io/splent_feature_notepad
```

The snapshot lands in `<workspace>/.splent_cache/features/<namespace>/<repo>@<version>/`.

---

## What it does

1. Picks the version. Without one it looks up the latest semver tag on the forge, and a repository with no tags, or one it cannot reach, is an error.
2. Clones that tag or branch from the configured forge (`git.splent.io` by default). The namespace is tried as written, then with `_` turned into `-`, so `splent_io/...` finds the repository under the `splent-io` organisation.
3. Makes the snapshot read-only.

When the repository is reachable but the version does not exist, it warns and clones the default branch instead.

## Authentication

SSH first, then HTTPS, decided per repository from the real clone result, so a key that cannot read one repository does not block the HTTPS fallback.

| Situation | Transport |
|-----------|-----------|
| SSH works | The forge's SSH URL, `ssh://git@git.splent.io:2223/<org>/<repo>.git` on the default forge |
| SSH fails, `SPLENT_FORGE_TOKEN` set | HTTPS with the token, sent per command as an HTTP header scoped to the forge host, never in the URL, `.git/config` or the command line. `GITHUB_TOKEN` is read when `SPLENT_FORGE_TOKEN` is unset |
| SSH fails, no token | Anonymous HTTPS, for public repositories |

When SSH fails it prints `SSH could not reach the repo, trying HTTPS...`. Each attempt gives up when a transfer stays below 1000 bytes/s for 30 seconds, or after 600 seconds, and the next one is tried.

## Special cases

- **No transport reaches the repository.** The clone fails with this hint, naming `GITHUB_TOKEN` instead when the forge is github.com.
  ```
  ❌ Repository '<namespace>/<repo>' not found or not accessible (tried SSH and HTTPS).
  Check your network, that the repo exists, and that you have read access: an SSH key authorised for the repo, or a SPLENT_FORGE_TOKEN with read scope in your .env.
  ```
- **The snapshot is already cached.** It prints `Folder already exists: <path>` and clones nothing.
