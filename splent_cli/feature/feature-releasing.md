---
layout: default
title: Feature Release
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/releasing
nav_order: 6
---

# Feature Release

Commands that publish a feature and move products to its new versions. A release refreshes the contract, bumps the version, tags it and publishes it to the forge and PyPI. An upgrade moves a product's pins to the newest versions that install together.

---

## Commands

| Command | Description |
|---------|-------------|
| [`feature:release`](/cli/feature/release) | Refresh the contract, bump the version, tag, publish to the forge and PyPI |
| [`feature:upgrade`](/cli/feature/upgrade) | Upgrade the product's features to the newest versions that install together |
| [`feature:outdated`](/cli/feature/outdated) | Report pinned features with a newer tag on the forge |
| [`feature:pin`](/cli/feature/pin) | Pin editable features to their newest cached version |

---

## Retiring a feature

A feature that another one replaces, two merged into one or a product's
feature brought into the catalog, is retired rather than kept as a shim.
Products pin exact releases, so its last release is what keeps them
working: it stays on the forge and on PyPI, and gets no other one. Its
README says it is retired and which feature replaces it, and the SPL's model
drops its node in the version that adds the new one, so a product derived
from that version cannot select both. A shim release that re-exported the
new feature would need a node of its own in the model, next to the one it
stands for, and the model would name a variability point that is not one.

The new feature takes the old one's routes, services (under the same names,
when other features reach them through the service locator) and tables. How
it keeps the tables without migrating a database again is in
[Database](/framework/database#taking-over-another-features-tables). The
features that named the old one move to the new one in releases of their
own, which can go out before the product switches when they reach it
through the service locator rather than an import. A product switches in
one change: the old feature out, the new one and those releases pinned, and
the model that holds the new node.

Say `memos` and `jottings` merge into `notes`. Their last releases stay
where they are, their READMEs name `notes`, and the line's model drops
their nodes in the version that adds `notes`.
