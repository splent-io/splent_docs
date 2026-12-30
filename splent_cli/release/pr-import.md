---
layout: default
title: pr:import
parent: Release
grand_parent: SPLENT CLI
permalink: /cli/pr/import
nav_order: 4
---

# pr:import
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`pr:import` brings a pull request from a copy of a repository to its origin. Use it when the repository lives on one host and people contribute on another, as SPLENT does with its forge and GitHub.

Run it inside your clone of the repository.

```bash
cd splent_feature_events
splent pr:import https://github.com/splent-io/splent_feature_events/pull/12
```

```
  github.com/splent-io/splent_feature_events #12 to git.splent.io/splent-io/splent_feature_events

    3f2a91c Alice, fix: the dates of an event use the site's language

  2 file(s) changed
  Push it as github.com/pr-12, where the CI runs it? [y/N]: y
  Open at https://git.splent.io/splent-io/splent_feature_events/pulls/8
```

It works between Forgejo, GitHub and GitLab, in any direction. On GitLab the address is the one of a merge request.

---

## Merging it
{: #merging }

Merge it on the origin with a merge commit. The commits are the author's, not new ones, so when the copy gets them its host marks the original pull request as merged.

Squashing and rebasing make new commits. The original would stay open, and you would have to close it by hand.

---

## When the author pushes more commits

Run the same command again. It updates the branch, and the pull request with it.

If the author rewrote the commits, it stops, because the branch may also have commits of yours. `--force` replaces them.

---

## Changes in the CI
{: #ci }

The CI runs the code of the pull request with your runner. Read it before you say yes.

A pull request that changes `.forgejo/`, `.gitea/`, `.github/`, `.gitlab/` or `.gitlab-ci.yml` is refused, because it changes what your runner runs. Read those files, and bring it with `--allow-ci`.

---

## Options

| Option | Description |
|--------|-------------|
| `--allow-ci` | Accepts a pull request that changes the CI files |
| `--force` | Replaces the branch when the author rewrote the commits |
| `-y`, `--yes` | Does not ask before pushing |

---

## Requirements

- Permission to push to the origin.
- A [token](/cli/env/tokens) of the origin's host to open the pull request. Without it the branch is pushed, and the command prints the page where you open it.
- No token of the other host, when that repository is public.
