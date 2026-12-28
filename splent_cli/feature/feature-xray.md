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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:xray` shows how the features of your product fit together. You see who fills each layout slot, and what each refiner overrides or extends.

```bash
splent feature:xray
```

```
  Feature X-Ray · my_first_app

  my_first_app (product layout)
      template: base_template.html
          hook: layout.anonymous_sidebar  ← splent_feature_notes
          hook: layout.authenticated_sidebar  ← splent_feature_notes, splent_feature_reports
                3 unused: layout.head, layout.scripts, layout.modals

  splent_feature_notes (refined by splent_feature_notes_tags)
       service: NotesService  ← overridden by splent_feature_notes_tags
         model: Notes  ← extended by splent_feature_notes_tags

  splent_feature_notes_tags (refines splent_feature_notes)
       service: NotesService → NotesServiceWithTags
         model: Notes + NotesTagsMixin

  No active refinements for splent_feature_reports, splent_feature_landing

  2 refinement(s) across 1 feature(s).
```

| Section | Shows |
|---------|-------|
| Product layout | The slots of `[tool.splent.layout]` in the product's `pyproject.toml` (`base_template` and `hooks`), each with the features that fill it, in load order |
| A feature with `[tool.splent.contract.extensible]` | The points a refiner overrides or extends, and the hooks another feature fills |
| A feature without extension points | What its contract provides |
| A refiner | What it overrides (`→`) or extends (`+`) |

---

## Checking for collisions

```bash
splent feature:xray --validate
```

```
  ── Validation ──

  ✅ All 10 checks passed.  (1 shared hook(s), 3 unused layout hook(s))
```

Each failure is one line, followed by `<n> issue(s) found, <m> passed.`, and the command exits 1.

```
  ❌ Model 'Notes', collision: splent_feature_notes, splent_feature_dashboard
```

| Check | Fails when |
|-------|------------|
| Services | A service class is in two contracts and no refinement overrides it |
| Models | The same model class is in two features |
| Routes | The same route is in two features |
| Blueprints | The same blueprint name is in two features |
| Commands | A command is listed twice within one feature. Two features never collide, since their commands are namespaced |
| Signals | Two features provide the same signal |
| Hooks | Never. Shared slots are counted |
| Layout hooks | Never. Unused slots are counted |
| Refinement targets | A refiner overrides or extends a point its base does not declare extensible, or adds routes when the base lacks `routes = true`. One check per refinement entry |

---

## Stale contracts

When the source of an editable feature is newer than its `pyproject.toml`, xray asks `Update stale contracts now?`. Yes refreshes the contract as [`feature:contract --write`](/cli/feature/contract) does.

With no terminal, as in CI, it prints `Run: splent feature:contract <feature> --write` and uses the contracts as they are. Pinned features are never checked.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | Only this feature. Without it, every feature of the product |
| `--services` | Service classes and their overrides |
| `--templates` | Template files and their overrides |
| `--models` | Model classes and their extensions |
| `--routes` | Routes and the routes refiners add |
| `--hooks` | Hook registrations and the slots they fill |
| `--commands` | The commands the feature contributes |
| `--signals` | The signals the feature provides |
| `--validate` | Run the [collision checks](#checking-for-collisions) |
| `--full` | Every extension point, idle ones marked `(extensible)`, and every unused layout slot |

Of the filters from `--services` to `--signals`, only the last one you give applies.

It needs a selected product (`SPLENT_APP`) and reads `[tool.splent].features` plus the list for `SPLENT_ENV` (`dev` when unset). A pinned entry is read from its `features/<namespace>/<name>@<version>` link or that exact snapshot, an unversioned one from the workspace root.

| Message | What to do |
|---------|------------|
| `Feature '<name>' not found in product.` | Use a name the product declares. Exits 1 |
| `pyproject.toml not found.` | Select a product that exists. Exits 1 |

[Extensibility](/foundations/extensibility) covers extension points and refinements.
