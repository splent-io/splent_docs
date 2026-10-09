---
layout: default
title: Tutorials
nav_order: 3
has_children: true
permalink: /tutorials
---

# Tutorials
{: .no_toc }

A hands-on guide to SPLENT, from your first product to advanced feature refinement. Each tutorial builds on the previous one. By the end, you'll have created a feature from scratch, tested it, deployed a product to production, and extended the feature with refinement.
{: .fs-5 .fw-300 }

---

| # | Tutorial | Time | What you'll learn |
|---|----------|------|-------------------|
| 1 | [Your first product](/tutorials/first-product) | 15 min | Create a product from an SPL, configure features interactively, derive and launch |
| 2 | [Exploring your product](/tutorials/exploring) | 10 min | Understand the composition (xray, feature order, doctor, SPL queries) |
| 3 | [Create a feature (notes)](/tutorials/create-feature) | 30 min | Build a feature from scratch (model, service, route, hooks, UVL integration) |
| 4 | [Testing](/tutorials/testing) | 20 min | Write unit, integration, and functional tests for your feature |
| 5 | [Release and deploy](/tutorials/release-deploy) | 20 min | Rehearse a release without publishing, deploy to production, create the first user |
| 6 | [Extend with refinement (tags)](/tutorials/refinement) | 30 min | Override a service, extend a model, add routes (the refinement system) |
| 7 | [Frontend refinement](/tutorials/frontend-refinement) | 20 min | Make base routes refinement-aware and fill a base feature's hook slots from a refinement (frontend extensibility) |
| 8 | [Build a feature with Claude Code](/tutorials/feature-with-claude-code) | 15 min | Describe a feature and let the SPLENT Claude Code plugin scaffold, code, wire and migrate it |

{: .note }
> **Prerequisites**. Complete [Getting started](/getting-started) before beginning. You should have the workspace set up and Docker running.

The running example through all tutorials is **`splent_feature_notes`**, a simple note-taking feature that depends on `auth`. You'll create it, test it, rehearse its release, deploy the product, and extend it with tags.
