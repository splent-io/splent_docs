---
layout: default
title: Ecosystem
parent: SPLENT overview
permalink: /overview/ecosystem
nav_order: 8
---

# Ecosystem
{: .no_toc }

The ecosystem is where the layers are published and found. Every piece of a product comes from one of these places, so a clone of a product rebuilds the same thing anywhere.

| Place | What it holds |
|---|---|
| [git.splent.io](https://git.splent.io/splent-io) | The repositories of the framework, the CLI, every feature, product line and product, their tags and releases, and the products' container images |
| [github.com/splent-io](https://github.com/splent-io) | Read-only copies of the public repositories, updated from git.splent.io automatically |
| PyPI | The released packages of the framework, the CLI and the features |
| UVLHub | The published versions of each product line, each with a DOI |
| [The marketplace](https://marketplace.splent.io) | The catalog of features and lines, a configurator for each line, and the way to publish a model |

The marketplace is itself a SPLENT product, derived from its own line and deployed by a feature of that line.

## How it relates to the other layers

- **Product line.** Published on UVLHub through the marketplace, and fetched by DOI.
- **Features.** Released to PyPI and tagged on the forge, and listed in the marketplace.
- **Delivery.** Product images go to the forge's container registry, where servers pull them.

## See also

- [SPLENT Marketplace](/marketplace)
- [Continuous delivery](/foundations/continuous-delivery)
