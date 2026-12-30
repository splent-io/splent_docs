---
layout: default
title: Releases of a line
parent: Foundations
permalink: /foundations/line-releases
nav_order: 17
---

# Releases of a line
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A release of a line says which version of every feature goes with which, tested together. A product names the release it follows and the features it wants, and gets the versions from there.

```toml
[tool.splent]
line = "my_spl@1.2.0"
select = ["reports", "search"]
```

That is the whole list of features of the product. The ones every product of the line has, and the ones `reports` and `search` need, come with the release.

| | Without a release | With a release |
|---|---|---|
| Who chooses the versions | Each product, feature by feature | The line, once |
| What was tested together | What each product tried | A sample of the products of the line |
| Moving to newer versions | One plan per product | `splent product:upgrade` |

---

## From the line to the product
{: #steps }

1. **Put a release together** with [`spl:release`](/cli/spl/release), in the workspace that has the working copy of the line.

   ```bash
   splent spl:release my_spl
   ```

2. **Review it, commit it and tag it.** The command prints the lines to copy. Then push the commit and the tag.

   ```bash
   git push origin HEAD v1.2.0
   ```

3. **Move each product** to it with [`product:upgrade`](/cli/product/upgrade#line). The first time, name the line.

   ```bash
   splent product:upgrade my_spl
   ```

   From then on, `splent product:upgrade` goes to the next release.

[`spl:ci`](/cli/spl/ci) has the forge do the first two on its own, every time something new passes, and leaves you a pull request in each product.

---

## The number
{: #number }

`spl:release` works it out from what changes.

| What changes | Number | Example |
|--------------|--------|---------|
| Only fixes | Patch | 1.2.0 to 1.2.1 |
| A feature adds something, or the line has a new feature | Minor | 1.2.1 to 1.3.0 |
| A feature leaves the line, or changes its major | Major | 1.3.0 to 2.0.0 |

The UVL model has its own version, with a DOI. The release records which one it uses.

---

## The files
{: #files }

`splent.line.toml` is the release. It is in the repository of the line, at the tag of the release, and `product:upgrade` copies it into the product. It is the same in every product, so never edit it there.

```toml
[line]
name = "my_spl"
version = "1.2.0"

[features.notes]
package = "splent_io/splent_feature_notes"
version = "v1.5.8"
always = true

[features.reports]
package = "splent_io/splent_feature_reports"
version = "v0.6.1"
needs = ["mail"]
```

| Key | Meaning |
|-----|---------|
| `always` | Every product of the line has the feature |
| `needs` | What comes with the feature when a product selects it |
| `env` | `dev` or `prod`, when the feature loads only there |

The release also has the DOI of the model and the versions of the framework and the CLI it was tested with.

---

## Its history, as in git
{: #history }

A release is a tag in the repository of the line, so you read its history as you read any other.

| To know | git | The line |
|---------|-----|----------|
| What each release changed | `git log` | [`splent spl:log my_spl`](/cli/spl/log) |
| What changes from one to another | `git diff` | [`splent spl:diff my_spl 1.0.0 1.2.0`](/cli/spl/diff) |
| Which release brought a version | `git blame` | [`splent spl:blame my_spl`](/cli/spl/blame) |
| Which upgrade breaks something | `git bisect` | [`splent spl:release my_spl`](/cli/spl/release#tests) does it on its own |
| Go to another release | `git checkout` | [`splent product:upgrade my_spl@1.1.0`](/cli/product/upgrade#line) |

---

## When a product needs something else
{: #own-choices }

What the product writes wins over the release.

```toml
[tool.splent]
line = "my_spl@1.2.0"
select = ["reports", "search"]
features = ["splent_io/splent_feature_search@v0.6.0"]
```

This product has `search` at `v0.6.0`, whatever the release says. [Keep it for something urgent](/foundations/line-scope). `product:upgrade` drops the entry once the line reaches that version. An entry without a version is a working copy, as in [any product](/foundations/editable-and-pinned), and stays.
