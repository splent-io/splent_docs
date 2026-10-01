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

List every SPL model the workspace can name.

---

## Usage

```
splent spl:list
```

Requires **detached mode**.

---

## Description

The sources below are merged, which between them cover every model the
workspace can resolve.

- The models you are editing, `splent_spl_*/`.
- The models already in `.splent_cache/spls/`.
- The models your products pin by DOI, even when nothing has been
  downloaded yet.
- The models the CLI ships a pin for. Today that is `sample_splent_spl`,
  the line every tutorial derives from, so a workspace fresh from
  [Getting started](/getting-started) already lists it. The built-in pin
  is the least authoritative source: any product, working copy or cache
  entry that records something else for that name wins.
- A leftover `splent_catalog/` in a legacy workspace, until
  [`spl:migrate-catalog`](/cli/spl/migrate-catalog) has run.

Each row gives the name, where that model would be read from right now,
and the pinned version when one is known, with the description underneath.

```
  SPL models (1)

  sample_splent_spl  not fetched  <version>
                     Sample SPLENT app, the product line the tutorials use
```

That is a fresh workspace: nothing is on disk yet, but the built-in pin
records a DOI, so [`spl:fetch sample_splent_spl`](/cli/spl/fetch) can
download it. With no model known at all, the command prints
`No SPL models known to this workspace.` and suggests
`splent spl:create <name>`.

| State | Meaning |
|-------|---------|
| `editing` | A working copy holds the `.uvl`, and it wins over everything else |
| `cached` | Resolvable offline from `.splent_cache/spls/` |
| `not fetched` | A DOI is recorded, so [`spl:fetch`](/cli/spl/fetch) will get it |
| `no model` | Nothing on disk and no DOI. Nothing can resolve it |

A workspace that predates the DOI pin has a `splent_catalog` holding every
DOI and no product carrying one, so every row reads `no model`. That case
is detected and counted (`N of these are still described only by
splent_catalog.`), and the command names
[`spl:migrate-catalog`](/cli/spl/migrate-catalog).

---

## See also

- [`spl:info`](/cli/spl/info). Everything about one of them
- [`spl:outdated`](/cli/spl/outdated). Which products fell behind
