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

## The problem, with two features
{: #the-problem }

Say your line has two optional features, `profile` and `mail`. A product can have both, one of them, or none. That is four products.

| Product | `profile` | `mail` |
|---------|-----------|--------|
| 1 | no | no |
| 2 | yes | no |
| 3 | no | yes |
| 4 | yes | yes |

You work on a product that has both, and your tests pass. Somebody else builds product 2, without `mail`, and it breaks, because `profile` used `mail` and nobody had written that down.

Your tests were fine. They ran on the wrong product. The way to find it is to test other products of the line too.

---

## Why not test them all
{: #why-not-all }

Every optional feature doubles the number of products. Ten make 1,024. A real line easily has millions, and testing them all would take years.

The way out is that **most of these failures need only one or two choices**, such as "with `profile` and without `mail`". So it is enough that every pair of choices appears in some product you test. That is called **pairwise** testing, and it needs very few products.

| Line | Products it allows | Products to test |
|------|--------------------|------------------|
| A small one | 432 | 9 |
| A large one | 9,967,104 | 12 |

SPLENT picks them for you.

---

## Try it in two minutes
{: #try-it }

You need Docker running and the [SPLENT CLI](/getting-started). You do not need a product, and nothing in your workspace changes.

**Step 1. See which products it would test.** Nothing runs yet.

```bash
splent product:test-matrix sample_splent_spl --list
```

**Step 2. Test them.** It takes about two minutes, and one more the first time.

```bash
splent product:test-matrix sample_splent_spl
```

```
  product:test-matrix  sample_splent_spl
  9 configurations of 432, pairwise
  213 of the 213 pairs of choices (100%)
  Every configuration has auth, public, settings, theme

  Preparing the lab, then 2 configuration(s) at a time

  #   Unit   Integ  Func   Time    Features
  1   pass   pass   pass   26s     mail, redis, session_filesystem
  2   pass   pass   pass   30s     all but session_filesystem
  3   pass   pass   pass   19s     admin, nginx, phpmyadmin, profile, session_filesystem
  4   pass   pass   pass   19s     confirmemail, mail, mailhog, phpmyadmin, reset, session_filesystem
  5   pass   pass   pass   22s     admin, redis, session_redis
  6   pass   pass   pass   23s     confirmemail, mail, nginx, profile, redis, reset, session_redis
  7   pass   pass   pass   18s     mail, mailhog, nginx, reset, session_filesystem
  8   pass   pass   pass   18s     confirmemail, mail, mailhog, profile, session_filesystem
  9   pass   pass   pass   14s     session_filesystem

  9 passed, in 1m39s
```

Each line is one product, and the last column is what it has besides the features every product has. All `pass` means that no pair of choices in this line breaks anything its tests look at.

---

## A failure, from start to end
{: #a-failure }

This is what the example of the beginning looks like. In this run somebody made `profile` use `mail` without saying so.

```bash
splent product:test-matrix sample_splent_spl --feature profile --with profile
```

`--with profile` tests the copy of `profile` in your workspace, and `--feature profile` leaves out the products without it.

```
  product:test-matrix  sample_splent_spl
  9 configurations of 432, pairwise
  173 of the 173 pairs of choices (100%)
  Every configuration has auth, public, settings, theme

  Preparing the lab, then 3 configuration(s) at a time

  #   Unit   Integ  Func   Time    Features
  2   pass   pass   pass   21s     mail, mailhog, phpmyadmin, profile, session_filesystem
  3   pass   FAIL   pass   26s     admin, nginx, profile, redis, session_filesystem
  1   pass   pass   pass   28s     all but mailhog, session_filesystem
  4   pass   pass   pass   27s     confirmemail, mail, mailhog, profile, redis, reset, session_redis
  6   pass   pass   pass   21s     all but phpmyadmin, redis, session_redis
  5   pass   FAIL   pass   24s     phpmyadmin, profile, redis, session_redis
  7   pass   FAIL   pass   20s     nginx, profile, session_filesystem
  8   pass   pass   pass   21s     admin, confirmemail, mail, profile, session_filesystem
  9   pass   pass   pass   21s     mail, profile, reset, session_filesystem

  Changing one choice at a time to confirm the cause, 1 run(s)

  What fails

  profile, 1 integration test(s)
    test_digest.py::test_digest_is_sent_by_mail
      ModuleNotFoundError: No module named 'splent_io.splent_feature_mail'
    Fails without mail, in 3, 5, 7. Confirmed: one of them passes with that one choice changed.
    Make it work there, or leave those configurations out of the line:
      profile => mail

  6 passed, 3 failed, in 1m42s
```

Read it from the bottom.

1. **`profile => mail`** is the answer. It reads "`profile` needs `mail`".
2. **`Confirmed`** means it is not a guess. It took a product that failed, added `mail`, ran it again, and it passed.
3. **`Fails without mail, in 3, 5, 7`** says in which rows of the table to see it.
4. **The lines above** are the test that failed and its error.

---

## What to do about it
{: #what-to-do }

There are two ways to fix it, and only you know which one is right.

**If `profile` should work without `mail`**, change its code. [`optional_module`](/framework/site) is made for a feature the product may not have.

**If `profile` really needs `mail`**, say so in the model of the line. Then nobody can build a product with one and without the other.

Open the model, `splent_spl_my/my_spl.uvl`, and add the line it printed under `constraints`.

```
constraints
    profile => mail
```

Publish that version of the line with [`spl:publish`](/cli/spl/publish), and run the matrix again to see it pass.

---

## How much of the line works
{: #how-much }

Pairwise answers "does any pair of features break?". Sometimes the question is another one, "if somebody builds any product of my line, will it work?". Then you need a poll.

A poll asks a few people picked at random and says "between 40% and 46%, with 95% confidence". This does the same with products.

```bash
splent product:test-matrix my_spl --strategy random --failing 5
```

It tests about 59 products, in a line of a thousand or of a billion. If none fails, you can say **"at least 95% of my line works, with 95% confidence"**, as far as your tests can see.

It only works because every product has the same probability of being picked. [How to read the answer](/cli/product/test-matrix#random).

---

## When to run it
{: #when }

| Moment | Command |
|--------|---------|
| You added a feature to the line | `splent product:test-matrix my_spl --feature notes` |
| You are about to release a feature you changed | `splent product:test-matrix my_spl --feature notes --with notes` |
| You want to know what that release does to the products that exist | `splent feature:impact notes --products` |
| Before a release of the line | `splent product:test-matrix my_spl` |
| You want a figure for the whole line, for a report or a paper | `splent product:test-matrix my_spl --strategy random --failing 5` |

---

## What it does not tell you
{: #limits }

- **It is as good as your tests.** A failure no test looks at stays hidden.
- **A failure that needs three features at once can escape.** `--strategy random` finds it if it affects enough products. With `--strategy all` nothing escapes, in a line small enough to test whole.

---

## See also

- [`product:test-matrix`](/cli/product/test-matrix), every option.
- [`feature:impact`](/cli/feature/impact#across-products), what a release breaks in the products that exist.
- [Feature testing](/foundations/feature-testing), how to write the tests it runs.
