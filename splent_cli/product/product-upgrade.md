---
layout: default
title: product:upgrade
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/upgrade
nav_order: 8
---

# product:upgrade
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:upgrade` moves the product's features to their newest versions and keeps only the upgrades the running product passes with. It installs them in the product's container, migrates the database, validates the product and runs its tests.

```bash
splent product:upgrade
```

```
  product:upgrade  hub

    Feature   Pinned   Planned
    admin     v1.10.2  v1.10.3  upgrade
    reports   v0.5.0   v0.6.1   upgrade
    accounts  v1.28.0  v1.28.1  upgrade

  Upgrade 3 features, proving each on the running product? [y/N]: y

  Proving on the running product
    ...
    trying admin v1.10.3, reports v0.6.1, accounts v1.28.1
      ...
      tests                 failed, comparing with the product as it was
      ...
      new since the product as it was:
        test splent_io/splent_feature_reports/tests/unit/test_menu_entries.py::test_label
    in halves, each after the features it requires; suspects last: reports
    trying accounts v1.28.1, admin v1.10.3
      ...
      tests                 ok

  Result
    admin     v1.10.2   v1.10.3   upgraded
    reports   v0.5.0    v0.5.0    kept: tests failed with v0.6.1
    accounts  v1.28.0   v1.28.1   upgraded
```

It works on the active product, which must be running, as [`product:derive --dev`](/cli/product/derive) leaves it. The product ends running the upgrades that passed, or as it was when none did.

To plan and pin without running the product, use [`feature:upgrade`](/cli/feature/upgrade).

---

## A product that follows its line
{: #line }

A product can follow the [releases of its line](/foundations/line-releases) instead of choosing the version of each feature. Name the line the first time.

```bash
splent product:upgrade my_spl
```

`pyproject.toml` ends with the release and the features the product has, and `splent.line.toml` appears next to it. Commit both.

```toml
[tool.splent]
line = "my_spl@1.2.0"
select = ["reports", "search"]
```

| To go to | Run |
|----------|-----|
| The newest release | `splent product:upgrade` |
| One release | `splent product:upgrade my_spl@1.1.0` |

The release was tested as a set, so it is one upgrade. It is proven on the running product as below, and kept whole or not at all.

---

## How it proves an upgrade
{: #how }

1. **The plan** is the one [`feature:upgrade`](/cli/feature/upgrade) makes. An upgrade that does not pass [`product:validate`](/cli/product/validate) is left out before anything runs.
2. **The product as it is** must pass `product:validate` and [`db:status --check`](/cli/database/status).
3. **The whole plan** is installed with [`product:restart --full`](/cli/product/restart), after the database is brought back to the copy taken at the start. Then `product:validate`, `db:status --check` and `product:test --no-ui-audit` run. When they pass, all the upgrades are kept.
4. **In halves** otherwise, until each upgrade that fails is alone. A feature is tried after the features it requires. One bad upgrade among twenty costs about ten tries.
5. **The look of the pages** is checked once, on the upgrades that passed, when the product declares `[tool.splent.ui_audit]`. If [`product:ui-audit`](/cli/product/ui-audit) finds something the product did not have before, the upgrades are split in halves again to find which one adds it.

### Judged against the product as it was
{: #baseline }

A failure your product already had does not hold back an upgrade. The first time an upgrade fails some test, the product as it was is installed again and its [`product:test`](/cli/product/test) runs, to compare.

```
      tests                 failed, comparing with the product as it was
      the product as it was, to compare with
        database restored     ok
        links                 ok
        install and migrate   ok
        tests                 fails on 1 test(s) and 5 audit finding(s)
        test splent_io/splent_feature_reports/tests/unit/test_menu_entries.py::test_the_label_names_the_month_of_the_report
        audit /cite-us: contrast button.btn.btn-outline-primary.active #ffffff on #107eff 3.85:1
        ...
        An upgrade passes when it adds nothing to these.
```

An upgrade passes when it fails on nothing new, and the line says `tests fail on nothing new`.

| Failure | Compared by |
|---------|-------------|
| A test | Its pytest node id |
| A UI audit finding | Its page, its kind and its element. The theme and the width do not count |
| Anything else, such as a run that could not start | It cannot be compared. On the product as it was it stops the command and changes nothing. With an upgrade, the upgrade is left out |

Pages the UI audit could not measure are audited once more. If one still cannot be measured and the product as it was had measured it, the upgrades are left out, as `could not be measured`.

### What is brought back
{: #rollback }

Before the first change it copies the database with [`db:dump`](/cli/database/dump) and keeps the product's `pyproject.toml` and `splent.manifest.json`. Every attempt starts from them.

If you interrupt it with Ctrl-C or `SIGTERM`, or a step fails in a way it cannot recover from, it brings the product back to how it was. If that fails too, it says where the database copy is and how to restore it.

### What an earlier run found
{: #memory }

A later run on the same product does not repeat an upgrade that failed, nor the UI audit of the product as it was. It lists the upgrade as kept, with when it failed and the log.

This holds until something changes in the product's `pyproject.toml`, `src/`, `tests/` or `docker/`, in the working copy of an editable feature, or in the framework or the CLI. A newer release of a feature that failed is tried as usual. `--fresh` forgets it all. It is kept in `.splent_cache/upgrade/<product>/memory.json`.

### Where the output goes
{: #logs }

Each step has its own log under `.splent_cache/upgrade/<product>/<time>/`, with the command on its first line. A failed step prints its last lines and the path of its log.

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `FEATURE` | Optional, one or more. Upgrade only these, as in `splent product:upgrade admin reports`. Or [a line](#line), as in `my_spl` or `my_spl@1.2.0` |
| `--dry-run` | Print the plan and change nothing |
| `--yes` | Skip the confirmation prompt |
| `--pypi-only` | Take only versions PyPI serves |
| `--no-tests` | Prove with validation and migrations only, without `product:test` or the UI audit |
| `--no-baseline` | Do not check the product as it is first, so every failure counts against the upgrades |
| `--strict` | Ask for a product whose tests pass before any upgrade, instead of judging the upgrades on what they add |
| `--fresh` | Forget what [earlier runs found](#memory) and try everything again |

---

## Exit codes

| Code | When |
|------|------|
| 0 | Every upgrade was kept, or there was nothing to upgrade |
| 1 | An upgrade was left out, not tried because it failed before, or refused by the plan. Also when the product as it is could not be proven |
| 130 | Interrupted, after bringing the product back |

---

## See also

- [`workspace:status`](/cli/workspace/status) shows which version of each feature every product pins.
