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

`spl:ci` writes the CI that tests a line and publishes its [releases](/foundations/line-releases).

```bash
splent spl:ci my_spl
```

It writes the file of the host where the line's `origin` is, in its working copy. Commit it and push it.

| Host | File |
|------|------|
| Forgejo | `.forgejo/workflows/splent-line.yml` |
| GitHub | `.github/workflows/splent-line.yml` |
| GitLab | `.gitlab/ci/splent.yml`, and a `.gitlab-ci.yml` that includes it when there is none. It needs [two settings](#gitlab) |

---

## What it does
{: #jobs }

| When | What happens |
|------|--------------|
| The model changes, in a push or a pull request | [`spl:test`](/cli/spl/test) tests a sample of the line |
| Every hour. On GitLab, [when you say](#gitlab) | [`spl:release --publish`](/cli/spl/release#publish) looks for newer versions of the features, the framework and the CLI, tests them and publishes the ones that pass |
| You merge the pull request of a release | The release gets its tag |

A version that breaks something stays out and the others go in. An issue in the repository of the line says which one and the tests it breaks, and closes when it passes. A run started by hand tests again what did not pass.

Two kinds of release wait for you in a pull request, assigned to [the owner of the line](/foundations/line-scope#owner).

- A major, because products may need something by hand.
- Any release, when `main` is protected and does not take pushes from the CI. Protect it to review every release.

The workflow of [each product](/cli/product/create#continuous-integration) that follows the line opens a pull request to move to the new release. Publishing the product is up to you.

---

## The runner
{: #runner }

The configurations are put together in containers, so the job needs a runner that gives its jobs Docker. The ones of GitHub and gitlab.com do. On Forgejo, register one with the label `lab`, or name yours.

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

A GitLab runner of yours has to be privileged, so that its jobs can start the `docker:dind` service.

```toml
[runners.docker]
  privileged = true
```

---

## On GitLab
{: #gitlab }

A line on GitLab needs two settings in its project.

| Where | What |
|-------|------|
| **Build, Pipeline schedules** | A schedule on `main`, `37 * * * *` for example. Without it no release is put together |
| **Settings, CI/CD, Variables** | `SPLENT_CI_TOKEN`, a project access token with the scopes `api` and `write_repository`, and a role that can push to `main`. It publishes the release and opens the issue or the merge request |

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `SPL_NAME` | The line |
| `--runner LABEL` | Label of the runner. By default `ubuntu-latest` on GitHub and `lab` on Forgejo. On GitLab it is a tag, and any runner of the project without it |
| `-j`, `--jobs N` | Configurations at a time, 2 by default. Each one takes about 3 GB of memory |
| `--schedule CRON` | When it looks for a new release, in UTC. `37 * * * *` by default, every hour. On GitLab, set it in the project |
| `--force` | Write it over your own changes |

Run it again to update the file. One you have edited is left alone unless you add `--force`.
