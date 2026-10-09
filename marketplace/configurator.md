---
layout: default
title: The configurator
parent: Marketplace
permalink: /marketplace/configurator
nav_order: 2
---

# The configurator
{: .no_toc }

Pick a product line, select features with live variability validation,
and walk away with the exact `splent` commands that build your product.

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The flow

1. **Choose a product line.** The chooser lists every SPL in the
   marketplace index. A line whose UVL model is not in the index yet shows
   a **Model not published** badge instead of a Configure button, because
   there is nothing to configure until its model is published.
2. **Select features.** The configuration page renders the model as
   mandatory features, optional features and alternative groups.
3. **Validate live.** Every change re-validates the selection against the
   variability model and updates the result, valid or not, and why.
4. **Copy the commands.** A valid selection produces a copyable block of
   `splent` commands that create and derive the product.

## What the page enforces

| Rule | Behaviour |
|------|-----------|
| **Mandatory features** | Pre-selected and locked. They are part of every product of the line and cannot be deselected. |
| **Requires-constraints** (`a => b`) | Applied transitively. Selecting `a` auto-adds `b` (and whatever `b` implies). Auto-added features are marked with an **amber** badge so you always see what the model added for you, and why your product is bigger than your click count. |
| **Alternative groups** | At most one member may be selected (e.g. one session backend). A group whose members are mandatory must have exactly one selection. Leaving it empty is a violation. |

Violations are structured and explained in plain language next to the
selection (an unknown feature, two members of an `alternative` group, or
a required group left empty), so fixing the configuration never requires
reading UVL.

The page validates by posting the selection as JSON to
`/configurator/<spl>/validate`. Every product has CSRF protection on, and
the browser sends no CSRF token with that request, so the configurator
exempts this one endpoint from it. Validation changes nothing on the
server. It only computes what the selection means and the commands that
build it, as the API endpoints of `spl_registry` and `apikeys` do.
Before configurator v0.1.3 the endpoint was not exempt, and every check on
a real product answered `Could not validate the selection`.

## The command block

A valid configuration ends in the exact command sequence, ready to copy.

```
splent product:deselect
splent product:create my_app --spl marketplace_spl --spl-doi <the line's DOI>
splent product:select my_app
splent feature:install splent-io/splent_feature_settings --pinned --version <latest tag>
splent feature:install splent-io/splent_feature_theme --pinned --version <latest tag>
splent feature:install splent-io/splent_feature_auth --pinned --version <latest tag>
...
splent product:resolve
splent product:derive --dev
```

The product name in the block is the one typed in the name field,
rewritten when needed into the nearest name `product:create` accepts.
Letters are lowercased and anything that is not a letter, a digit or an
underscore becomes `_`. A name that starts with a digit gets an `app_`
prefix (`2shop` becomes `app_2shop`), a Python keyword gets an `_app`
suffix (`class` becomes `class_app`), and the name of a SPLENT repository
gets a `my_` prefix (`splent_feature_blog` becomes
`my_splent_feature_blog`). An empty field gives `my_app`. When the name
changes, a notice under the field says which name the commands use, so
the block never holds a name the CLI would refuse.

The block starts detached, because
[`product:create`](/cli/product/create) refuses to run while a product
is selected. It passes the line's DOI so that an empty workspace can find
the model. The DOI is left out when the index has none for the line.

Each feature is installed after the features it requires. The order comes
from the model's `a => b` constraints and from the `requires` list in the
feature's contract, so [`feature:install`](/cli/feature/install) never
has to ask to install a dependency first. Every install line pins the
latest released version. When the index knows no version for a feature,
as in an index built with `--local`, the line uses `--editable` instead.
No line prompts, and the block can be pasted whole.

If `SPLENT_APP` is exported in your shell, run `unset SPLENT_APP` first,
because `product:deselect` cannot clear a variable your shell sets.

The block uses `feature:install` rather than `feature:add`, because it
clones each feature when it is not in the workspace yet. The recipe works
from an empty workspace.

Nothing is executed on your behalf and no account is involved. The
configurator's only output is commands you run in your own workspace.

## Scope of the validation

The configurator validates with **its own logic over the index's parsed
model**, covering mandatory presence, the transitive closure of `a => b`
constraints, and `alternative` group rules. It deliberately does **not**
embed a SAT solver. Flamapy-based analysis stays in the CLI
([`product:validate`](/cli/product/inspection), `spl:*` commands) and in
UVLHub, where the full `.uvl` files live.

This keeps the web app dependency-free and instant, at the cost of known
limits.

- Only simple implications (`a => b`) are understood; arbitrary
  cross-tree formulas in the UVL are not evaluated here.
- No cardinality or numeric constraints.
- The model it sees is the index's parsed snapshot, not the live `.uvl`.

The generated command sequence ends in `product:resolve` /
`product:derive`, which re-validate the configuration against the real
UVL model, so the CLI remains the final authority.
