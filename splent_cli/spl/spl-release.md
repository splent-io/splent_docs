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

It needs the working copy of the line in the workspace, and Docker running. It writes `splent.line.toml` there and publishes nothing, unless you add [`--publish`](#publish).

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

What fails is tested again first. A test that passes the second time keeps nothing out, and is listed under `Passed the second time`.

When it fails twice, it bisects the upgrades, as `git bisect` does with commits. The feature that breaks it is tested once more on top of the others. If it fails again, it stays at the version it had, and the others go in.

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

## Publishing it
{: #publish }

```bash
splent spl:release my_spl --publish
```

It commits the release that passes, tags it and pushes both. [`spl:ci`](/cli/spl/ci) runs it every hour.

| When | What happens |
|------|--------------|
| Everything passes | The release is published |
| Some upgrades break something | The release is published without them. An issue in the repository of the line has the tests each one breaks |
| Nothing passes, whatever stays out | There is no release, and the issue says so |
| The branch changes during the tests | Nothing is published. The next run starts from what the branch has |
| It is a major, or the branch does not take the push | The release is written and not committed, for a person to review |

The issue closes when everything passes. [`ecosystem:status`](/cli/ecosystem/status) shows the reason too.

What was tested is kept in the branch `splent/tried`, so the same versions are not tested twice. They are tested again after seven days, or with `--retry`.

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `SPL_NAME` | The line |
| `--from PRODUCT` | Start the line at the versions PRODUCT has. Repeatable, and only for the first release |
| `--list` | Show what would go in and test nothing |
| `-j`, `--jobs N` | Configurations at a time, as in [`spl:test`](/cli/spl/test) |
| `--publish` | [Publish it](#publish) when it passes |
| `--retry` | With `--publish`, test again what was tested already |

---

## Exit codes

| Code | When |
|------|------|
| 0 | The release was written, or there is nothing new to release |
| 1 | Configurations still fail, or one could not be tested. Nothing was written. With `--publish`, a line that fails gives 0 once the issue is open |
