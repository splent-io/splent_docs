---
layout: default
title: check:features
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/features
nav_order: 6
---

# check:features
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`check:features` checks every feature your selected product declares. It looks at where each one lives, its link in `features/`, whether it is installed and, for an editable one, its git tree.

```bash
splent check:features
```

```
  splent_io/splent_feature_notes@v1.2.7
  [✔] Found in cache
  [✔] Symlink OK (relative)
  [✔] Installed in the product container (active)

  splent_io/splent_feature_reports
  [✔] Found in workspace root
  [✔] Symlink OK (relative)
  [⚠] Not installed yet (product:derive installs it)
  [⚠] Uncommitted changes

  All features OK (5 checks passed).
```

Warnings do not fail it. A failed check (`[✖]`) ends the run with `N check(s) failed.` and exit 1. [`splent doctor`](/cli/doctor) runs it too.

---

## Fixing what it reports

| Problem | Fix |
|---------|-----|
| Feature not found, or its link missing or broken | [`product:resolve`](/cli/product/resolve) fetches the pinned releases and links every feature |
| Not installed yet | [`product:derive`](/cli/product/derive) installs it |
| A `[tool.splent.forges]` entry it cannot use | Keep only the keys listed in [Feature sources](/foundations/feature-sources) |
| A reference it cannot read | Write it as `host/namespace/repository@version`, `namespace/repository@version` or `repository@version` |
| One repository declared from two hosts | Keep one. A product holds only one copy per namespace and repository |

The last three appear under `Sources`, before the features.

```
  Sources
  [✖] acme/splent_feature_notes is declared from two hosts (github.com/acme/splent_feature_notes@v1.0.0 and gitlab.com/acme/splent_feature_notes@v1.0.0); a product can hold only one of them
```

A feature from another host shows its host in front, as `github.com/acme/splent_feature_notes@v1.0.0`.

---

## Reference

It needs a selected product (`SPLENT_APP`). Without one it prints `❌ SPLENT_APP not set.` and exits 1.

It reads `features` plus the list of the current environment, `features_dev` when `SPLENT_ENV` is unset, `features_prod` for `prod` or `production` and `features_test` for `test` or `testing`.

| Check | Pinned feature | Editable feature |
|-------|----------------|------------------|
| Location | In `.splent_cache/`, with `src/` | At the workspace root, with `src/` |
| Link | Relative, from `features/` to the cache | Relative, from `features/` to the workspace root |
| Install | In the product's container, or in the CLI's own Python | The same |
| Git | Not checked | A clean working tree, else a warning |

An absolute link, or a folder where a link should be, is a warning.

[`feature:status`](/cli/feature/status) shows the lifecycle state and mode of each feature.
