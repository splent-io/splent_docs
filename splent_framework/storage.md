---
layout: default
title: Storage
parent: SPLENT Framework
permalink: /framework/storage
nav_order: 14
---

# Storage
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Every feature gets a folder of its own for the files it keeps, such as uploads, generated images or exports. Ask for it with `feature_storage(__name__)`. In production the whole storage is one volume, so the files survive a redeploy.

```python
import os

from werkzeug.utils import secure_filename

from splent_framework.storage import feature_storage

files = feature_storage(__name__)


def save_attachment(upload):
    name = secure_filename(upload.filename)
    upload.save(os.path.join(files.ensure("attachments"), name))
    return name
```

The file lands in `storage/notes/private/attachments/`.

## How the storage is laid out

```
storage/                  SPLENT_STORAGE_DIR, else the instance folder's storage/
├── notes/
│   ├── public/           served at /files/notes/...
│   ├── private/          never served, you send a file after your own check
│   ├── state/            locks, and anything the feature keeps for itself
│   └── tmp/              scratch folders, removed after use
└── reports/
    └── private/
```

`feature_storage(__name__)` reads the feature's name from the module, so `splent_io.splent_feature_reports.services` gets `reports`. You can pass the short name too, `feature_storage("reports")`.

No folder is created until you write.

---

## Storing a private file

```python
path = files.path("attachments", name)     # storage/notes/private/attachments/<name>
folder = files.ensure("attachments")       # the same folder, created if missing
```

Both raise `ValueError` for a path that leaves the feature's folder, such as `../../secret`.

---

## Serving a public file

```python
with open(os.path.join(files.ensure(public=True), "logo.png"), "wb") as out:
    out.write(image_bytes)

files.url("logo.png")    # "/files/notes/logo.png"
```

Pass `public=True` to `path` or `ensure` to work in the public folder. The framework serves it at `/files/<feature>/<path>`, with an hour of caching. Anything outside the public folder answers 404, private files included.

An uploaded file never runs code in your site. What the browser does with it depends on its type.

| File | In the browser |
|---|---|
| Images, audio, video, fonts, PDF, plain text | Opens in place |
| SVG | Opens in place and works in an `<img>`, but none of its scripts run |
| Anything else, such as HTML, XML or JavaScript | Downloads |

To serve public files from a route of your own, use `send_public_file`. It applies the same rules.

```python
from splent_framework.services.file_access import send_public_file


@notes_bp.route("/covers/<path:filename>")
def cover(filename):
    return send_public_file(files.path("covers", public=True), filename)
```

---

## Sending a private file after a check

Decide who may read the file, then send it with `send_protected_file`.

```python
from flask import abort
from flask_login import current_user, login_required

from splent_framework.services.file_access import send_protected_file


@notes_bp.route("/notes/<int:note_id>/attachment")
@login_required
def attachment(note_id):
    note = notes_service.get_or_404(note_id)
    if note.owner_id != current_user.id:
        abort(403)
    return send_protected_file(
        files.path("attachments", note.attachment_name),
        files.private_dir,
        mimetype=note.attachment_type,
        download_name=note.attachment_original_name,
    )
```

It answers 404 for a path outside the folder you give it, marks the answer `private, no-store`, and shows only PDFs and images inline. See [Protected files](/framework/access-control#protected-files).

With `PROTECTED_FILES_ACCEL_PREFIX` set, it hands the file to nginx as `<prefix>/<feature>/private/...`. Point that internal location at the storage's root.

---

## Working in a scratch folder

```python
with files.temp("import-") as folder:
    archive.extractall(folder)
    build_from(folder)
# the folder is gone here, whatever happened inside
```

`temp` makes a folder under `tmp/` and removes it when the block ends, even after an error. It sits on the same volume as your files, so moving a finished file into `private` is a rename.

A process that dies inside the block leaves its folder behind. Sweep those now and then, from a [task](/framework/tasks) for example.

```python
removed = files.sweep_temporaries(older_than=24 * 3600)
```

---

## Running one process at a time

```python
with files.lock("reindex"):
    rebuild_index()
```

`lock` holds a file lock in `state/` while the block runs. Every worker and container that mounts the same storage waits for it. A lock name is lowercase letters, digits and underscores.

With `blocking=False`, you get a `BlockingIOError` at once when someone else holds the lock.

```python
try:
    with files.lock("reindex", blocking=False):
        rebuild_index()
except BlockingIOError:
    flash(_("The index is already being rebuilt."), "info")
```

---

## Choosing where the storage lives

Set `SPLENT_STORAGE_DIR` in the app's config or the environment. Without it, the storage is the `storage` folder inside the app's instance folder, and `storage_root()` raises `RuntimeError` outside any app.

The production files that [`product:create`](/cli/product/create) writes set `SPLENT_STORAGE_DIR=/workspace/<product>/storage` and mount one named volume there.

This tells you where it is and which features have a folder.

```bash
flask storage where
```

---

## Moving files from an older layout

A feature that kept its files somewhere else says where in `init_feature`.

```python
import os

from splent_framework.storage import register_storage_move


def init_feature(app):
    old = os.path.join(app.instance_path, "protected_uploads", "notes")
    register_storage_move("notes", old)
```

The product's start runs [`splent storage:migrate`](/cli/database/storage-migrate) after the database migrations. It moves every entry of the old folder into the feature's private folder, once. Nothing is overwritten. A file that is already in the target stays where it was and is reported.

Files on a volume never move to a storage that is not on one. The start [stops and names the missing volume](/cli/database/storage-migrate).

To see what would move without moving anything, run `splent storage:migrate --dry-run`.

```python
register_storage_move(
    "notes",
    lambda app: os.path.join(app.static_folder, "uploads"),
    public=True,
    into="covers",
    only=lambda name: name.startswith("note-"),
)
```

| Option | Means |
|--------|-------|
| `source` | A path, or a function `(app) -> path` |
| `public` | Move into the public folder instead of the private one |
| `into` | A subfolder of that folder |
| `only` | `(name) -> bool`, the entries that are yours when several features shared the source |

---

## Reference

| Call | Gives |
|------|-------|
| `feature_storage(name_or_module)` | The `FeatureStorage` of a feature |
| `files.path(*parts, public=False)` | A path in the private or public folder |
| `files.ensure(*parts, public=False)` | That folder, created if missing |
| `files.url(*parts)` | The address of a public file |
| `files.temp(prefix="")` | A scratch folder for a `with` block |
| `files.sweep_temporaries(older_than)` | Removes scratch entries older than that many seconds, and answers how many |
| `files.lock(name, blocking=True)` | A lock for a `with` block |
| `files.root`, `files.private_dir`, `files.public_dir`, `files.state_dir` | The feature's folders |
| `storage_root(app=None)` | The storage itself |
| `register_storage_move(feature, source, *, public=False, into="", only=None)` | Where a feature's files were |
| `migrate_storage(app, dry_run=False)` | Moves them, and answers one report per move |
