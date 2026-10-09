---
layout: default
title: "spl:fetch"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/fetch
nav_order: 10
---

# spl:fetch
{: .no_toc }

Download an SPL model from UVLHub into the local cache.

---

## Usage

```
splent spl:fetch <spl_name> [--force]
```

Requires **detached mode**.

---

## Options

| Option | Description |
|--------|-------------|
| `--force` | Re-download even if the model is already cached. |

---

## Description

Reading a model needs **no account and no key**. The file is fetched
straight from UVLHub by DOI. Only publishing goes through the marketplace,
see [`spl:publish`](/cli/spl/publish).

The DOI comes from whatever records it, most authoritative first.

1. The working copy at `splent_spl_<name>/`, if you are editing the model
   here.
2. Any product in the workspace that pins the SPL under
   `[tool.splent.spl_model]` in its own `pyproject.toml`.
3. A previous fetch, from the `metadata.toml` left in the cache.
4. The pin the CLI ships for `sample_splent_spl`, so a fresh workspace can
   fetch the tutorials' line before any product exists.

   ```bash
   splent spl:fetch sample_splent_spl
   ```

The file lands under `.splent_cache/spls/<name>@<version or DOI>/` (plain
`<name>/` only when the pin records neither), next
to a `metadata.toml` describing the pin, and nowhere else. A working copy you are editing is never overwritten, and
deleting the cache costs one download. When you do have a working copy the
command says so, because that copy is what wins when the model is read.

```
  Downloading UVL from https://www.uvlhub.io/doi/<doi>/files/raw/<file>/
  UVL cached at /workspace/.splent_cache/spls/<name>@<version>/<name>.uvl
  Cached <name> at /workspace/.splent_cache/spls/<name>@<version>/<name>.uvl
```

Without `--force`, a model already in that cache directory is not
downloaded again.

The download is refused if its target would resolve outside
`.splent_cache/spls/`, for example through a symlink.

```
Error: Refusing to write the SPL model to <path>: it is not inside <cache root>.
```

Without a DOI anywhere there is nothing to download, so the command lists
every path it looked in plus how to record one.

`UVLHUB_URL` points the download at another UVLHub instance and defaults
to `https://www.uvlhub.io`.

---

## See also

- [`spl:pin`](/cli/spl/pin). Where the DOI is recorded
- [`spl:info`](/cli/spl/info). What is on disk right now
- [`spl:publish`](/cli/spl/publish). The other direction
