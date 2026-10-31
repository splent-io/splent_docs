---
layout: default
title: storage:migrate
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/storage-migrate
nav_order: 10
---

# storage:migrate
{: .no_toc }

Moves the files each feature kept in an older place into its own folder of the product's [storage](/framework/storage). The product's start runs it after the database migrations, so you rarely type it yourself.

---

## Example

```
splent storage:migrate
```

```
  notes            12 from /workspace/my_app/instance/protected_uploads/notes
  storage /workspace/my_app/storage: 12 moved.
```

Add `--dry-run` to see what would move, without moving anything.

```
splent storage:migrate --dry-run
```

## Options

| Option | Description |
|--------|-------------|
| `--dry-run` | Says what would move, and moves nothing |

## What it does
{: #description }

It needs a selected product (`SPLENT_APP`), because it builds the product's app to learn where each feature's files were. A feature says so with `register_storage_move` in its `init_feature`.

For each of those places, every entry moves into the feature's folder. What moved is gone from the old place, so a second run finds nothing and prints only the closing line.

A file that is already in the feature's folder stays where it was. The line of that feature ends with `, N already in its folder`, and nothing is overwritten.

## See also

- [Storage](/framework/storage#moving-files-from-an-older-layout), declaring where a feature's files were.
- [`db:upgrade`](/cli/database/upgrade), which the product's start runs just before.
