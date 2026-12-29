---
layout: default
title: "spl:release"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/release
nav_order: 15
---

# spl:release
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:release` puts together the next [release of a line](/foundations/line-releases), with the newest version of every feature that passes the tests.

```bash
splent spl:release my_spl
```

```
  spl:release  my_spl

  Upgrades
    notes v1.5.7 -> v1.5.8
    reports v0.5.0 -> v0.6.1

  9 configurations to test, first_app, second_app among them
  1/9  pass
  ...
  9/9  pass

  my_spl 1.2.0 is ready in /workspace/splent_spl_my/splent.line.toml
  Every configuration passes. Review it, commit it and tag it:
    cd /workspace/splent_spl_my
    git add splent.line.toml
    git commit -m 'Release 1.2.0'
    git tag v1.2.0
```

It needs the working copy of the line in the workspace, and Docker running. It writes `splent.line.toml` there and publishes nothing.

---

## The first release
{: #first }

Start from the versions your products already run.

```bash
splent spl:release my_spl --from first_app --from second_app
```

The products have to pin the same version of the features they share. Without `--from`, the line starts at the newest version of everything.

---

## What it tests
{: #tests }

The sample of [`spl:test`](/cli/spl/test), where every pair of choices appears at least once, plus the products of the line, the published ones that follow its releases and the ones in the workspace.

When something breaks, it bisects the upgrades, as `git bisect` does with commits. The feature that breaks it stays at the version it had, and the others go in.

```
  Something breaks. Bisecting 2 upgrades
  ...
  good  notes v1.5.8
  ...
  bad   reports v0.6.1
  ...
  Left out
    reports v0.6.1, stays at v0.5.0
```

A test that already failed with the previous release does not hold an upgrade back while it looks. The release is written only when every configuration passes.

It also lists the features no product has and the products that are not at the release of the line. [What belongs in a line](/foundations/line-scope#look) says what to do with each one.

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `SPL_NAME` | The line |
| `--from PRODUCT` | Start the line at the versions PRODUCT has. Repeatable, and only for the first release |
| `--list` | Show what would go in and test nothing |
| `-j`, `--jobs N` | Configurations at a time, as in [`spl:test`](/cli/spl/test) |

---

## Exit codes

| Code | When |
|------|------|
| 0 | The release was written, or there is nothing new to release |
| 1 | Configurations still fail, or one could not be tested. Nothing was written |
