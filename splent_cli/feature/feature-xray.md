---
layout: default
title: "feature:xray"
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/xray
nav_order: 6
---

# feature:xray
{: .no_toc }

Inspect a feature's extension points, template hook registrations, and refinement map. Shows what a feature exposes, what it fills, and what has been overridden by refinement features.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:xray [FEATURE] [--services | --templates | --models | --routes | --hooks | --commands | --signals] [--validate] [--full]
```

When called without a `FEATURE` argument, inspects all features in the active product. When called with a feature name, inspects only that feature.

When called without any filter flag, all categories are shown. A filter flag narrows the output to one category; the filters share one setting, so only one of them applies (the last one given).

---

## Options

| Option | Description |
|--------|-------------|
| `--services` | Show service classes and any overrides |
| `--templates` | Show template files and any overrides |
| `--models` | Show model classes and any extensions |
| `--routes` | Show registered routes |
| `--hooks` | Show template hook registrations and slot assignments |
| `--commands` | Show CLI commands contributed by the feature |
| `--signals` | Show signals emitted by the feature |
| `--validate` | Run validation checks to detect collisions and conflicts |
| `--full` | Show every extensible point and every unused layout hook, not only the active ones |

---

## Examples

```bash
splent feature:xray                           # All features, all sections
splent feature:xray splent_feature_auth       # Single feature, all sections
splent feature:xray --hooks                   # All features, hooks only
splent feature:xray --commands                # All features, commands only
splent feature:xray --signals                 # All features, signals only
splent feature:xray splent_feature_auth --services  # Single feature, services only
splent feature:xray --validate                # Run all validation checks
```

---

## Output

Before reading anything, the command checks the editable features (those declared without a version, read from their checkout at the workspace root) for a stale contract, one whose source changed since the contract was written. Pinned features are not checked. When it finds any, it lists them and asks `Update stale contracts now?`. Answering yes refreshes them, as `feature:contract --write` does. The command asks only when an answer can be read, from a terminal or from input piped into it. With no input to read (`/dev/null` or an empty pipe, as in CI), or when the input ends before an answer, it prints `Run: splent feature:contract <feature> --write` instead and reads the contracts as they are. Then it prints the product layout, one section per feature, and a summary.

```
  Feature X-Ray — my_first_app

  my_first_app (product layout)
      template: base_template.html
          hook: layout.anonymous_sidebar  ← splent_feature_auth
          hook: layout.authenticated_sidebar  ← splent_feature_auth, splent_feature_profile
                3 unused: layout.head, layout.scripts, layout.modals

  splent_feature_notes (refined by splent_feature_notes_tags)
       service: NotesService  ← overridden by splent_feature_notes_tags
         model: Notes  ← extended by splent_feature_notes_tags

  splent_feature_notes_tags (refines splent_feature_notes)
       service: NotesService → NotesServiceWithTags
         model: Notes + NotesTagsMixin

  splent_feature_auth, splent_feature_profile, splent_feature_public — no active refinements

  2 refinement(s) across 1 feature(s).
```

### Product layout

The layout slots are read from the product's `[tool.splent.layout]` (`base_template` and `hooks`). Each slot a feature fills is listed with the features that register it, in load order; the rest are summarised as unused (listed one by one with `--full`). The section is shown with no filter or with `--hooks`.

### Feature sections

For a feature that declares `[tool.splent.contract.extensible]`, the extensible points that are in use are listed, meaning those overridden or extended by a refinement, or (for hooks) filled by another feature. With `--full`, every extensible point is listed, idle ones marked `(extensible)`. A feature that declares no extensible points lists what its contract provides. A refiner lists what it overrides (`→`) or extends and adds (`+`). Features with nothing to show are collected on one line.

This is the static view of what the `RefinementRegistry` applies at runtime, built from each feature's `[tool.splent.refinement]`.

---

## Validation

The `--validate` flag runs a series of checks across all features in the product to detect collisions, conflicts, and misconfigured extension points. It exits with code `1` if any issue is found.

```bash
splent feature:xray --validate
```

### Checks performed

| # | Check | Result |
|---|-------|--------|
| 1 | **Services** | A service class in two features' contracts is an error, unless a refinement overrides it. |
| 2 | **Models** | The same model class in two features is an error. |
| 3 | **Routes** | The same route in two features is an error. |
| 4 | **Blueprints** | The same blueprint name in two features is an error. |
| 5 | **Commands** | A command listed twice **within one feature** is an error. Feature commands are namespaced (`feature:<name> <cmd>`), so the same name in two features never collides. |
| 6 | **Signals** | The same signal provided by two features is an error. |
| 7 | **Hooks** | Shared hook slots are counted as information. Hooks are additive by design. |
| 8 | **Layout hooks** | Unused layout slots are counted as information. |
| 9 | **Refinement targets** | Every override or extension must target a point the base feature declares extensible (and added routes need `routes = true`). One check per refinement entry. |

### Example output

```
  ── Validation ──

  ✅ All 10 checks passed.  (1 shared hook(s), 3 unused layout hook(s))
```

Each failure is printed as its own line (for example `  ❌ Model 'User' — collision: splent_feature_auth, splent_feature_admin`), followed by `  <n> issue(s) found, <m> passed.`

---

## Description

`feature:xray` reads each feature's contract (`[tool.splent.contract]` in `pyproject.toml`), including services, models, routes, hooks, commands, and signals, and its `[tool.splent.refinement]` section, to produce a complete picture of the product's integration surface. The features are those of `[tool.splent].features` plus the list for `SPLENT_ENV` (default `dev`). A pinned entry (`name@version`) is read from the product's `features/<namespace>/<name>@<version>` symlink or that exact cache snapshot, in the entry's own namespace. The editable checkout at the workspace root is read only for unversioned entries.

It is useful for the following.

- Understanding which slots in the product layout are filled and by whom
- Verifying that a refinement feature is correctly overriding its target
- Auditing the extension surface before releasing a feature
- Debugging template or service resolution issues
- Detecting collisions across features (services, models, routes, blueprints, commands, signals) via `--validate`

---

## See also

- [`feature:hooks`](/cli/feature/hooks). List hook registrations for a single feature
- [`feature:contract`](/cli/feature/contract). Infer and update the feature contract
- [Template system](/framework/template-system). How hooks work at runtime
- [Feature loading](/framework/feature-loading). The integration pipeline and RefinementRegistry
- [Extensibility](/foundations/extensibility). How extension points and refinements work
