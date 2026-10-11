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

Downloads an SPL model from UVLHub by DOI into the local cache. Reading needs no account and no key. Only publishing goes through the marketplace, see [`spl:publish`](/cli/spl/publish). It runs in **detached mode**.

---

## Example

```bash
splent spl:fetch sample_splent_spl
```

```
  Downloading UVL from https://www.uvlhub.io/doi/<doi>/files/raw/<file>/
  UVL cached at /workspace/.splent_cache/spls/<name>@<version>/<name>.uvl
  Cached <name> at /workspace/.splent_cache/spls/<name>@<version>/<name>.uvl
```

## Options

| Option | Description |
|--------|-------------|
| `--force` | Download again even if the model is cached. |

---

## What it does

1. **Finds the DOI** in whatever records it, most authoritative first.
   1. The working copy `splent_spl_<name>/`.
   2. A product of the workspace that pins the SPL under `[tool.splent.spl_model]`.
   3. The `metadata.toml` a previous fetch left in the cache.
   4. The pin the CLI ships for `sample_splent_spl`, so a fresh workspace can fetch the tutorials' line before any product exists.
2. **Downloads** the model from `UVLHUB_URL` (`https://www.uvlhub.io` by default), unless it is already in the cache directory and `--force` is not given.
3. **Writes** it under `.splent_cache/spls/<name>@<version or DOI>/` (plain `<name>/` when the pin records neither), next to a `metadata.toml` describing the pin, and nowhere else.

A working copy is never overwritten. When you have one the command says so, since that copy wins when the model is read.

## Special cases

- **No DOI anywhere.** There is nothing to download, so it lists every path it looked in and how to record one.
- **A target outside the cache**, for example through a symlink. The download is refused.
  ```
  Error: Refusing to write the SPL model to <path>: it is not inside <cache root>.
  ```

## See also

- [`spl:pin`](/cli/spl/pin) records the DOI in a product.
- [`spl:info`](/cli/spl/info) shows what is on disk.
