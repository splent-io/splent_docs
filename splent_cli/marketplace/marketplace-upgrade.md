---
layout: default
title: marketplace:upgrade
parent: Marketplace
grand_parent: SPLENT CLI
permalink: /cli/marketplace/upgrade
nav_order: 1.8
---

# marketplace:upgrade
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`marketplace:upgrade` has every line and product that is behind catch up now, without waiting for their schedules.

```bash
splent marketplace:upgrade
```

```
  marketplace:upgrade

  Lines to test and publish
    wiki_spl  framework 1.46.0 -> 1.47.0, theme v0.19.0 -> v0.20.0

  Tested already and left out
    shop_spl  mail v1.10.0, does not pass mail unit test_mail.py::test_send

  Products to get a pull request
    first_wiki  wiki_spl 1.1.0 -> 1.1.1

  Nothing was started. --yes starts them.
```

That is only the plan. With `--yes` it starts the CI of each one.

| What | What its CI does |
|------|------------------|
| A line | [Tests what is new and publishes the versions that pass](/cli/spl/ci#jobs) |
| A product | Opens a pull request with the newest release of its line. [Publishing it](/cli/product/release) is up to you |

The products of a line that is being tested follow once its release is out. Their CI looks for it every day, or you run the command again.

---

## Before you start
{: #before }

It needs the [token of each host](/cli/env/tokens), with permission to run workflows. Forgejo and GitHub take the request. On GitLab, run the schedule by hand in **Build, Pipeline schedules**.

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `NAME` | Only this line or product. With a feature, the lines that have it and their products |
| `--yes` | Start them |

---

## Exit codes

| Code | When |
|------|------|
| 0 | The plan was shown, or everything was started |
| 1 | One could not be started, or nothing is called `NAME` |
