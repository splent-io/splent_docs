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
