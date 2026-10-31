---
layout: default
title: Feature Release
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/releasing
nav_order: 6
---

# Feature Release

These commands publish a feature and move products to its new versions. A release bumps the version, tags it and publishes it to the forge and PyPI. An upgrade moves a product's pins to the newest versions that install together.

---

## Commands

| Command | Description |
|---------|-------------|
| [`feature:release`](/cli/feature/release) | Bump the version, tag, publish to the forge and PyPI |
| [`feature:upgrade`](/cli/feature/upgrade) | Upgrade the product's features to the newest versions that install together |
| [`feature:outdated`](/cli/feature/outdated) | Report pinned features with a newer tag on the forge |
| [`feature:pin`](/cli/feature/pin) | Pin editable features to their newest cached version |

---

## Retiring a feature

When a new feature replaces an old one, or two merge into one, retire the old feature instead of keeping a shim. Products pin exact releases, so its last release keeps them working. It stays on the forge and on PyPI, and gets no other release.

Say `memos` and `jottings` merge into `notes`.

1. Their READMEs say they are retired and that `notes` replaces them.
2. The SPL's model drops their nodes in the version that adds `notes`, so no product can select both.
3. `notes` takes over their routes, their services under the same names, and their tables. [Database](/framework/database#taking-over-another-features-tables) shows how it keeps the tables without migrating again.
4. The features that named `memos` or `jottings` move to `notes` in releases of their own. Those that reach it through the service locator, not an import, can release before any product switches.
5. Each product switches in one change. The old features go, `notes` and those releases are pinned, and the product moves to the model that has the new node.
