---
layout: default
title: "spl:list"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/list
nav_order: 2
---

# spl:list
{: .no_toc }

Lists every SPL model the workspace can name, with where each would be read from now and the version it is pinned to. It runs in **detached mode**.

---

## Example

```
splent spl:list
```

On a fresh workspace.

```
  SPL models (1)

  sample_splent_spl  not fetched  <version>
                     Sample SPLENT app, the product line the tutorials use
```

Nothing is on disk yet, but the CLI's built-in pin records a DOI, so [`spl:fetch sample_splent_spl`](/cli/spl/fetch) can download it.

---

## What it lists

It merges every source the workspace can resolve a model from.

- The working copies, `splent_spl_*/`.
- The models in `.splent_cache/spls/`.
- The models products pin by DOI, even when nothing is downloaded.
- The models the CLI ships a pin for, `sample_splent_spl`, the line every tutorial derives from. The built-in pin is the least authoritative source, so any product, working copy or cache entry that records something else for that name wins. It always counts, so the list is never empty.

| State | Meaning |
|-------|---------|
| `editing` | A working copy holds the `.uvl`, and it wins over everything else |
| `cached` | Resolvable offline from `.splent_cache/spls/` |
| `not fetched` | A DOI is recorded, so [`spl:fetch`](/cli/spl/fetch) will get it |
| `no model` | Nothing on disk and no DOI, so nothing can resolve it |

## See also

- [`spl:info`](/cli/spl/info) shows everything about one model.
- [`spl:outdated`](/cli/spl/outdated) shows which products fell behind.
