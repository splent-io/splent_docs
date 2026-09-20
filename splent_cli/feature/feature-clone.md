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

- Clones a feature repository from GitHub.
- Stores it in `.splent_cache`.
- Uses the specified version (tag or branch).
- If no version is provided, fetches the latest tag (or `main`).

The feature is not automatically added to any product.

---

## Authentication modes

The CLI tries SSH first. If SSH is not available (no key loaded or agent not running), it falls back to HTTPS.

- **SSH available** → the forge's SSH URL (preferred)
- **SSH unavailable + `SPLENT_FORGE_TOKEN` set** → HTTPS with token
- **SSH unavailable + no token** → HTTPS read-only

---

## Resulting location

```
<workspace>/.splent_cache/features/<namespace>/<repo>@<version>/
```
