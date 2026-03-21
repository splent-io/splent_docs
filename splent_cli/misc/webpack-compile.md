---
layout: default
title: webpack:compile
parent: Utilities
grand_parent: SPLENT CLI
permalink: /cli/misc/webpack-compile
nav_order: 2
---

# webpack:compile
{: .no_toc }

Compile webpack assets for one or all features.

---

## Usage

```
splent webpack:compile [FEATURE_NAME] [--watch]
```

### Examples

Compile all features:

```
splent webpack:compile
```

Compile a specific feature:

```
splent webpack:compile splent_feature_auth
```

Watch mode (recompile on change):

```
splent webpack:compile --watch
```

---

## Options

| Option | Description |
|--------|-------------|
| `FEATURE_NAME` | Optional. Compile only this feature's assets. |
| `--watch` | Enable watch mode for continuous recompilation during development. |
