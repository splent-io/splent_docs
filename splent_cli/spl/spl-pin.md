---
layout: default
title: "spl:pin"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/pin
nav_order: 12
---

# spl:pin
{: .no_toc }

Records, by DOI, which SPL model the active product derives from, in the product's own `pyproject.toml`. A name alone cannot be downloaded, so with the DOI next to it, deriving the product needs only its repository and UVLHub, never the marketplace. It needs an **active product**, and writes into it.

---

## Example

```
splent spl:pin cms_spl

  innosoft_app now pins cms_spl
    was          v2 (10.5281/zenodo.21610290)
    doi          10.5281/zenodo.21610307
    concept doi  10.5281/zenodo.21610306
    version      v3
    recorded in  /workspace/innosoft_app/pyproject.toml
```

The `was` line appears only when the DOI changes. The product's `pyproject.toml` now holds this.

```toml
[tool.splent]
spl = "cms_spl"

[tool.splent.spl_model]
mirror = "uvlhub.io"
doi = "10.5281/zenodo.21610307"
concept_doi = "10.5281/zenodo.21610306"
version = "v3"
```

`doi` pins the exact bytes, as `org/repo@version` pins a feature. `concept_doi` names the line across versions, which lets [`spl:outdated`](/cli/spl/outdated) say "you pin v2, the line is on v5".

## Options

| Option | Description |
|--------|-------------|
| `<spl_name>` | Optional when the product declares one under `[tool.splent].spl`. |
| `--doi` | The version DOI to pin, what gets downloaded. |
| `--concept-doi` | The line's DOI, stable across versions. Used to report drift. |
| `--version` | A version label, for people reading the file. |
| `--mirror` | Defaults to `uvlhub.io`. |
| `--switch` | Move the product to another SPL line, updating `[tool.splent].spl`. |

---

## What it does

1. **Picks the pin.** Without options it adopts the model this workspace holds, the working copy or else the newest cache entry, which after [`spl:publish`](/cli/spl/publish) is the DOI just minted. A product that pins nothing yet falls back to the CLI's built-in pin (`sample_splent_spl` in a fresh workspace). Another product's pin is never adopted, and the built-in pin never replaces one the product has. With `--doi` it pins exactly that DOI, which is what a deployment reproducing an older build needs, keeping the version and file only from a source that records the same DOI.
2. **Only moves forward.** A product that pins a newer model keeps it.
3. **Checks the SPL name.** When the product declares none, it writes `spl = "<spl_name>"` in the same edit. When it declares another, it refuses unless `--switch`.
4. **Writes the block.** It replaces the block when it exists, or appends it at the end of the file, never in the middle of `[tool.splent]`, where a sub-table would reparent every key after it. A header followed by a comment, such as `[tool.splent.spl_model]  # managed`, is recognised. Every value is escaped, the text is parsed and checked (SPL name and DOI) before writing, and the write is atomic, so a failure leaves the file as it was.

A `file` key is written whenever the pin carries one, the model's file name on UVLHub, which is not always `<name>.uvl` (v3 of the sample line published `sample_splent_app.uvl`).

## Special cases

- **The product pins a newer model.** The pin stays, the command says so and exits 0, then prints the usual summary with the kept pin.
  ```
    'innosoft_app' already pins cms_spl v4 (10.5281/zenodo.21610400), newer than the v3 (10.5281/zenodo.21610307) this workspace holds. Keeping it.

    innosoft_app now pins cms_spl
      doi          10.5281/zenodo.21610400
      concept doi  10.5281/zenodo.21610306
      version      v4
      recorded in  /workspace/innosoft_app/pyproject.toml
  ```
- **Nothing shows which is newer.** It refuses, prints both and writes nothing.
  ```
  Error: 'innosoft_app' pins cms_spl draft (10.5281/zenodo.21610400), and this workspace holds v3 (10.5281/zenodo.21610307). Nothing shows the workspace model is newer, so nothing was written.
    To pin it anyway, name the DOI: splent spl:pin cms_spl --doi 10.5281/zenodo.21610307
  ```
- **The product declares another SPL.**
  ```
  Error: 'innosoft_app' declares the SPL 'cms_spl', not 'web_spl'. Nothing was written.
    To move the product to 'web_spl', pass --switch: splent spl:pin web_spl --switch --doi <DOI>
  ```
- **Nothing records a DOI yet.** The pin is written with a warning. That is fine while you author the model locally, but a clone of the product cannot resolve it.

## See also

- [`spl:publish`](/cli/spl/publish) mints the DOI.
- [`spl:outdated`](/cli/spl/outdated) shows which products fell behind.
