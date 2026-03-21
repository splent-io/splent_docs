---
layout: default
title: uvl:valid
parent: UVL
grand_parent: SPLENT CLI
permalink: /cli/uvl/valid
nav_order: 5
---

# uvl:valid
{: .no_toc }

Validate an explicit feature selection against the UVL model.

---

## Usage

```
splent uvl:valid <feature1> <feature2> ...
```

### Examples

```
splent uvl:valid splent_feature_auth splent_feature_profile
```

---

## Description

Takes an explicit list of feature names and checks whether that exact combination is a valid configuration according to the UVL model constraints. Unlike `uvl:check` (which reads `pyproject.toml`), this command lets you test arbitrary combinations directly.
