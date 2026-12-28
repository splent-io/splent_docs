---
layout: default
title: Delivery
parent: SPLENT overview
permalink: /overview/delivery
nav_order: 6
---

# Delivery
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Delivery is how a version leaves your machine and reaches production. Features and products are released separately, each with its own version.

## How a change reaches production

1. **A feature release** ([`feature:release`](/cli/feature/release)) publishes a version of the feature to PyPI and tags it on the forge.
2. **The products that use it** get a pull request with the upgrade from their weekly CI job. A person decides whether to merge it.
3. **A product release** ([`product:release`](/cli/product/release)) bumps the product's version, commits its deploy bundle and publishes its image to the registries, as `<version>` and as `stable`.
4. **A server** follows `stable`, by hand or through a feature of the line that [deploys the product](/foundations/continuous-delivery#automatic-deployment) and goes back when a release does not start.

If a release stops halfway, [`release:resume`](/cli/release/resume) finishes it without bumping the version again.

## See also

- [Continuous delivery](/foundations/continuous-delivery)
- [Release commands](/cli/release)
