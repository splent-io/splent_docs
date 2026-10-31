---
layout: default
title: Running tests
parent: Feature testing
grand_parent: Foundations
permalink: /foundations/feature-testing/running
nav_order: 4
---
# Running tests
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

`feature:test` runs a feature's tests inside your product's web container. `product:test` runs them for whole products, followed by each product's own tests. Start the product first.

```bash
splent product:up --dev
splent feature:test notes
```

With no level flag, unit, integration and functional tests run.

---

## Running a feature's tests
{: #feature-tests }

```bash
splent feature:test                          # every feature, default levels
splent feature:test notes --unit             # one level
splent feature:test -k test_login -v         # keyword filter, verbose
splent feature:test --e2e                    # E2E only, needs a running server
splent feature:test --load                   # load only, needs a running server
```

A feature your product does not declare is tested in a neutral app, and `--neutral` does the same for one it declares. `--with FEATURE` loads another feature from its working copy, so changes made to two features are tested together. See [`feature:test`](/cli/feature/test).

---

## Running a product's tests
{: #product-tests }

```bash
splent product:test                              # the selected product
splent product:test --product app_a --product app_b --unit
```

It runs `feature:test` for each product, then the product's own `tests/`, which run only without a level flag. See [The product's own tests](/cli/product/test#the-products-own-tests).

---

## Levels
{: #default-levels }

| Flag | Level | Needs |
|------|-------|-------|
| `--unit` | Unit | Nothing |
| `--integration` | Integration | The test database |
| `--functional` | Functional | The test database and the app |
| `--e2e` | E2E (Selenium) | A running server |
| `--load` | Load (Locust) | A running server |

---

## See also

- [Test levels](/foundations/feature-testing/levels), how to write each kind of test
- [`product:test`](/cli/product/test), the product-level runner
