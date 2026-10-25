---
layout: default
title: backup
parent: Feature catalog
permalink: /catalog/backup
feature: splent_feature_backup
---

# backup
{: .no_toc }

Encrypted backups of a product, off the host: the database and the file volumes, with one stamp, kept as long as the retention says, a command that checks the files the database names against the disk, and a restore drill that proves a backup can be brought back.

- **Package** [`splent-io/splent_feature_backup`](https://git.splent.io/splent-io/splent_feature_backup)
- **Requires** no feature. The database it backs up is the framework's
- **In the OpenHubs line** optional, in `plataforma`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## What a backup is

The database, dumped with `mariadb-dump --single-transaction`, and every storage root of `BACKUP_PATHS` as a tar. Each part is gzipped and encrypted with [age](https://age-encryption.org) to the public keys of `BACKUP_AGE_RECIPIENTS`, and sent to a directory mounted from another machine or to an S3-compatible bucket, with a manifest that lists the parts and their sha256.

```
20261024T030000Z-daily/
    database.sql.gz.age
    files-protected_uploads.tar.gz.age
    manifest.json
```

The server holds the public keys only, so it writes backups it cannot read, and so does whoever reaches the destination. A backup is complete exactly when its manifest is there. The database goes first and the files after it, since files only grow while a backup runs. Old backups go after `BACKUP_RETENTION_DAYS`, except the newest `BACKUP_KEEP_MIN`, so a backup that stopped running never deletes the last good ones. Elasticsearch and Redis are not backed up: the index is rebuilt from the database and the files, and sessions and queued jobs are transient.

## In a product

1. Add `backup` to the line's model and attach it.
2. Name the storage roots and the rows that name a file, in `[tool.splent.config]`.

   ```toml
   BACKUP_PATHS = ["/workspace/<product>/protected_uploads"]
   BACKUP_VERIFY_FILES = ["Hubfile.get_full_path:size"]
   ```

3. Mount the destination into the web container in `docker/docker-compose.prod.yml` and set `BACKUP_DESTINATION=/backups` in `deploy/.env`, or give an `s3://` destination.
4. Generate the key pair on your own machine, never on the server (`age-keygen -o backup.key`), keep the private key safe, and put the public key in `deploy/.env`. `BACKUP_DESTINATION` and `BACKUP_AGE_RECIPIENTS` are required, so the deployment refuses to start without them and [`product:deploy`](/cli/product/deploy) asks for them.
5. Schedule the daily backup on the host.

   ```
   15 3 * * * docker exec -u splent <product>_web_deploy splent feature:backup run --tag daily
   ```

## Checking and restoring

`verify` reads every row `BACKUP_VERIFY_FILES` names and looks for its file with the size the row says, and exits 1 when one is missing. Run it before the first backup and after any migration of the files.

The drill restores a backup into a scratch database and directory, checks every row against the restored files and the migration revisions against the manifest, and removes both, never touching the live data. The private key comes from your machine on standard input, so it never lands on the server's disk.

```bash
ssh <server> 'docker exec -i -u splent <product>_web_deploy splent feature:backup restore latest --identity-file -' < backup.key
```

`restore <stamp> --live --yes` restores for real, in a one-off container of the web service with the web container stopped (and autodeploy paused). Every part is fetched, checked against its sha256 and decrypted before anything is replaced, and what was in a storage root is moved aside, never deleted. Reindex the search afterwards.

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `BACKUP_DESTINATION` | str | required | deploy | A directory mounted from another machine, or s3://bucket/prefix. |
| `BACKUP_AGE_RECIPIENTS` | list | required | deploy | The age public keys every backup is encrypted to. Matches `age1[0-9a-z]+`. |
| `BACKUP_AGE_IDENTITY` | secret | `""` | deploy | An age private key, for a restore only. |
| `BACKUP_PATHS` | list | `[]` | deploy | The directories archived with the database. Empty means the protected uploads directory. |
| `BACKUP_RETENTION_DAYS` | int | `30` | deploy | Days a backup is kept. At least `1`. |
| `BACKUP_KEEP_MIN` | int | `7` | deploy | Backups kept whatever their age. At least `1`. |
| `BACKUP_STAGING_DIR` | str | `""` | deploy | Where a backup is put together. Empty means the system's temporary directory. |
| `BACKUP_S3_ENDPOINT` | str | `""` | deploy | The S3-compatible endpoint, https://... Empty means AWS. |
| `BACKUP_S3_REGION` | str | `""` | deploy | The bucket's region, when it asks for one. |
| `BACKUP_S3_ACCESS_KEY_ID` | secret | `""` | deploy | The bucket's access key, from the environment only. |
| `BACKUP_S3_SECRET_ACCESS_KEY` | secret | `""` | deploy | Its secret, from the environment only. |
| `BACKUP_VERIFY_FILES` | list | `[]` | derivation | The rows that name a file: &lt;Model&gt;.&lt;path&gt;[:&lt;size&gt;]. Matches `[A-Za-z_][A-Za-z0-9_]*\.[A-Za-z_][A-Za-z0-9_]*(:[A-Za-z_][A-Za-z0-9_]*)?`. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:backup list [OPTIONS]` | The complete backups at the destination, newest first. |
| `splent feature:backup prune` | Delete the backups the retention no longer keeps. |
| `splent feature:backup restore STAMP [OPTIONS]` | Restore a backup into a scratch database and directory, and check it. |
| `splent feature:backup run [OPTIONS]` | Back up the database and the files, encrypted, to the destination. |
| `splent feature:backup verify [OPTIONS]` | Check that every file the database names is on disk, with its size. |

On a production server they run in the web container, as the app's user, which owns the files.
