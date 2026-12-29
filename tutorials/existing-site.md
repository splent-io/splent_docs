---
layout: default
title: "9. Change an existing site"
parent: Tutorials
nav_order: 9
permalink: /tutorials/existing-site
---

# Change an existing site
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Fork a site that other people built, run it on your machine, change one of its pages and check that the change would work in production.
{: .fs-5 .fw-300 }

---

## Prerequisites

You have completed [Tutorial 5, Release and deploy](/tutorials/release-deploy). You are inside the CLI container.

You also need an account on [git.splent.io](https://git.splent.io), which you [ask for](/contributing#getting-access), and a token of it in the workspace's `.env`. `splent env:tokens` explains how to get one.

The example is `innosoft_app`, the site of a student conference. Any SPLENT product works the same way.

---

## Step 1. Fork the product

```bash
splent product:fork innosoft_app
```

You get a clone in `/workspace/innosoft_app`. Its `origin` is your fork and its `upstream` is the original. See the changes the command made, and commit them.

```bash
cd innosoft_app
git diff
git commit -am "chore: run the images of the fork"
cd ..
```

---

## Step 2. Run it

```bash
splent product:select innosoft_app
splent product:resolve
splent product:derive --dev
```

`product:derive` ends with the address of the site. Open it.

The site has example data and none of the real one. Never ask for a copy of the real database to change a page.

---

## Step 3. See what it is made of

```bash
splent feature:list
splent product:params
splent product:validate
```

| Command | Tells you |
|---------|-----------|
| `feature:list` | The features of the site and their versions |
| `product:params` | What you can change without writing code |
| `product:validate` | Whether the site was in order before you touched it |

Fix what `product:validate` reports before you start, so you know that what comes later is yours.

---

## Step 4. Change a value

Most of what a site shows is a parameter. Open `innosoft_app/pyproject.toml` and add one to `[tool.splent.config]`.

```toml
[tool.splent.config]
SITE_BREADCRUMBS = "all"
```

Restart the site.

```bash
splent product:restart
```

The path to the page now shows on every page.

---

## Step 5. Change a page

The page of an event comes from `splent_feature_events`. Find which feature a page belongs to with its address.

```bash
splent product:routes
```

Copy its template into the product.

```bash
splent product:override events/detail.html
```

```
✅ src/innosoft_app/templates/events/detail.html copied from events. Change it there.
```

Open that file and add a line before the last `endblock` of the content.

{% raw %}
```html
<p class="container">{{ _('See you there.') }}</p>
```
{% endraw %}

Reload an event. The line is at the end of the page.

Keep the first line of the file. It records the version of the original, so `product:validate` can tell you when the feature changes it.

---

## Step 6. Check it against production

```bash
splent product:validate
```

```
  9. Templates  (the product's own, splent product:validate --only templates)
     ✅ The product's 6 templates can run on splent_framework 1.46.0
```

Your machine may have a newer framework than the site's image. This phase fails when a template needs something the pinned version does not have, which would be an error 500 on the server.

Now run the site as production does.

```bash
splent product:derive --prod
```

---

## Step 7. Share it

Work on a branch and push it to your fork.

```bash
cd innosoft_app
git switch -c event-closing-line
git add -A
git commit -m "feat: closing line in the page of an event"
git push -u origin event-closing-line
```

Open a pull request on the forge. Its CI validates the product and runs the tests.

| The change is for | Open the pull request to |
|-------------------|--------------------------|
| This site, and its owner wants it | The original, `splent-io/innosoft_app` |
| Your copy only | Your fork |

---

## Step 8. Bring in what the original changes

```bash
git fetch upstream
git merge upstream/main
splent product:resolve
splent product:validate
```

Do it often. Two weeks of changes merge easily, and three months do not.

---

## What you learned

- `product:fork` gives you a copy that cannot publish over the original.
- A change goes first to the panel, then to a parameter, then to a slot and last to a copied template.
- `product:validate` tells you what would fail in production.

[Working on an existing product](/foundations/existing-product) covers staging sites, moving a server to your fork and handing the work over.
