---
layout: default
title: make fix-app
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/fix-app
nav_order: 8
---

# make fix-app
{: .no_toc }

Clear a dangling `SPLENT_APP` and return to detached mode.

---

## Usage

```
make fix-app
```

## What it does

Reads `SPLENT_APP` from `../.env` and does the following.

- **unset** → nothing to do (already detached).
- set and the product folder **exists** → nothing to do (valid).
- set but the product folder is **missing** → removes the `SPLENT_APP` line,
  returning the workspace to **detached mode**.

It is idempotent and never touches a valid selection.

If the workspace `.env` exists but you cannot read and write it, the command
changes nothing and exits 1 with
`Cannot read and write <path>, so it was left untouched.` and the hint
`Make it a regular file you own (for example: chmod 600 <path>), then re-run.`
The file is rewritten through a temp file next to it, keeping its mode (the mode of the target file when `.env` is a symlink).
Indented and `export`-prefixed definitions are matched and rewritten too.

## Why it matters

`SPLENT_APP` is written by [`splent product:select`](/cli/product/select). If you
later delete or rename that product folder, `SPLENT_APP` becomes *dangling* and
the in-container prompt turns yellow.

<span style="color:#d29922">`(my_product?)`</span> `/workspace$`

That `?` means "selected, but the folder is gone". `make fix-app` clears it so
you are back to a clean detached state.

## Example

```
🛠️  SPLENT fix-app

  [✔] Cleared dangling SPLENT_APP='old_product' → detached mode
      Re-select a product later with: splent product:select <name>
```

## When to use

- The prompt shows `(name?)` in yellow.
- `make env-check` reports a dangling `SPLENT_APP`.

## Related

- [`splent product:select`](/cli/product/select). Choose a product again afterwards.
- [`splent product:deselect`](/cli/product/deselect). The in-container way to detach.
