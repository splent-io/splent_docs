---
layout: default
title: Validation
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/validation
nav_order: 5
---

# Validation guardrails
{: .no_toc }

The framework validates refinement declarations at startup and through CLI commands, preventing invalid overrides before they cause runtime errors.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Startup validation

At startup, `FeatureManager` reads `[tool.splent.contract.extensible]` from every base feature and `[tool.splent.refinement]` from every refiner, and `validate_refinements()` (`refinement/validator.py`) checks them. Each error is prefixed with the refiner's name.

| Rule | Error message |
|------|---------------|
| Base feature exists in product | `"<refiner>: refines 'auth' but it is not declared in the product."` |
| Override targets an extensible point (service, template, hook) | `"<refiner>: overrides service 'X' from auth, but auth does not declare it as extensible."` |
| No duplicate overrides (a service, template or hook has one winner) | `"<refiner>: overrides service 'X' from auth, but it is already overridden by auth_sso."` |
| Extended model is declared extensible | `"<refiner>: extends model 'X' from auth, but auth does not declare it as extensible."` |
| Added routes target a base with `routes = true` | `"<refiner>: adds routes to blueprint 'x_bp' from auth, but auth does not declare routes as extensible."` |

Model extensions are **additive**, unlike overrides: several refiners may each add their own columns to the same extensible model, and a column that already exists is skipped rather than reported.

If any rule fails, the app refuses to start with a `FeatureError` that begins `Refinement validation failed:` and lists every error.

---

## CLI validation

```bash
splent feature:xray --validate
```

Runs the same validation without starting Flask. Use this in CI or before deploying.

### Visualizing refinements

```bash
splent feature:xray
```

```
  splent_feature_notes (refined by splent_feature_notes_tags)
       service: NotesService  ← overridden by splent_feature_notes_tags
         model: Notes  ← extended by splent_feature_notes_tags
          hook: notes.create.form_extra  ← splent_feature_notes_tags
          hook: notes.index.before_list  ← splent_feature_notes_tags
          hook: notes.index.note_extra  ← splent_feature_notes_tags
```

Use `--full` to see all extensible points, not just active connections.

---

## See also

- [Extension points](/foundations/extensibility/extension-points). Declaring what can be overridden
- [Refinement](/foundations/extensibility/refinement). The override mechanism
- [`feature:xray`](/cli/feature/xray). Visualize refinements
- [`product:validate`](/cli/product/validate). Full product validation
