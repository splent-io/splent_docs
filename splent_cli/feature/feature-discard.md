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

Deletes the editable copy of a feature, the working copy at `<workspace>/<feature_name>/` that `feature:create`, `feature:unlock` and `feature:install --editable` put there. The versioned snapshots in `.splent_cache` stay. Unpushed commits in that copy are lost, so check `feature:git <feature> status` first.

---

## Example

```bash
splent feature:discard notepad
splent feature:discard notepad --namespace splent_io
```

## Options

| Option | Description |
|--------|-------------|
| `--namespace` | The feature's namespace. Defaults to `splent_io`. |

---

## What it does

1. Finds the editable copy at the workspace root. Without one it prints that there is nothing to discard.
2. Lists every product in the workspace that declares the feature without a version, and asks for confirmation when there is one.
3. Deletes the copy.

[Editable and pinned features](/foundations/editable-and-pinned) explains where each kind lives.

## Requirements

- A selected product (`SPLENT_APP`).
