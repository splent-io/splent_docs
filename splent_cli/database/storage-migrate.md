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

`storage:migrate` moves each feature's files into the feature's own folder of the product's [storage](/framework/storage). The product's start runs it after the database migrations, so you rarely type it yourself.

```bash
splent storage:migrate
```

```
  notes            12 from /workspace/my_app/instance/protected_uploads/notes
  storage /workspace/my_app/storage: 12 moved.
```

`--dry-run` prints the same lines, ending in `would move`, and moves nothing.

A feature names the places its files may be with `register_storage_move` in its `init_feature`. See [Moving files from an older layout](/framework/storage#moving-files-from-an-older-layout).

A file that is already in the feature's folder is never overwritten. That feature's line ends with `, N already in its folder`. A second run finds nothing to move and prints only the closing line.

It needs a selected product (`SPLENT_APP`).
