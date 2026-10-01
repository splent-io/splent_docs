---
layout: default
title: SPL
parent: SPLENT CLI
permalink: /cli/spl
has_children: true
nav_order: 13
---

# SPL commands
{: .no_toc }

Commands for creating, querying and maintaining Software Product Line
definitions, and for the UVL variability model each one carries.

| Command | Description |
|---------|-------------|
| [spl:create](/cli/spl/create) | Start a new SPL model at `splent_spl_<name>/` |
| [spl:list](/cli/spl/list) | List the models this workspace knows |
| [spl:info](/cli/spl/info) | Show where one model lives and what points at it |
| [spl:features](/cli/spl/features) | List features in an SPL |
| [spl:add-feature](/cli/spl/add-feature) | Add a feature with auto-detected constraints |
| [spl:remove-feature](/cli/spl/remove-feature) | Remove a feature and the constraints naming it |
| [spl:add-constraints](/cli/spl/add-constraints) | Add missing constraints interactively |
| [spl:deps](/cli/spl/deps) | Show feature dependencies |
| [spl:configurations](/cli/spl/configurations) | Enumerate and count valid configurations |
| [spl:compare](/cli/spl/compare) | Compare two products by feature set |
| [spl:fetch](/cli/spl/fetch) | Download a model from UVLHub by DOI |
| [spl:publish](/cli/spl/publish) | Publish a model through the marketplace |
| [spl:pin](/cli/spl/pin) | Record the model DOI in the active product |
| [spl:outdated](/cli/spl/outdated) | Report products pinned to an older model |
| [spl:migrate-catalog](/cli/spl/migrate-catalog) | One off, adopt a legacy `splent_catalog` |

---

## Where a model lives

There is no catalog repository any more. Three places hold a model, and
they are tried in this order.

1. **The working copy**, `splent_spl_<name>/`. Your own repository, the
   mirror image of `splent_feature_<name>/`. This is where a model is
   edited and where a model that has never been published lives. Nothing
   ever overwrites it.
2. **The cache**, `.splent_cache/spls/<name>@<version or DOI>/`. Derived
   data, mirroring `.splent_cache/features/<org>/<feature>@<version>`.
   Deleting it costs one download and nothing else. The leaf is keyed on
   the version when the pin records one and on the DOI otherwise, never on
   the name alone, so two products pinning two versions never share a
   directory.
3. **UVLHub, by DOI.** Whatever comes down is written into the cache, so
   the next resolution and every one after it works offline.

The name alone cannot be turned into a download, so the product records
the DOI next to it in its own `pyproject.toml` under
`[tool.splent.spl_model]`. See [`spl:pin`](/cli/spl/pin). With that,
deriving a product needs the product's own repository and UVLHub, and
never the marketplace.

A fresh workspace has no product yet, so the CLI ships one pin of its own,
for `sample_splent_spl`, the line every tutorial derives from. That is why
[`spl:list`](/cli/spl/list) shows it as `not fetched` before you have done
anything, and why `splent spl:fetch sample_splent_spl` works right away.
It is the least authoritative source there is: any product, working copy
or cache entry that records something else for that name wins.

A workspace that still holds a legacy `splent_catalog/` keeps working
(the catalog is read as a last resort), but it should be adopted once with
[`spl:migrate-catalog`](/cli/spl/migrate-catalog).

---

## Reading and writing are not symmetric

| Direction | Who it goes through | What you need |
|-----------|---------------------|---------------|
| Reading, [`spl:fetch`](/cli/spl/fetch) | UVLHub directly, by DOI | Nothing. No account |
| Writing, [`spl:publish`](/cli/spl/publish) | The **marketplace**, which holds the only UVLHub key | [`splent login`](/cli/marketplace/login) |

You never generate a UVLHub API key.
