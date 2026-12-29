---
layout: default
title: product:fork
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/fork
nav_order: 10
---

# product:fork
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:fork` forks a product into your account or your organization, and clones the fork into the workspace, with images of its own.

```bash
splent product:fork github.com/splent-io/innosoft_app
```

```
🔁 Forking splent-io/innosoft_app into alice on GitHub...
🌐 Fork created: https://github.com/alice/innosoft_app
✅ Fork is ready.

✅ innosoft_app is your fork of splent-io/innosoft_app.
   deploy/docker-compose.yml uses ghcr.io/alice/innosoft_app
   deploy/.env.example uses ghcr.io/alice/innosoft_app

Next steps
   splent product:select innosoft_app
   splent product:resolve
   splent product:derive --dev
   splent product:sync-template innosoft_app --ci

To bring in what changes in the original
   git fetch upstream && git merge upstream/master
```

---

## What the fork changes

| In the clone | Value |
|--------------|-------|
| Remote `origin` | Your fork, where you push and release |
| Remote `upstream` | The original, to bring its changes in |
| History | Complete, so the original can be merged |
| `deploy/` | Runs the image your releases publish, not the original's |
| `[tool.splent.release.source_mirror]` | Removed. Your releases would publish to the original's other repository |

The last step appears when the original has no CI for the host of your fork. It writes [the files that host reads](/foundations/continuous-delivery#ci-on-each-host).

The changes to files are not committed. Review them with `git diff`, then commit them.

{: .warning }
> A server that already runs the original follows the original's image. To move it to your fork, change `SPLENT_IMAGE` in its `deploy/.env` as well. See [Moving a server to your fork](/foundations/existing-product#move-a-server).

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `PRODUCT` | The repository to fork, `<product>`, `<namespace>/<product>` or `<host>/<namespace>/<product>`. Without a namespace it comes from `SPLENT_DEFAULT_ORG` (`splent-io`) |
| `--as FOLDER` | The workspace folder to clone into. Defaults to the product's name |
| `--org ORGANIZATION` | An organization of yours that receives the fork. Defaults to your account |

It needs your user and a token of the host, as [`feature:fork`](/cli/feature/fork#requirements) does.

| Exit code | When |
|-----------|------|
| 1 | The credentials are not set, the folder is already in the workspace, or the clone fails |
| 2 | The forge cannot be reached or refuses the fork |

---

## See also

- [Working on an existing product](/foundations/existing-product) says when to fork and when to ask for write access.
