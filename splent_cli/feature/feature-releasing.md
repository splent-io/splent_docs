---
layout: default
title: Feature Release
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/releasing
nav_order: 6
---

# Feature Release

These commands handle releasing and upgrading features. Releasing a feature auto-infers its contract, bumps the version, creates a git tag, and publishes to the git forge and PyPI. Upgrading updates declared features in a product to the latest version tagged on the forge.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`feature:release`](/cli/feature/release) | Auto-infer contract, bump version, tag, publish to the forge & PyPI |
| [`feature:upgrade`](/cli/feature/upgrade) | Upgrade declared features to the latest version on the forge |
| [`feature:outdated`](/cli/feature/outdated) | Report pinned features that have a newer tag on the forge |
| [`feature:pin`](/cli/feature/pin) | Pin editable features to their latest cached version |
