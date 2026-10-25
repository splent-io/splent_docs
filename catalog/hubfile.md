---
layout: default
title: hubfile
parent: Feature catalog
permalink: /catalog/hubfile
feature: splent_feature_hubfile
---

# hubfile
{: .no_toc }

The files of a dataset, of any type a hub takes: one storage that keeps them by key, the upload sessions that stage them, the registry of file types that says what a hub accepts, and the file workbench of the dataset page. It knows no file type of its own beyond a generic one; [uvl](/catalog/uvl) registers the UVL model.

- **Package** [`splent-io/splent_feature_hubfile`](https://git.splent.io/splent-io/splent_feature_hubfile)
- **Requires** auth, dataset 0.10.0 or later
- **In the OpenHubs line** mandatory, in `repositorio`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Storage by key

`StorageService` keeps every file under a key, never under a path built by hand.

```text
datasets/<dataset_id>/src/<hubfile_id>               a file of a dataset
datasets/<dataset_id>/derived/<hubfile_id>/<format>  what is derived from it
uploads/<upload_id>/<staged_id>                      a file staged for an upload
tmp/<stamp>-<token>/                                 temporaries, swept once they expire
trash/<stamp>_dataset_<dataset_id>/                  what a deletion took
```

A key names neither the owner nor the file, so a transfer of a dataset is an update of its owner and a name with spaces, accents or `..` is only a column. A replaced content gets a key of its own, and what was derived from the old one goes with it. The row says where its file is (`storage_key`), its checksum and its type (`artifact_type`).

The keys live in a backend, `LocalStorageBackend`, a folder under `HUBFILE_STORAGE_ROOT`, by default the `hubfile` folder of the product's [protected uploads](/cli/clear/uploads#which-directory). `StorageBackend` is the interface another one (S3) implements. Nothing is written over: a file is written next to its key and renamed onto it.

Inside a transaction a file is placed at its key at once, and the transaction decides what stays: once it commits, the staged copy goes; if it rolls back, the placed file goes. A committed row always has its bytes, and a deleted file goes to the trash once the deletion commits.

`StorageService.manifest(dataset, derived=False)` lists what a deposit holds, from the rows, and `write_manifest` writes its ZIP whole or not at all, the same bytes for the same files. dataset packages every publication this way.

### The layout of hubfile 0.4

hubfile 0.4 and earlier kept the files in their owner's folder, `user_<owner>/dataset_<id>/...`. A row without a key is read from there until `storage-migrate` moves it, dataset by dataset, checking the size and checksum of each file against its row.

```bash
splent feature:hubfile storage-migrate --dry-run -v
splent feature:hubfile storage-migrate
splent feature:hubfile storage-migrate --reverse
```

## Uploads

An upload under way has an id and a row (`upload_session`), and each file staged in it another (`staged_file`). Each file the upload zone sends is checked as its type asks, a ZIP unpacked within the limits below and each file in it checked, and what passes is staged. dataset takes the parts the form names, in the transaction that creates the dataset. No GET deletes anything, another account's upload is a 404 and an expired one a 410.

A ZIP is unpacked into its files, its folders kept, unless the product sets `HUBFILE_UNPACK_ARCHIVES = false`: a `.zip` is then a file like any other, which a type has to take (the generic one with `["*"]` does).

The zone also imports a file, or the files of a folder, from a GitHub repository, through `/hubfile/upload-github` and `/hubfile/list-github-files`. A product that sets `HUBFILE_GITHUB_IMPORT = false` has neither the routes nor that part of the zone.

An upload lasts `HUBFILE_UPLOAD_EXPIRY_HOURS` after its last file. `uploads-cleanup` removes the expired ones, and runs from cron.

```text
0 * * * * docker exec <web container> bash -lc 'cd /workspace && splent feature:hubfile uploads-cleanup'
```

## The file types a hub takes

`artifacts.py` keeps the registry. A type is registered by the feature that knows it, with the configuration keys of its extensions and of its largest file.

| Type | Registered by | Takes |
|------|---------------|-------|
| `uvl` | [uvl](/catalog/uvl) | `UVL_EXTENSIONS`, up to `UVL_MAX_SIZE`, with a syntax check and derived formats |
| `file` | hubfile | `HUBFILE_FILE_EXTENSIONS`, nothing until a product names them (`["*"]` for any file), up to `HUBFILE_FILE_MAX_SIZE` |

| Function | What it adds to a type |
|----------|------------------------|
| `register_ingest_validator(type, fn)` | A check, `fn(path, name)` answering what is wrong |
| `register_ingest_handler(type, fn)` | What runs as a file joins a dataset (uvl gives a model its feature model) |
| `register_removal_handler(type, fn)` | What runs as a file leaves a dataset that stays |
| `register_derived_format(name, extension, type)` | What a feature derives from each file of the type, so an archive carries it |

A file every check takes is stored, and one any check refuses is not, wherever it comes from: the zone, a ZIP, GitHub, an import, the API, a replaced file or a new version. What the forms call the files and the extensions their inputs take come from the same registry, as the template globals `hubfile_files_noun` and `hubfile_accept`. A type may also check a file in the browser, in `window.SPLENT.hubfile.fileChecks`.

The upload route takes a request as large as the largest file of any type or the largest ZIP, plus 1 MiB, and no other route does, so nginx's `client_max_body_size` needs that much.

## Copies, removals and aliases

`HubfileService.copy_into(dataset_id, hubfile)` adds a copy to another dataset under a key of its own, with what is derived from it, which is how dataset starts a version draft. `remove(hubfile)` takes a file out of a dataset that stays, running its type's removal handlers, and its content goes to the trash once the removal commits.

A renamed file keeps its addresses. `hubfile_alias` holds the folder and the name a file had, and `/hubfiles/raw/<id>/<old name>` and the old paths under `/doi/<doi>/files/` and `/records/<public_id>/files/` answer a 308 to the current ones. A file of the dataset that has the name now always wins over an alias.

## Where a file is read

| Address | What it answers |
|---------|-----------------|
| `/hubfiles/raw/<id>/<name>` | Its content |
| `/hubfiles/download/<id>` | Its content, as a download |
| `/doi/<doi>/files/<name>`, `/doi/<doi>/files/raw/<path>/` | Its page and its content, for a dataset with a DOI |
| `/records/<public_id>/files/<name>`, `/records/<public_id>/files/raw/<path>` | The same under the canonical landing, for any published dataset |
| `/datasets/unsynchronized/<id>/files/<file id>` | A draft's file, for whoever may read the draft |

A file's page is under its dataset's landing: `/doi/<doi>/files/` for a DOI, the addresses uvlhub froze, and `/records/<public_id>/files/` for an identifier of the hub's own, as [local_publication](/catalog/local-publication) gives. The workbench puts that page in the address bar, so a reader who opens a file of a published dataset can share it, with or without a session. A draft has no landing, and its owner reads its files at the draft's address.

A raw address answers a file on the hub's own origin, whatever its owner uploaded, so nothing a file holds runs there. A PDF, a PNG, a JPEG, a GIF or a WebP goes out as what it is, and any other file as `text/plain`, an HTML page or an SVG drawing included. Every answer says `X-Content-Type-Options: nosniff` and `Content-Security-Policy: sandbox`. A public file of a published dataset is open to every site without credentials (`Access-Control-Allow-Origin: *`) at its three raw addresses, which is how flamapyIDE and FactLabel read a UVL model, as text, from their own sites; a draft's file is not.

The endpoints are `raw_file` and `view_file_by_doi`. `raw_uvl` and `view_uvl_with_doi`, their names up to 0.9.0, still build and answer the same addresses until the next minor.

## Who reads a file

Whoever may read its dataset. Every route that serves a file asks dataset's `DatasetAccessPolicy`, and anyone else gets a 404, as for a file that does not exist. A withdrawn dataset's files answer 410, or 451 for a legal reason.

## The file workbench

The dataset page's workbench shows any file as text, with a picker and an export menu. What a kind of file adds comes from the feature that knows it, through slots, so hubfile imports none of them.

| Slot | What goes in |
|------|--------------|
| `hubfile.workbench.panel(kind)` | What the workbench and the upload zone call the files of a hub whose one type is `kind`: "file" and "files" by default, "model" and "models" for uvl's, and where the workbench remembers its collapsed panels |
| `hubfile.workbench.file_view(hubfile)` | How a file is shown: its CodeMirror mode, logo and label |
| `hubfile.workbench.export_items`, `hubfile.workbench.file_urls` | The export entries and their URLs (uvl: Glencoe, DIMACS, SPLOT, LaTeX) |
| `hubfile.workbench.actions`, `hubfile.workbench.dialogs` | Buttons of the panel's header and the dialogs they open |
| `hubfile.workbench.side_panel` | A panel beside the file's (factlabel's FM Fact Label) |
| `hubfile.workbench.scripts`, `hubfile.workbench.content` | Scripts after CodeMirror, and fields of the file's workbench content |

