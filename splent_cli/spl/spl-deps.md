---
layout: default
title: "spl:deps"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/deps
nav_order: 7
---

# spl:deps
{: .no_toc }

Show dependencies implied by UVL constraints for a given feature.

---

## Usage

```
splent spl:deps <feature> <spl_name> [--reverse]
```

Requires **detached mode** (no product selected). `<feature>` is the name
the feature has **in the model**, the short name used in constraints
(`profile`). It may also be given as the package
(`splent_feature_profile`).

### Examples

Show what `profile` requires in the sample line.

```
splent spl:deps profile sample_splent_spl
```

Show what features require `auth`.

```
splent spl:deps auth sample_splent_spl --reverse
```

---

## Options

| Option | Description |
|--------|-------------|
| `--reverse` | Show reverse dependencies (which features require the given one). |

---

## Description

Reads the `A => B` implication constraints of the model and follows them
transitively, so the answer is the full closure, not just the direct
constraints.

```
$ splent spl:deps profile sample_splent_spl

SPL deps
SPL      : sample_splent_spl
UVL      : /workspace/.splent_cache/spls/sample_splent_spl@<version>/sample_splent_spl.uvl
Features : <n>

Dependencies of 'profile' (features it requires):
- auth
```

With nothing to report the list reads `- (none)`. That always means the
feature exists in the model and nothing depends on it, or it depends on
nothing.

A name the model does not have is an error, and the command exits with
code 1.

```
  'profle' is not a feature of sample_splent_spl.
  Did you mean profile?
```

When no name is close, the second line reads
`  List them with: splent spl:features <spl>` instead.
