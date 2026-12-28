---
layout: default
title: The configurator
parent: SPLENT Marketplace
permalink: /marketplace/configurator
nav_order: 2
---

# The configurator
{: .no_toc }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

The configurator lets you pick a product line, select features with live validation against its model, and take the product away, as a zip that starts with Docker alone or as the `splent` commands that build it. Nothing runs on our servers and no account is involved.

1. Choose a product line. A line whose model is not in the index shows **Model not published** instead of a Configure button.
2. Select features from the mandatory, optional and alternative groups.
3. Read the verdict, which updates on every change.
4. Press **Download product**, or copy the commands.

| You are | Take |
|---------|------|
| Somebody who wants to use the product | [The download](#download). You do not need SPLENT or a terminal |
| A developer who will work on it | [The commands](#the-command-block), in your SPLENT workspace |

---

## What the page enforces
{: #what-the-page-enforces }

| Rule | Behaviour |
|------|-----------|
| Mandatory features | Selected and locked |
| Requires constraints (`a => b`) | Applied transitively. What the model adds carries an amber badge, so you see why |
| Alternative groups | At most one member. A group of mandatory members needs exactly one |

Violations are explained in plain language next to the selection, so you never read UVL to fix one. Validation changes nothing on the server.

---

## The product you download
{: #download }

The button appears when your selection is a complete product. It gives you a zip with everything to start it on your own computer.

**Step 1. Install Docker Desktop**, from [docs.docker.com/get-docker](https://docs.docker.com/get-docker/), if you do not have it. Open it and wait until it says it is running.

**Step 2. Unzip the whole folder.** Take it out of the zip before you open anything in it.

**Step 3. Start it.**

| On | Do this |
|----|---------|
| Windows | Double click `start.cmd`. If a blue warning appears, click **More info** and then **Run anyway**. It appears for any script you download |
| Mac | Open the Terminal app, type `sh` and a space, drag `start.command` onto the window and press Enter |
| Linux | Run `./start.sh` in a terminal |

The first time it builds the product, which takes several minutes and needs internet. Then your browser opens it. After that it starts in seconds.

**Step 4. Create your account.** A new product has none. Open `create-account` the same way. It asks for your email and for a password, twice, and nothing shows while you type the password.

**Step 5. Stop it** with `stop`. Your data is kept for the next time.

### What is in the folder
{: #download-contents }

| File | What it is |
|------|------------|
| `README.txt` | These steps, and what to do when something fails |
| `start`, `stop`, `create-account` | One for each system. `.cmd` is for Windows, `.command` for Mac, `.sh` for Linux |
| `setup/` | What builds the product, with the same commands the page shows |
| `product/` | The product. It appears the first time you start it, and it is a normal SPLENT product |

> The passwords of the product are made up on your computer and kept in `product/deploy/.env`. We never see them. Do not share that file.

### If something goes wrong
{: #download-troubleshooting }

| It says | What to do |
|---------|------------|
| `Docker is not running` | Open Docker Desktop, wait until it is running, and start again |
| `port is already allocated` or `address already in use` | Another program uses that port. Open `product/deploy/.env` with a text editor, add the line `SPLENT_WEB_PORT=8080` at the end and start again |
| `needs something only you can give it` | A feature uses a service of another company and needs its key. Write it in `product/deploy/.env`, where the message says, and start again |

It is made to use the product on your own computer. To put it on the internet, see [Build, deploy and release](/foundations/build-deploy-release).

---

## The commands you copy
{: #the-command-block }

```
splent product:deselect
splent product:create my_app --spl my_spl --spl-doi <the line's DOI>
splent product:select my_app
splent feature:install splent-io/splent_feature_cache --pinned --version <latest tag>
splent feature:install splent-io/splent_feature_notes --pinned --version <latest tag>
...
splent product:resolve
splent product:derive --dev
```

The block runs whole from an empty workspace, with no prompts.

| Part | Why |
|------|-----|
| `product:deselect` | [`product:create`](/cli/product/create) refuses while a product is selected. If you exported `SPLENT_APP`, run `unset SPLENT_APP` too |
| `--spl-doi` | Lets an empty workspace find the model |
| The install order | Each feature comes after the ones it requires, so [`feature:install`](/cli/feature/install) never stops for a dependency |
| `--pinned --version` | The latest release. A feature with no known version, as in a `--local` index, gets `--editable` |

The product name is the one you type, turned into the nearest name `product:create` accepts. Letters go lowercase and anything else becomes `_`, a leading digit gets an `app_` prefix, a Python keyword an `_app` suffix, and a SPLENT repository name a `my_` prefix. A notice says when the name changed.

---

## What the validation covers
{: #scope-of-the-validation }

The page reads the line's own model and checks your selection with a SAT solver, as the CLI does. The block ends in `product:resolve` and `product:derive`, which check it again on your computer, so the CLI has the final word. [`product:validate`](/cli/product/validate) runs the full analysis.
