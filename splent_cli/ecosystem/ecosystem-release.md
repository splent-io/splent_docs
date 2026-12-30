---
layout: default
title: ecosystem:release
parent: Ecosystem
grand_parent: SPLENT CLI
permalink: /cli/ecosystem/release
nav_order: 2
---

# ecosystem:release
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`ecosystem:release` brings the features at the workspace root to the newest framework and releases the ones that pass their tests.

```bash
splent ecosystem:release
```

```
  ecosystem:release
  The newest framework is 1.47.0

  To release
    mail   patch  framework 1.44.0 -> 1.47.0
    notes  minor  framework 1.45.0 -> 1.47.0; 2 unreleased commit(s)

  Left alone
    tools  it has changes without a commit

  1 of 4 are up to date

  Nothing was changed. --yes releases them.
```

That is only the plan. `--yes` carries it out, one feature after another.

---

## What each feature gets

1. The newest framework, as the lowest version its `pyproject.toml` accepts.
2. The current CI file, unless you edited it.
3. Its tests, in a [neutral app](/cli/feature/test#the-neutral-app).
4. A [release](/cli/feature/release), if they pass. It is a minor when a commit since the last one starts with `feat`, and a patch otherwise.

The other files of the template are left to [`feature:sync-template`](/cli/feature/sync-template). A feature that does not pass is left as it was, and the next one goes on. The products get the new releases through [their line](/cli/spl/ci), or with [`ecosystem:upgrade`](/cli/ecosystem/upgrade).

---

## Which features need a release
{: #needed }

One whose `pyproject.toml` accepts an older framework, or with commits since its last tag that change what it ships. The CI, `.gitignore` and `README.md` do not count.

---

## Which features are left alone
{: #left-alone }

One with changes without a commit, on another branch, with commits that its `origin` does not have while `origin` has others, or whose `origin` does not answer. A clean copy that is only behind is brought up to date first.

---

## Before you start
{: #before }

You need the [tokens](/cli/env/tokens) of a release and a [product selected](/cli/product/select), as for `feature:release`.

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `FEATURE` | Only these features. Without any, every one at the workspace root |
| `--yes` | Do it |

---

## Exit codes

| Code | When |
|------|------|
| 0 | The plan was shown, or everything was released |
| 1 | One was not released, or a `FEATURE` is not at the workspace root |
