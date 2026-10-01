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
splent feature:clone splent_io/notepad
```

Clone specific tag.

```
splent feature:clone splent_io/notepad@v1.2.7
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
- **SSH unavailable + `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) set** → HTTPS with token
- **SSH unavailable + no token** → anonymous HTTPS, which works for public repositories

The choice is made per repository from the real clone result, so an SSH key that cannot read one particular repository does not block the HTTPS fallback.

---

## Resulting location

```
<workspace>/.splent_cache/features/<namespace>/<repo>@<version>/
```
