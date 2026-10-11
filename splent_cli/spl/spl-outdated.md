---
layout: default
title: "spl:outdated"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/outdated
nav_order: 13
---

# spl:outdated
{: .no_toc }

Reports the products pinned to an older SPL model than one that exists. A pin by DOI keeps a build reproducible, so a product stays on its version until you move it, and this command tells you when it fell behind. It runs in **detached mode** and reads every product of the workspace.

---

## Example

```
splent spl:outdated

  spl:outdated

  cms_spl
  innosoft_app             pins v2, this workspace holds v3
  diversolab_app           pins v3, up to date

  2 product(s) checked, 1 behind
  Only this workspace was consulted. Add --remote to ask UVLHub.
```

Move a product forward with [`spl:pin`](/cli/spl/pin).

## Options

| Option | Description |
|--------|-------------|
| `--remote` | Also ask UVLHub whether the line has moved on. Needs a concept DOI. |

---

## What it checks

| Drift | Means | Compared with |
|-------|-------|---------------|
| Local | The workspace holds a newer model than the product pins, because someone published from the working copy here. No network | The working copy, else the newest cache entry. Never another product's pin or the CLI's built-in pin |
| Remote, with `--remote` | The line has moved on elsewhere | UVLHub, through the product's `concept_doi` recorded by [`spl:pin`](/cli/spl/pin), or the workspace model's when the product records none |

A product is behind only when the version labels show the reference is newer (v2 < v3 < v10). When there is no working copy or cache entry and the products pin different models, each is reported as differing from the others, not as behind.

## It never reports "up to date" on a guess

A product the command cannot judge is counted under "could not be determined", apart from the ones in sync. The concept DOI resolves to a landing page whose shape the CLI does not control, so an unrecognised shape lands here too.

```
pins <label>, this workspace holds <label>, could not tell which is newer
pins <label>, other products pin <labels>, could not tell which is newer
pins <label>, no concept DOI so the line cannot be checked
pins <label>, UVLHub did not say what the newest version is
no DOI recorded, run splent spl:pin
```

An unreachable UVLHub, or an answer other than 200, fails the command instead of reading as "nothing has changed".

## See also

- [`spl:publish`](/cli/spl/publish) creates the newer version.
