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

Extracts, initializes and compiles the translations of one feature, or of every feature of the active product, with `pybabel`. Only editable features are translated. A feature named need not be declared by the product: its working copy at the workspace root is translated, with no product selected at all.

---

## Example

The usual flow for a new locale.

```bash
# 1. Extract all translatable strings
splent feature:translate notes --extract

# 2. Create the locale (or update if it already exists)
splent feature:translate notes --init es

# 3. Edit the .po file with translations
#    src/splent_io/splent_feature_notes/translations/es/LC_MESSAGES/messages.po

# 4. Compile to .mo for runtime use
splent feature:translate notes --compile
```

The flags combine, as in `splent feature:translate notes --extract --init es --compile`, and without a feature they apply to every feature. After adding strings to the code, run `--extract` and then `--init <locale>` again to merge them into the existing `.po` files, keeping the translations you have.

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `<feature>` | Optional. One feature, by short name (`notes`), package name (`splent_feature_notes`) or `<namespace>/splent_feature_notes`. An `@<version>` suffix is ignored, and only the exact name matches (`notes` does not also take `notes_tags`). A feature the active product does not declare is taken from its working copy at the workspace root, whose namespace a `<namespace>/` given must be (CLI 1.49 and later). Without it, every feature in the product's `pyproject.toml`. |
| `--extract` | Extract the translatable strings of the Python and Jinja2 files into `translations/messages.pot`. |
| `--init LOCALE` | Create `translations/<locale>/LC_MESSAGES/messages.po` from the `.pot`, or merge new strings into an existing one with `pybabel update`. |
| `--compile` | Compile every `.po` file into the `.mo` file Flask-Babel reads at runtime. |

At least one of `--extract`, `--init` or `--compile` is required.

---

## What it does

For each feature it targets, the command runs these steps.

1. **Finds the feature.** Among the features the product declares, or, for a feature named that it does not declare, its working copy at the workspace root. A translation is the feature's own files, so a feature being written, or one released for other products, is translated where it is edited.
2. **Finds the source**, at the workspace root first, then in an unversioned copy at `.splent_cache/features/<namespace>/<name>/`. Pinned snapshots (`<name>@<version>`) are read-only and skipped silently.
3. **`--extract`** runs `pybabel extract` with a temporary `babel.cfg` for `**.py` and `**/templates/**.html`, so no `babel.cfg` is written into the feature. Besides `_`, `gettext` and `ngettext`, it extracts `_l`, `lazy_gettext` and the plural `_n`.
4. **`--init`** runs `pybabel init` for a new locale, or `pybabel update` for an existing one.
5. **`--compile`** runs `pybabel compile` on every `.po` file in the feature's `translations/`.

### Exit status

It exits 1 in these cases.

- `<feature>` is neither declared nor a working copy at the workspace root (`Feature '<feature>' is not declared in <product>, and has no working copy at the workspace root.`).
- No feature is named and no product is selected (`No product selected. Run: splent product:select <name>, or name a feature.`).
- The named feature has no editable source (`<name>: no editable source in the workspace, skipped.`).
- An extract, init or compile step fails (`<N> step(s) failed.`). A missing `.pot` for `--init` counts as a failed step, so run `--extract` first.

---

## Requirements

- A selected product (`SPLENT_APP`), unless a feature is named.
- Flask-Babel and Babel installed. Run the command in the CLI container, not on the host.
