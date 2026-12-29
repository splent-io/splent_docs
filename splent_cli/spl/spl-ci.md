---
layout: default
title: "spl:ci"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/ci
nav_order: 19
---

# spl:ci
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:ci` writes the forge workflow that tests a line and prepares its [releases](/foundations/line-releases).

```bash
splent spl:ci my_spl
```

It writes `splent-line.yml` in the working copy of the line, in `.github/workflows/` when its `origin` is on GitHub and in `.forgejo/workflows/` otherwise. Commit it and push it.

It does not write the CI of a line on GitLab yet.

---

## What it does
{: #jobs }

| When | What happens |
|------|--------------|
| The model changes, in a push or a pull request | [`spl:test`](/cli/spl/test) tests a sample of the line |
| Every week, Mondays at 02:00 UTC | [`spl:release`](/cli/spl/release) puts the next release together and opens a pull request with it |
| `splent.line.toml` reaches `main` | The release gets its tag |

Your part is to review the pull request and merge it. It is assigned to [the owner of the line](/foundations/line-scope#owner). At 06:00 the workflow of [each product](/cli/product/create#continuous-integration) that follows the line opens a pull request to move to the new release.

When nothing is new, no pull request is opened. A failure opens an issue on the repository of the line.

---

## The runner
{: #runner }

The configurations are put together in containers, so the job needs a runner that gives its jobs Docker. The ones of GitHub do. On Forgejo, register one with the label `lab`, or name yours.

```bash
splent spl:ci my_spl --runner docker-jobs
```

A job with Docker can do on that machine whatever its Docker can. Use a machine for this alone, or a rootless Docker of its own. In the configuration of the runner:

```yaml
runner:
  capacity: 1
  labels: ["lab:docker://catthehacker/ubuntu:act-22.04"]
container:
  docker_host: automount
```

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `SPL_NAME` | The line |
| `--runner LABEL` | Label of the runner. By default `ubuntu-latest` on GitHub and `lab` elsewhere |
| `-j`, `--jobs N` | Configurations at a time, 2 by default. Each one takes about 3 GB of memory |
| `--schedule CRON` | When it looks for a new release, in UTC. `0 2 * * 1` by default |
| `--force` | Write it over your own changes |

Run it again to update the file. One you have edited is left alone unless you add `--force`.