hubfile fills dataset's `dataset.form.upload`, `dataset.form.scripts` and `dataset.view.*` slots with its upload zone, file tree and workbench, and its upload zone is the provider of dataset's upload contract.

`hubfile-created` is sent once a file's content is at its key, and `hubfile-viewed` and `hubfile-downloaded` when somebody reads one, which statistics counts. An account that goes takes its uploads under way with it, and its visits and downloads stay counted without it.

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `HUBFILE_TASKS_MODE` | enum | `""` | deploy | How the processing of the domain features runs. Empty is thread. One of `""`, `thread`, `rq`, `sync`. |
| `HUBFILE_STORAGE_ROOT` | str | `""` | deploy | Where the files are kept. Empty is the hubfile folder of PROTECTED_UPLOADS_DIR. |
| `HUBFILE_STORAGE_BACKEND` | enum | `"local"` | deploy | The store that holds the files. One of `local`. |
| `HUBFILE_UPLOAD_EXPIRY_HOURS` | int | `24` | deploy | Hours an upload under way, and any other temporary, lasts before it is swept. At least `1`. |
| `HUBFILE_FILE_EXTENSIONS` | list | `[]` | derivation | Extensions of the generic file type, ["*"] for any file. Empty takes none. Matches `\*\|\.?[A-Za-z0-9][A-Za-z0-9._-]*`. |
| `HUBFILE_FILE_MAX_SIZE` | size | `"20M"` | derivation | Largest file of the generic type, as 20M, 1G or a number of bytes. 0 means no limit. |
| `HUBFILE_UNPACK_ARCHIVES` | bool | `true` | derivation | Whether an uploaded ZIP is unpacked into its files. False keeps it as a file of the type that takes it. |
| `HUBFILE_ZIP_MAX_SIZE` | size | `"100M"` | derivation | Largest ZIP an upload takes, before it unpacks. 0 means no limit. |
| `HUBFILE_MAX_UNZIPPED_BYTES` | int | `536870912` | derivation | Most bytes the ZIPs of one upload may unpack to. At least `1`. |
| `HUBFILE_MAX_FILES` | int | `20000` | derivation | Most files the ZIPs of one upload may hold. At least `1`. |
| `HUBFILE_MAX_ZIP_RATIO` | int | `200` | derivation | Most a file of more than 1 MiB may grow from its compressed size. At least `1`. |
| `HUBFILE_GITHUB_IMPORT` | bool | `true` | derivation | Whether the upload zone imports files from GitHub. False leaves out its part of the zone and its routes. |

A ZIP over `HUBFILE_MAX_UNZIPPED_BYTES`, `HUBFILE_MAX_FILES` or `HUBFILE_MAX_ZIP_RATIO` is refused with the reason, and leaves nothing unpacked.

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:hubfile storage-migrate [OPTIONS]` | Move the files of the old layout (user_&lt;owner&gt;/dataset_&lt;id&gt;/...) to their keys. |
| `splent feature:hubfile uploads-cleanup [OPTIONS]` | Remove the expired uploads under way and the old temporaries. |

## See also

- [dataset](/catalog/dataset), whose files these are.
- [uvl](/catalog/uvl), the file type of uvlhub.
- The [README](https://git.splent.io/splent-io/splent_feature_hubfile) for the migration of uvlhub.io's files and every route.
