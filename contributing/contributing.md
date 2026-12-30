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

You contribute from your own GitHub account, or from your organization's. Fork, change, open a pull request. You ask nobody for permission.

---

## Forking on GitHub
{: #forking }

Every public repository of SPLENT is on [github.com/splent-io](https://github.com/splent-io), its features, its product lines and its sites. Fork what you want to change with GitHub's button, or from the CLI, which also clones it into your workspace.

```bash
splent product:fork github.com/splent-io/conference_app
splent feature:fork github.com/splent-io/splent_feature_notes --version v1.2.7
```

For a team, make a GitHub organization and fork into it. Everybody works in the same repository.

```bash
splent product:fork github.com/splent-io/conference_app --org my-team
```

For a product, write the checks of the host of your fork and commit them. Your account then runs them on every push to `main` and every pull request, and says whether they pass.

```bash
splent product:sync-template conference_app --ci
```

In a fork on GitHub, turn them on first in its Actions tab. See [CI on each host](/foundations/continuous-delivery#ci-on-each-host).

The CLI needs your GitHub user and a token in the workspace's `.env`. [Tokens for each host](/foundations/feature-sources#tokens-for-each-host) has the details.

```
GITHUB_USER=alice
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxx
```

{: .note }
> SPLENT is developed on [git.splent.io](https://git.splent.io/splent-io) and GitHub gets every change within minutes. An accepted pull request is [taken there](/cli/pr/import) with your commits as they are, and yours on GitHub is marked as merged. You need no account on git.splent.io.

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
| A git server of your own | [A fork on GitHub](#forking), in your account or your organization |
| CI written by hand | The workflows the product brings, which validate and test every push |
| A script that deploys | [`product:release`](/cli/product/release) and [automatic deployment](/foundations/continuous-delivery#automatic-deployment) |
| Changing files on the server | A release |
| A feature copied into the product to change it | A [refinement](/foundations/extensibility/refinement), or a [fork of the feature](#changing-a-feature) |

If one of them does not do what you need, [say so](#reporting-a-bug). It is a fault of SPLENT, and other teams will have it too.

---

## Opening a pull request
{: #pull-request }

Work on a branch of [your fork](#forking).

```bash
git switch -c fix-event-dates
git commit -am "fix: the dates of an event use the site's language"
git push -u origin fix-event-dates
```

The answer of `git push` has the link that opens the pull request. In it, say what changes, why, and how you tried it.

- One change in each pull request. Three small ones are reviewed sooner than a big one.
- Open it early. Put `WIP:` at the start of the title while you are not done, and ask in it.
- Run `splent product:validate` or `splent feature:test` before you open it, and say so in it.

---

## Changing a feature
{: #changing-a-feature }

1. Fork it. The clone is ready to edit in your workspace.

    ```bash
    splent feature:fork github.com/splent-io/splent_feature_notes --version v1.2.7
    ```

2. Make the change on a branch, with a test.
3. Run its tests.

    ```bash
    splent feature:test splent_feature_notes
    ```

4. Open a pull request to the original.

### Running its tests on your host
{: #feature-ci }

With the feature at the workspace root, write the CI of the host your fork lives on.

```bash
splent feature:sync-template notes --ci
```

Commit the file and every push runs the tests, on GitHub, GitLab or Forgejo. They need no product and no secrets. See [The CI of a feature](/cli/feature/sync-template#ci).

{: .note }
> GitHub starts with the workflows of a fork turned off. Turn them on in its **Actions** tab. Leave the file out of the pull request to the original when that one lives on another host.

### Using your fork while you wait
{: #using-your-fork }

Release it from your organization, and your product declares it like any other feature.

```bash
splent feature:release my-team/splent_feature_notes --bump patch --no-pypi --attach
```

```toml
features = ["github.com/my-team/splent_feature_notes@v1.2.8"]
```

When the original publishes your change, put its reference back.

{: .important }
> Do not rename `src/splent_io/` in your fork. The code keeps the package of the original, so your pull request holds only your change.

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

Open an issue on GitHub, in the repository it belongs to. If you do not know which one, use [splent_cli](https://github.com/splent-io/splent_cli/issues). You can also write to [drorganvidez@us.es](mailto:drorganvidez@us.es).

Say what you did, what you expected and what happened, with the whole error and these versions.

```bash
splent version
```

{: .warning }
> Check that no password, token or personal data is in what you paste. If the bug is a security problem, send it by email and do not open an issue.
