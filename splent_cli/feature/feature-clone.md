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

Clone a remote feature repository into the local SPLENT cache.

---

## Usage

```
splent feature:clone <namespace>/<repo>[@version]
```

### Examples

Clone latest version.

```
splent feature:clone splent_io/splent_feature_notepad
```

Clone specific tag.

```
splent feature:clone splent_io/splent_feature_notepad@v1.2.7
```

---

## Description

This command does the following.

- Clones a feature repository from the configured forge (`git.splent.io` by default).
- Stores it in `.splent_cache`, read-only.
- Uses the specified version (tag or branch). If the repository is reachable but that version does not exist, it warns and clones the default branch instead.
- If no version is provided, looks up the latest semver tag on the forge. A repository with no tags (or one it cannot reach) is an error.

The namespace is tried as written first and then with `_` turned into `-`, so `splent_io/...` finds the repository under the `splent-io` organisation.

The feature is not automatically added to any product.

---

## Authentication modes

The CLI tries SSH first. If SSH cannot reach the repository (no key loaded, agent not running, or no access), it falls back to HTTPS.

- **SSH available** → the forge's SSH URL (preferred), `ssh://git@git.splent.io:2223/<org>/<repo>.git` on the default forge
- **SSH unavailable + `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) set** → HTTPS authenticated with the token. git receives it per command as an HTTP header scoped to the forge host, so it never appears in the clone URL, in `.git/config` or on the command line.
- **SSH unavailable + no token** → anonymous HTTPS, which works for public repositories

The choice is made per repository from the real clone result, so an SSH key that cannot read one particular repository does not block the HTTPS fallback. When SSH fails, the command prints `SSH could not reach the repo, trying HTTPS...` and moves on.

Each attempt gives up when a transfer stays below 1000 bytes/s for 30 seconds, and after 600 seconds at most, and the next candidate is tried.

When no transport can reach the repository, the clone fails with this hint (`GITHUB_TOKEN` instead of `SPLENT_FORGE_TOKEN` when the forge is github.com).

```
❌ Repository '<namespace>/<repo>' not found or not accessible (tried SSH and HTTPS).
Check your network, that the repo exists, and that you have read access: an SSH key authorised for the repo, or a SPLENT_FORGE_TOKEN with read scope in your .env.
```

---

## Resulting location

```
<workspace>/.splent_cache/features/<namespace>/<repo>@<version>/
```
