---
layout: default
title: feature:discard
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/discard
nav_order: 10
---

# feature:discard
{: .no_toc }

Delete the editable (non-versioned) copy of a feature from the local cache.

---

## Usage

```
splent feature:discard <feature_name> [--namespace <namespace>]
```

### Example

```
splent feature:discard notepad
```

With explicit namespace.

```
splent feature:discard notepad --namespace splent_io
```

---

## Description

This command does the following.

- Removes only the editable feature folder from `.splent_cache`.
- Scans all products in the workspace to detect if any product depends on the feature in editable mode (no `@version`).
- If the feature is in use, asks for confirmation before deleting.
- Keeps all versioned snapshots (`feature@version`) intact.

This is intended to clean up local development copies safely.

{: .warning }
The command only looks for the editable copy at `.splent_cache/features/<namespace>/<feature_name>/`, the pre-workspace-root location. Editable features created by `feature:create`, `feature:unlock` or `feature:install --editable` live at the workspace root (`<workspace>/<feature_name>/`) and are reported as *No editable folder found*.

---