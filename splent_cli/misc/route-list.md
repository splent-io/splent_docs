---
layout: default
title: route:list
parent: Utilities
grand_parent: SPLENT CLI
permalink: /cli/misc/route-list
nav_order: 1
---

# route:list
{: .no_toc }

List all routes registered by the Flask application.

---

## Usage

```
splent route:list [<feature_name>] [--group]
```

### Examples

List all routes:

```
splent route:list
```

List routes for a specific feature:

```
splent route:list splent_feature_auth
```

Group routes by feature:

```
splent route:list --group
```

---

## Options

| Option | Description |
|--------|-------------|
| `<feature_name>` | Optional. Show only routes registered by this feature. |
| `--group` | Group output by feature. |

---

## Requirements

- `SPLENT_APP` must be set and the app must be importable.
