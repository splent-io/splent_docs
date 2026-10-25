---
layout: default
title: product:frontend:audit
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/frontend-audit
nav_order: 11
---

# product:frontend:audit
{: .no_toc }

Audits what the bundles of the product's features ship, as one set, against npm's advisory database, and names the features to release again. With `--sbom` it also writes the CycloneDX SBOM of all of them.

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Example

```bash
splent product:frontend:audit
splent product:frontend:audit --sbom frontend.sbom.cdx.json
```

```
  Auditing what the bundles of my_first_app ship...

     ℹ️  SBOM of 9 component(s) written to frontend.sbom.cdx.json
     ⚠️  chart.js 2.9.3 (high): Prototype pollution in chart.js https://github.com/advisories/GHSA-h68q-55jf-x68w. Shipped by charts, to release again with a fixed version.
```

## Options

| Option | Description |
|--------|-------------|
| `--sbom FILE` | Also write the CycloneDX 1.5 SBOM of the product's bundles to this file. |

---

## Why the product audits too

A feature with [`frontend/`](/cli/feature/compile#a-feature-with-frontend) audits its own lock when it is [released](/cli/feature/release#licences-and-audit), and its bundle is immutable from then on. An advisory published after that release reaches the product only through a new release of every feature that ships the package, so the product audits the union of what its bundles ship, every time its CI runs.

## What it does

1. **Reads** `docker/frontend.lock.json`, which [`product:build`](/cli/product/build#dockerfrontendlockjson) writes: each package each bundle ships, at its version. Without the file it stops and says to run `product:build`.
2. **Asks** the npm registry's bulk advisory endpoint, the one `npm audit` asks, for those packages. The product has no lock `npm audit` could install, so nothing is installed: the request carries the names and versions alone. The registry is `NPM_CONFIG_REGISTRY` when it is set, `https://registry.npmjs.org` otherwise.
3. **Matches** each advisory against the shipped versions, with npm's ranges, and lists the ones that cover a shipped version, with the features that ship it.

| Finding | Result |
|---------|--------|
| A critical advisory | An error: the command exits 1, as a critical one stops a feature's release |
| A high advisory | A warning |
| A moderate, low or informational one | Counted in one line |
| The registry cannot be asked | An error: an audit that did not run says nothing passed |

## The SBOM

`--sbom` writes a CycloneDX 1.5 document whose metadata names the product, with one component for each feature with `frontend/` (`pkg:pypi/<distribution>@<version>`, with the sha256 of its manifest) and one for each package a bundle ships (`pkg:npm/<name>@<version>`, with its licence). Each feature depends on what its bundle ships. A file a feature vendors outside npm, declared in its `splent.vendored`, comes from the release's own SBOM in its snapshot, when the snapshot is in the workspace. The document carries a timestamp and a serial number, so it is written for the run and is not versioned.

## In the product's CI

The `validate` job of the product's [CI](/foundations/continuous-delivery) runs it after `product:build --no-image`, which keeps `docker/frontend.lock.json` as the pins say, and keeps the SBOM with the run:

```yaml
- name: Audit what the features' bundles ship
  run: splent product:frontend:audit --sbom frontend.sbom.cdx.json
```

## Requirements

- A selected product (`SPLENT_APP`) with `docker/frontend.lock.json`.
- The network, to reach the npm registry.

---

## See also

- [`product:validate`](/cli/product/validate#phase-7-frontend) checks what the bundles need from the page, offline.
- [`feature:release`](/cli/feature/release#licences-and-audit) audits one feature's lock when it is released.
