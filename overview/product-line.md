---
layout: default
title: Product line
parent: SPLENT overview
permalink: /overview/product-line
nav_order: 1
---

# Product line
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The product line is a UVL model. It names every feature a product of the line may have and the rules that combine them.

```
features
    my_spl
        mandatory
            notes {org 'splent-io', package 'splent_feature_notes'}
            session
                alternative
                    sessions_on_disk {...}
                    sessions_in_cache {...}
        optional
            reports {...}
            followers {...}
constraints
    sessions_in_cache => cache
    followers => mailer
```

| Part | What it says |
|---|---|
| Feature | The package that implements it (`org` and `package`) |
| Group | Mandatory, optional, alternative (exactly one) or or (at least one) |
| Constraint | `A => B` means A needs B, so B loads and migrates first |

The model lives in `splent_spl_<name>/`, as `<name>.uvl` with a `metadata.toml`. Every published version has a DOI on UVLHub.

A product is one configuration of the model. It pins the model's version by DOI and is checked for satisfiability before a configuration is applied. The framework loads the features in the order of the model, in production too, because the image carries the pinned model.

## Commands

| Command | What it does |
|---|---|
| [`spl:list`](/cli/spl/list) | The lines this workspace knows |
| [`spl:fetch`](/cli/spl/fetch) | Downloads a model from UVLHub into the cache |
| [`spl:add-feature`](/cli/spl/add-feature), [`spl:add-constraints`](/cli/spl/add-constraints) | Edit a model you work on |
| [`spl:publish`](/cli/spl/publish) | Publishes a new version through the marketplace |
| [`spl:pin`](/cli/spl/pin) | Points a product at a published version |

## See also

- [The UVL model](/foundations/sources-of-truth/uvl)
- [SPL commands](/cli/spl)
