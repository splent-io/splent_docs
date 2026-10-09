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

Record which SPL model the active product derives from, by DOI, in its own
`pyproject.toml`.

---

## Usage

```
splent spl:pin [<spl_name>] [--doi DOI] [--concept-doi DOI] [--version LABEL] [--mirror NAME] [--switch]
```

Requires an **active product**. The block is written into that product.

---

## Options

| Option | Description |
|--------|-------------|
| `--doi` | Version DOI of the model to pin. This is what gets downloaded. |
| `--concept-doi` | DOI of the line, stable across versions. Used to report drift. |
| `--version` | Version label, for humans reading the file. |
| `--mirror` | Defaults to `uvlhub.io`. |
| `--switch` | Move the product to another SPL line, updating `[tool.splent].spl`. |

With no options it adopts the model this workspace holds, which is the
working copy or else the newest cache entry. After
[`spl:publish`](/cli/spl/publish) that is the DOI that was just minted. A
product that pins nothing yet falls back to the pin the CLI ships (for
`sample_splent_spl` in a fresh workspace). Another product's pin is never
adopted, and the pin the CLI ships never replaces a pin the product
already has.

It only moves a product forward. A product that already pins a newer
model keeps it. When the product pins a different DOI and the version
labels cannot say which is newer, the command refuses, prints both and
writes nothing.

With `--doi` it pins exactly what you say, which is what a deployment
reproducing an older build needs. The version and file are kept only from
a source that records that same DOI.

The name is optional when the product already declares one under
`[tool.splent].spl`. When the product declares none, `spl:pin` writes
`spl = "<spl_name>"` in the same edit. When it declares a different SPL,
the command refuses unless you pass `--switch`, which also updates
`[tool.splent].spl`.

---

## Why a product records a DOI

A product declares only the **name** of its SPL, and a name cannot be
turned into a download. Something has to map names to DOIs, and a central
directory would be one more repository every workspace and every
deployment had to reach.

So the product records the DOI itself, next to the name.

```toml
[tool.splent]
spl = "cms_spl"

[tool.splent.spl_model]
mirror = "uvlhub.io"
doi = "10.5281/zenodo.21610307"
concept_doi = "10.5281/zenodo.21610306"
version = "v3"
```

`doi` pins the exact bytes, the way `org/repo@version` pins a feature.
`concept_doi` identifies the line rather than one version of it, which is
what lets [`spl:outdated`](/cli/spl/outdated) say "you pin v2, the line is
on v5" with no directory service in the way.

With that, deriving a product needs the product's own repository and
UVLHub. It never needs the marketplace and never needs the workspace to
hold any particular other repository.

---

## How it writes

The block is machine managed. It is replaced wholesale when it is already
there, appended at the end of the file when it is not, and never inserted
into the middle of `[tool.splent]`, because opening a sub-table there
would silently reparent every key that follows it. Every value is
escaped. The new text is parsed and checked (SPL name and DOI) before it
is written, and is then written atomically, so a failure leaves the file
exactly as it was. A header followed by a comment, such as
`[tool.splent.spl_model]  # managed`, is recognised and replaced. A `file` key is
written whenever the pin being recorded carries one, the model's file name
on UVLHub, which is not always `<name>.uvl` (v3 of the sample line
published `sample_splent_app.uvl`).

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

The `was` line appears only when the DOI changes.

When the product already pins a newer model than the one this workspace
holds, the pin stays as it is and the command says so (exit code 0). The
usual `now pins` summary still follows, showing the kept pin.

```
  'innosoft_app' already pins cms_spl v4 (10.5281/zenodo.21610400), newer than the v3 (10.5281/zenodo.21610307) this workspace holds. Keeping it.

  innosoft_app now pins cms_spl
    doi          10.5281/zenodo.21610400
    concept doi  10.5281/zenodo.21610306
    version      v4
    recorded in  /workspace/innosoft_app/pyproject.toml
```

When the two differ and nothing shows which is newer, it refuses and
writes nothing.

```
Error: 'innosoft_app' pins cms_spl draft (10.5281/zenodo.21610400), and this workspace holds v3 (10.5281/zenodo.21610307). Nothing shows the workspace model is newer, so nothing was written.
  To pin it anyway, name the DOI: splent spl:pin cms_spl --doi 10.5281/zenodo.21610307
```

When the product declares another SPL, it refuses as well.

```
Error: 'innosoft_app' declares the SPL 'cms_spl', not 'web_spl'. Nothing was written.
  To move the product to 'web_spl', pass --switch: splent spl:pin web_spl --switch --doi <DOI>
```

When nothing records a DOI yet, the pin is still written and the command
warns. That is fine while you are authoring the model locally, but a clone
of the product will not be able to resolve it.

---

## See also

- [`spl:publish`](/cli/spl/publish). Mint the DOI in the first place
- [`spl:outdated`](/cli/spl/outdated). Which products fell behind
