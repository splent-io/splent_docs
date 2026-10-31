---
layout: default
title: The configurator
parent: SPLENT Marketplace
permalink: /marketplace/configurator
nav_order: 2
---

# The configurator
{: .no_toc }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

The configurator lets you pick a product line, select features with live validation against its model, and copy the `splent` commands that build your product. Nothing runs on your behalf and no account is involved.

1. Choose a product line. A line whose model is not in the index shows **Model not published** instead of a Configure button.
2. Select features from the mandatory, optional and alternative groups.
3. Read the verdict, which updates on every change.
4. Copy the commands.

---

## What the page enforces
{: #what-the-page-enforces }

| Rule | Behaviour |
|------|-----------|
| Mandatory features | Selected and locked |
| Requires constraints (`a => b`) | Applied transitively. What the model adds carries an amber badge, so you see why |
| Alternative groups | At most one member. A group of mandatory members needs exactly one |

Violations are explained in plain language next to the selection, so you never read UVL to fix one. Validation changes nothing on the server.

---

## The commands you copy
{: #the-command-block }

```
splent product:deselect
splent product:create my_app --spl my_spl --spl-doi <the line's DOI>
splent product:select my_app
splent feature:install splent-io/splent_feature_cache --pinned --version <latest tag>
splent feature:install splent-io/splent_feature_notes --pinned --version <latest tag>
...
splent product:resolve
splent product:derive --dev
```

The block runs whole from an empty workspace, with no prompts.

| Part | Why |
|------|-----|
| `product:deselect` | [`product:create`](/cli/product/create) refuses while a product is selected. If you exported `SPLENT_APP`, run `unset SPLENT_APP` too |
| `--spl-doi` | Lets an empty workspace find the model |
| The install order | Each feature comes after the ones it requires, so [`feature:install`](/cli/feature/install) never stops for a dependency |
| `--pinned --version` | The latest release. A feature with no known version, as in a `--local` index, gets `--editable` |

The product name is the one you type, turned into the nearest name `product:create` accepts. Letters go lowercase and anything else becomes `_`, a leading digit gets an `app_` prefix, a Python keyword an `_app` suffix, and a SPLENT repository name a `my_` prefix. A notice says when the name changed.

---

## What the validation covers
{: #scope-of-the-validation }

The page validates with its own logic over the index's parsed model, without a SAT solver, so it answers instantly. It understands mandatory features, `a => b` implications and alternative groups, and nothing else. The block ends in `product:resolve` and `product:derive`, which validate against the real model, so the CLI has the final word. [`product:validate`](/cli/product/validate) runs the full analysis.
