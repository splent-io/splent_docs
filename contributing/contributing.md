---
layout: default
title: Contributing
has_children: true
permalink: /contributing
nav_order: 10
---

# Contributing
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Everything SPLENT is made of lives on [git.splent.io](https://git.splent.io/splent-io), and so does your contribution, whether it is one line in a page or a whole site.

---

## Getting access
{: #getting-access }

You can read and clone every public repository without an account. To push, open a pull request or report a bug you need one.

Registration is closed, so ask for it at [drorganvidez@us.es](mailto:drorganvidez@us.es). Send these three things.

| What | Example |
|------|---------|
| The username and email of each person | `alice`, `alice@example.org` |
| What you are going to work on | The site of a conference, `conference_app` |
| Until when, if it has an end | The conference, in November |

Ask for the whole team at once, before you write code. With the account, [create your token](/cli/env/tokens#the-forge-token) and check it.

```bash
splent check:forge
```

{: .important }
> No answer, or in a hurry? Work on a local branch and write again. Do not move the project to another server. Your commits go to the forge as they are the day you get access.

---

## Choosing where to start
{: #where-to-start }

| You want to | Go to |
|-------------|-------|
| Change a site that already exists | [Working on an existing product](/foundations/existing-product), or [Tutorial 9](/tutorials/existing-site) step by step |
| Make a new site | [Getting started](/getting-started) |
| Fix or improve a feature | [Changing a feature](#changing-a-feature) |
| Write a feature that does not exist | [Tutorial 1](/tutorials/create-feature) |
| Change the CLI, the framework or these docs | [Changing SPLENT itself](#changing-splent) |
| Report something that does not work | [Reporting a bug](#reporting-a-bug) |

---

## What you do not need to set up
{: #what-you-do-not-need }

SPLENT already has these. A copy of your own leaves your work where nobody else can use it.

| Instead of | Use |
|------------|-----|
| A git server of your own, or a repository on GitHub | A branch, or a fork with [`product:fork`](/cli/product/fork), on git.splent.io |
| CI written by hand | The workflows the product brings, which validate and test every push |
| A script that deploys | [`product:release`](/cli/product/release) and [automatic deployment](/foundations/continuous-delivery#automatic-deployment) |
| Changing files on the server | A release |
| A feature copied into the product to change it | A [refinement](/foundations/extensibility/refinement), or a [fork of the feature](#changing-a-feature) |

If one of them does not do what you need, [say so](#reporting-a-bug). It is a fault of SPLENT, and other teams will have it too.

---

## Opening a pull request
{: #pull-request }

Without write access to the repository, fork it first, with the button on the forge, [`product:fork`](/cli/product/fork) or [`feature:fork`](/cli/feature/fork).

```bash
git switch -c fix-event-dates
git commit -am "fix: the dates of an event use the site's language"
git push -u origin fix-event-dates
```

The answer of `git push` has the link that opens the pull request. In it, say what changes, why, and how you tried it.

- One change in each pull request. Three small ones are reviewed sooner than a big one.
- Open it early. Put `WIP:` at the start of the title while you are not done, and ask in it.
- The CI has to pass. Its log says what failed.

[github.com/splent-io](https://github.com/splent-io) holds read-only copies. A change made there is overwritten.

---

## Changing a feature
{: #changing-a-feature }

1. Fork it. The clone is ready to edit in your workspace.

    ```bash
    splent feature:fork splent_feature_notes --version v1.2.7
    ```

2. Make the change on a branch, with a test.
3. Run its tests.

    ```bash
    splent feature:test splent_feature_notes
    ```

4. Open a pull request to the original.

Until it is released, your product can [use your fork](/foundations/feature-sources). When it is, go back to the original.

---

## Changing SPLENT itself
{: #changing-splent }

The CLI is `splent_cli`, the framework `splent_framework` and this site `splent_docs`. Before you open the pull request, run the repository's tests and Ruff.

```bash
ruff check
ruff format --check
```

Use `ruff==0.11.8`, the version the CLI pins in its `dev` extra. The format changes between versions, and a release stops when either check fails.

[Testing the CLI](/contributing/testing-the-cli) and [Testing the framework](/contributing/testing-the-framework) say how to run the tests.

---

## Reporting a bug
{: #reporting-a-bug }

Open an issue in the repository it belongs to. If you do not know which one, use [splent_cli](https://git.splent.io/splent-io/splent_cli/issues). Without an account, send it to [drorganvidez@us.es](mailto:drorganvidez@us.es).

Say what you did, what you expected and what happened, with the whole error and these versions.

```bash
splent version
```

{: .warning }
> Check that no password, token or personal data is in what you paste. If the bug is a security problem, send it by email and do not open an issue.
