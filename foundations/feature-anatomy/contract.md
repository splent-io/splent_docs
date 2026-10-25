---
layout: default
title: Contract and dependencies
parent: Feature anatomy
grand_parent: Foundations
permalink: /foundations/feature-anatomy/contract
nav_order: 4
---

# Contract and dependencies
{: .no_toc }

Every feature declares in its `pyproject.toml` what it provides, what it requires and what others may override. [`feature:contract --write`](/cli/feature/contract) generates the declaration from the source, and `feature:release` refreshes it.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Feature contract

This is the contract of `splent_feature_notes`, with long lists cut and a comment at each cut.

```toml
[tool.splent.contract]
description = "Notes with a list, an editor and an admin screen"
archetype = "full"

[tool.splent.contract.provides]
routes     = ["/admin/notes", "/notes/", "/notes/<int:note_id>/delete", "/notes/create"]  # plus the /admin/notes/... edit and delete routes
blueprints = ["notes_bp"]
models     = ["Notes"]
commands   = ["export-notes", "purge-drafts"]
hooks      = ["layout.authenticated_sidebar", "layout.sidebar.authenticated.items"]  # plus two more
services   = ["NotesService"]
signals    = ["note-created", "note-deleting"]
translations = ["es"]
docker     = []

[tool.splent.contract.requires]
features = []
env_vars = ["NOTES_NAV", "NOTES_PAGE_SIZE", "NOTES_PATH", "NOTES_PLACEHOLDER"]  # plus two for attachments
signals  = []
```

What each field is inferred from, and which fields survive regeneration, is in [The feature contract](/foundations/sources-of-truth/pyproject#the-feature-contract). When `config.py` is missing, `feature:contract --write` offers to run `feature:inject-config`.

A few things this contract shows.

- **`notes` sends no mail.** A feature that tells authors about a new note listens to `note-created`, which `NotesService.create` sends, and `notes` never learns it is there.
- **`note-deleting`** is sent while a note is being deleted, so a feature whose rows point at the note removes them in the same transaction. [Signals](/framework/signals) describes how a feature defines, sends and receives them.
- **`env_vars`** names every variable the feature's `config.py` reads, so a product sees what it can set without reading the code.

---

## Extension points

A feature also declares which of its parts are safe to override.

```toml
[tool.splent.contract.extensible]
services  = ["NotesService"]
templates = ["notes/create.html", "notes/index.html"]  # plus three more
models    = ["Notes"]
hooks     = ["notes.create.form_extra", "notes.index.before_list"]  # plus three more
routes    = true
```

`routes = true` means the feature defines a blueprint, so a refiner may add routes to it. See [Extension points](/foundations/extensibility/extension-points).

---

## Dependency rules

Dependencies between features are declared in the UVL model, and one rule follows from them.

> **If A depends on B (`A => B`), A may import from B, and B never imports from A.**

| Allowed | Forbidden |
|---------|-----------|
| `reports` imports from `notes` | `notes` imports from `reports` |
| `pdf_export` imports from `reports` | `reports` imports from `pdf_export` |

To reach a feature that depends on yours, use [signals](/foundations/feature-lifecycle/signals), never an import. [`product:validate`](/cli/product/validate) checks the rule.

```bash
splent product:validate
```

---

## Naming conventions

| Element | Convention | Example |
|---------|------------|---------|
| Package name | `splent_feature_<name>` | `splent_feature_notes` |
| Namespace | `splent_io` | `splent_io.splent_feature_notes` |
| Blueprint | `<name>_bp` | `notes_bp` |
| Template directory | `templates/<name>/` | `templates/notes/` |
| Bundle file | `<name>.bundle.js` | `notes.bundle.js` |
| Seeder class | `<Name>Seeder` | `NotesSeeder` |
| Service class | `<Name>Service` | `NotesService` |

---

## Creating a feature

```bash
splent feature:create splent-io/splent_feature_notes
```

It scaffolds the whole directory structure. See [`feature:create`](/cli/feature/create).

---

## See also

- [pyproject.toml](/foundations/sources-of-truth/pyproject#in-a-feature). The contract format and how each field is inferred
- [`feature:contract`](/cli/feature/contract). Infer the contract from the source
- [`feature:install`](/cli/feature/install). Checks contract dependencies before installing
- [Extension points](/foundations/extensibility/extension-points). How refinements use the contract
