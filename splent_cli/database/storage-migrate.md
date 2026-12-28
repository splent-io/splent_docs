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

In a container, the storage must be on a volume when the old files are. Otherwise the command stops before moving anything, and so does the product's start.

```
splent_framework.storage.StorageNotKept: The files in /workspace/my_app/src/my_app/static/uploads are on a volume, and the storage, /workspace/my_app/storage, is not. Moved there, they would be lost with this container. Nothing was moved. Mount a volume at /workspace/my_app/storage and start again.
```

Add the volume to the `web` service of `docker/docker-compose.prod.yml`, run [`splent product:build`](/cli/product/build) and start again.

```yaml
    volumes:
      - my_app_web_deploy_storage:${SPLENT_STORAGE_DIR:-/workspace/my_app/storage}

volumes:
  my_app_web_deploy_storage:
```

It needs a selected product (`SPLENT_APP`).
