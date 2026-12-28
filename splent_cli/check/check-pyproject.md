---
layout: default
title: check:pyproject
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/pyproject
nav_order: 5
---

# check:pyproject
{: .no_toc }

`check:pyproject` checks the `pyproject.toml` of your selected product: syntax, dependencies, feature lists, namespaces and SPL.

```bash
splent check:pyproject
```

```
  [✔] pyproject.toml parsed successfully
  [✔] Project name: my_first_app
  [✔] Project version: 0.0.1
  [✔] All 0 dependencies satisfied
  [✔] 4 features in [tool.splent].features
  [✔] SPL model sample_splent_spl (UVL found at /workspace/.splent_cache/spls/sample_splent_spl@10.5281_zenodo.20837624/sample_splent_spl.uvl)
```

A failure exits 1. Warnings do not. [`splent doctor`](/cli/doctor) runs it too.

---

## Reference

| Check | Passes when | Otherwise |
|-------|-------------|-----------|
| TOML | It parses | Failure |
| Project name and version | Present | Warning |
| Dependencies | All installed in the Python the CLI runs. One whose marker excludes this platform or Python is skipped | Failure, `Missing dependencies: <names>` or `Invalid dependency '<dep>' (not a PEP 508 requirement)` |
| Duplicates | No feature twice across `features`, `features_dev` and `features_prod` | Failure, `Duplicate feature '<name>'`. Keep one entry |
| Namespaces | Each org spelled one way. Features of different orgs are fine | Warning, such as `Inconsistent namespaces: splent-io, splent_io` |
| SPL | `[tool.splent].spl` names a model whose UVL is on disk, in its working copy or in `.splent_cache/spls/` | Warning, `SPL model <name> not downloaded yet`, when it is pinned. Run the `splent spl:fetch` command it prints. Failure with no UVL and no DOI |

A product with no `spl` may name a file under its `uvl/` folder in `[tool.splent.uvl].file`, which must exist. With neither key it warns `No SPL configured`.
