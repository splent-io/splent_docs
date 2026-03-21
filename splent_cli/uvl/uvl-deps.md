---
layout: default
title: uvl:deps
parent: UVL
grand_parent: SPLENT CLI
permalink: /cli/uvl/deps
nav_order: 7
---

# uvl:deps
{: .no_toc }

Show dependencies implied by UVL constraints for a given feature.

---

## Usage

```
splent uvl:deps <feature> [--reverse]
```

### Examples

Show what `splent_feature_profile` requires:

```
splent uvl:deps splent_feature_profile
```

Show what features require `splent_feature_auth`:

```
splent uvl:deps splent_feature_auth --reverse
```

---

## Options

| Option | Description |
|--------|-------------|
| `--reverse` | Show reverse dependencies — which features depend on the given one. |

---

## Description

Analyzes `A => B` implication constraints in the UVL model and traces the dependency closure for the specified feature.
