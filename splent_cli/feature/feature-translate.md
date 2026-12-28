---
layout: default
title: feature:translate
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/translate
nav_order: 9
---

# feature:translate
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:translate` extracts, creates and compiles the translations in a feature's `translations/` folder. Run it after you wrap new strings in `_()`.

```bash
splent feature:translate notes --extract --init es --compile
```

```
  splent_feature_notes: extracted to messages.pot
  splent_feature_notes: es initialized
  splent_feature_notes: compiled
```

| Option | What it does |
|--------|--------------|
| `--extract` | Collects the strings into `translations/messages.pot` |
| `--init LOCALE` | Creates `translations/<locale>/LC_MESSAGES/messages.po`, which you translate. When it exists, merges the new strings and keeps your translations |
| `--compile` | Compiles every `.po` of the feature into the `.mo` Flask-Babel reads |

They always run in that order. Without any of them, the command prints a hint and does nothing.

---

## Which features it works on

| `FEATURE_REF` | It works on |
|----------|-------------|
| `notes`, `splent_feature_notes` or `splent-io/splent_feature_notes` | That feature. When the product does not declare it, its working copy at the workspace root, and no product needs to be selected |
| Nothing | Every feature the selected product (`SPLENT_APP`) declares for the current `SPLENT_ENV`. Pinned ones are read-only and skipped |

An `@<version>` suffix is ignored.

---

## Reference

Strings are extracted from `**.py` and `**/templates/**.html`, wrapped in `_`, `gettext`, `ngettext`, `_l`, `lazy_gettext` or `_n`.

| Message | What to do |
|---------|------------|
| `No product selected. Run: splent product:select <name>, or name a feature.` | Select a product, or name one feature |
| `Feature '<ref>' is not declared in <product>, and has no working copy at the workspace root.` | Check the name |
| `<name>: no editable source in the workspace, skipped.` | The feature is only pinned |
| `<name>: no .pot file` | Run `--extract` before `--init` |
| `<N> step(s) failed.` | Read the `pybabel` error above it |

Each of these exits 1. It needs Babel, which the CLI container has.

[Translations](/foundations/translations) explains how a product picks its languages.
