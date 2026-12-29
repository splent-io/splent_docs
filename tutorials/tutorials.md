---
layout: default
title: Tutorials
nav_order: 3
has_children: true
permalink: /tutorials
---

# Tutorials
{: .no_toc }

Do them in order. Each one builds on the previous one.
{: .fs-5 .fw-300 }

{: .note }
> Complete [Getting started](/getting-started) first, about 20 minutes, so the workspace is set up and Docker is running.

| # | Tutorial | Time | What you do |
|---|----------|------|-------------|
| 1 | [Your first product](/tutorials/first-product) | 30 min | Create a product from an SPL, choose its features and launch it |
| 2 | [Exploring your product](/tutorials/exploring) | 20 min | Inspect how it is composed, in which order it loads and whether it is valid |
| 3 | [Create a feature (notes)](/tutorials/create-feature) | 40 min | Build a feature with a model, a service, routes and hooks, and add it to the SPL |
| 4 | [Testing](/tutorials/testing) | 25 min | Write unit, integration and functional tests for it |
| 5 | [Release and deploy](/tutorials/release-deploy) | 40 min | Rehearse a release without publishing, deploy to production, create the first user |
| 6 | [Extend with refinement (tags)](/tutorials/refinement) | 40 min | Extend its model and override its service from another feature |
| 7 | [Frontend refinement](/tutorials/frontend-refinement) | 30 min | Add to its pages from another feature |
| 8 | [Build a feature with Claude Code](/tutorials/feature-with-claude-code) | 20 min | Describe a feature and let the SPLENT Claude Code plugin build it |
| 9 | [Change an existing site](/tutorials/existing-site) | 30 min | Fork a site other people built, change one of its pages and check it against production |

Times are for a first pass, reading every step and typing it out.

The example is **`splent_feature_notes`**, a note-taking feature that depends on `auth`.
