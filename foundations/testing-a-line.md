---
layout: default
title: Testing a whole product line
parent: Foundations
permalink: /foundations/testing-a-line
nav_order: 15
---

# Testing a whole product line
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Your tests can pass in your product and fail in another product of the same line. To find out, SPLENT builds a sample of the products of the line and runs their tests. [`spl:test`](/cli/spl/test) has every option.

## The problem, with two features
{: #the-problem }

A line with two optional features, `profile` and `mail`, allows four products.

| Product | `profile` | `mail` |
|---------|-----------|--------|
| 1 | no | no |
| 2 | yes | no |
| 3 | no | yes |
| 4 | yes | yes |

You work on product 4 and your tests pass. Somebody else builds product 2 and it breaks, because `profile` uses `mail` and nobody wrote that down.

---

## Why not test them all
{: #why-not-all }

Every optional feature doubles the number of products. Ten make 1,024, and a real line easily has millions. So you test a sample, and there are two ways to choose it.

**Pairwise** makes every pair of choices, such as "with `profile` and without `mail`", appear in some product. Most of these failures need only one or two choices, so a few products are enough to find them.

| Line | Products it allows | Products to test |
|------|--------------------|------------------|
| A small one | 432 | 9 |
| A large one | 9,967,104 | 12 |

**Uniform random** works like a poll. Every product has the same probability of being picked, so the result holds for the whole line, with a margin. Use it when you want to know [how much of the line works](/cli/spl/test#random).
{: #how-much }

---

## Try it in two minutes
{: #try-it }

You need Docker running and the [SPLENT CLI](/getting-started). You do not need a product, and nothing in your workspace changes.

See which products it would test. Nothing runs yet.

```bash
splent spl:test sample_splent_spl --list
```

Test them. It takes about two minutes, and one more the first time.

```bash
splent spl:test sample_splent_spl
```

```
  9 configurations of 432, pairwise
  213 of the 213 pairs of choices (100%)
  Every configuration has auth, public, settings, theme
  ...
  #   Unit   Integ  Func   Time    Features
  1   pass   pass   pass   26s     mail, redis, session_filesystem
  2   pass   pass   pass   30s     all but session_filesystem
  ...
  9 passed, in 1m39s
```

Each line is one product, and the last column is what it has besides the features every product has.

---

## Fixing a failure
{: #a-failure }

When `profile` uses `mail` without saying so, the output ends like this.

```
  profile, 1 integration test(s)
    test_digest.py::test_digest_is_sent_by_mail
      ModuleNotFoundError: No module named 'splent_io.splent_feature_mail'
    Fails without mail, in 3, 5, 7. Confirmed: one of them passes with that one choice changed.
    Make it work there, or leave those configurations out of the line:
      profile => mail
```

The last line reads "`profile` needs `mail`". Choose one of two fixes.
{: #what-to-do }

- If `profile` should work without `mail`, change its code. [`optional_module`](/framework/site) is made for a feature the product may not have.
- If `profile` really needs `mail`, say so in the model of the line, `splent_spl_my/my_spl.uvl`. Then nobody can build a product with one and without the other.

```
constraints
    profile => mail
```

Publish that version of the line with [`spl:publish`](/cli/spl/publish), and run `spl:test` again to see it pass.

---

## When to run it
{: #when }

| Moment | Command |
|--------|---------|
| You added a feature to the line | `splent spl:test my_spl --feature notes` |
| You are about to release a feature you changed | `splent spl:test my_spl --feature notes --with notes` |
| You want to know what that release does to the products that exist | [`splent feature:impact notes --products`](/cli/feature/impact#across-products) |
| Before a release of the line | `splent spl:test my_spl` |
| You want a figure for the whole line, for a report or a paper | `splent spl:test my_spl --strategy random --failing 5` |

---

## What it does not tell you
{: #limits }

- It is as good as your [tests](/foundations/feature-testing). A failure no test looks at stays hidden.
- Pairwise can miss a failure that needs three features at once. `--strategy random` finds it if it affects enough products. In a small line, `--strategy all` tests every product.
