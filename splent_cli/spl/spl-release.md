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

## The models of the features
{: #models }

A feature may [publish its own model](/foundations/feature-settings#feature-model). The line keeps a copy of the one of the version it takes, in `models/`, and imports it.

```uvl
imports
    models.media as media
    models.nginx as nginx
features
    my_spl
        optional
            nginx.nginx
            media.media
constraints
    // What the features ask of each other. Written by splent spl:release.
    nginx.nginx & media.media => nginx.nginx_max_body_mb >= media.media_max_upload_mb
    // End of what spl:release writes.
```

You write neither the import nor those rules. They come from what each feature [asks of the server in front](/foundations/feature-settings#server-in-front) and what another gives. Restrict the line with rules of your own, such as `!nginx.nginx_edge`, outside that block.

Every product of the line is checked with its settings before anything is tested. One that would stop being valid stops the release.

```
Error: The model would not allow products of the line.
  my_app: the constraint (nginx & media) => nginx_max_body_mb >= media_max_upload_mb does not hold: nginx, media are selected, nginx_max_body_mb is 50, media_max_upload_mb is 100
```

When the configurations pass, it asks before it [publishes the model](/cli/spl/publish), since the release names it by its DOI. If you say no, the folder of the line stays as it was.

If the line has nodes written by hand below a feature that now publishes its model, take them out first.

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
| An upgrade changes the [model](#models) of its feature | The release goes without it, and the issue asks a person to run `spl:release` |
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
| 1 | Configurations still fail, one could not be tested, or a product would stop being valid. Nothing was written. With `--publish`, a line that fails gives 0 once the issue is open |
