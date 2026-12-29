---
layout: default
title: Working on an existing product
parent: Contributing
permalink: /foundations/existing-product
nav_order: 1
---

# Working on an existing product
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Your team takes over a site that other people built and that is already running. This page covers where your work goes, how to try it and how to publish it.

[Tutorial 9](/tutorials/existing-site) does it step by step.

---

## Choosing where to work
{: #where-to-work }

| You | Work in |
|-----|---------|
| Look after the site from now on | The product's own repository. Ask its owner for write access, then use branches and pull requests |
| Change it for a while, or have no access | [A fork](/contributing#forking) in your GitHub account or your organization, with [`product:fork`](/cli/product/fork) |
| Start a different site from the same line | A new product, with [`product:create`](/cli/product/create) |

Agree on one repository before anybody writes code, and check that the server follows that one. Two teams releasing from two repositories to the same server replace each other's work.

---

## Choosing where a change goes
{: #where-a-change-goes }

Take the first row that fits.

| You want to change | Do it in |
|--------------------|----------|
| Texts, images, menus, colours | The site's admin panel |
| How a feature behaves | Its parameters, `[tool.splent.config]` in the product. [`product:params`](/cli/product/params) lists them |
| Something in a page, next to what is there | A [slot](/foundations/extensibility/template-hooks), from the product's `hooks.py` |
| The markup of one page, only here | A copy of its template, with [`product:override`](/cli/product/override) |
| Data or behaviour of a feature, only here | A [refinement](/foundations/extensibility/refinement) |
| A bug, or something every site would want | The feature itself |

You can change a feature. It is a repository like the product.

```bash
splent feature:fork splent_feature_media --version v0.17.0
```

If your fix is good for everybody, open a pull request to the original. A product [cannot declare your fork yet](/contributing#changing-a-feature), so until it is released make the change in the product.

{: .note }
> Code in the product serves one site. When a second one wants it, [`feature:extract`](/cli/feature/extract) moves it into a feature.

---

## Keeping development and production on the same versions
{: #same-versions }

Development may run a newer framework than the one the site's image installs, which `[tool.splent.runtime]` pins. A template that uses something new then works on your machine and fails on the server with an error 500.

```bash
splent product:validate --strict
```

The [templates phase](/cli/product/validate#phase-9-templates) names each call the pinned framework does not have. Bring the pins up to date before you build on top of them.

```bash
splent product:upgrade
```

---

## Trying a change before production
{: #staging }

Rehearse the image on your machine.

```bash
splent product:derive --prod
```

For anything that changes data, or that others have to see first, keep a second copy of the site, a staging site, on a server.

1. Deploy the product in another folder, with its own `deploy/.env`, ports, passwords and database.
2. Fix its version with `SPLENT_IMAGE=<image>:<version>`, so it does not move with `stable`.
3. Load a copy of the real data with [`db:dump`](/cli/database/dump) and [`db:restore`](/cli/database/restore), and copy the uploaded files.
4. Set its mail to a test server, so it writes to nobody.
5. Go through the pages you changed, and through the admin panel.

Production takes that version once you have seen it work.

{: .warning }
> A copy of the real data has people's names and emails. Protect the staging site with a password and delete the copy when you finish.

---

## Publishing
{: #publishing }

```bash
splent product:release my_product
```

A release publishes the image and moves `stable`. A server that follows `stable` with [automatic deployment](/foundations/continuous-delivery#automatic-deployment) takes it within minutes, and goes back by itself if the new version does not start.

Do not build on the server or edit files in its containers. The next release removes those changes.

### Moving a server to your fork
{: #move-a-server }

1. Make a release of your fork, so its image exists.
2. Back up the database and the uploaded files.
3. On the server, set `SPLENT_IMAGE` in `deploy/.env` to your fork's image, such as `ghcr.io/alice/innosoft_app:stable`.
4. Run `docker compose up -d` in `deploy/`.

To go back, restore the line and run it again.

---

## Handing it over
{: #handing-over }

Leave the next team these five things, in the product's `README.md`.

| What | Example |
|------|---------|
| The repository that counts | `git.splent.io/splent-io/innosoft_app`, branch `main` |
| Where the site runs, and who can open the server | A name, not a password |
| Which image it follows | The value of `SPLENT_IMAGE` |
| What was changed on top of the features, and why | The templates copied, the refinements |
| What was left to do | A link to the open issues |

Merge or close the open branches, and push everything. Work that is only on one laptop, or only on the server, is lost.

{: .important }
> Passwords, tokens and copies of the database never go in the repository, not even for one commit. They stay in its history.
