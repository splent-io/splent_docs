---
layout: default
title: product:test-matrix
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/test-matrix
nav_order: 17
---

# product:test-matrix
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`product:test-matrix` tests a product line, not one product. It derives a small sample of the products the line allows, runs their tests, and tells you which feature a failure depends on.

```bash
splent product:test-matrix sample_splent_spl
```

If this is new to you, read [Testing a whole product line](/foundations/testing-a-line) first. It explains the idea from scratch, with a real failure found and fixed.

---

## What happens when you run it
{: #what-happens }

1. **It picks the sample.** From the line's model, a few configurations in which every pair of choices appears at least once.
2. **It builds each one apart.** Each configuration gets containers of its own, with its own database. Your workspace, your products and their databases are not touched.
3. **It takes the steps of a product's CI.** Resolve the features, validate, install, apply the migrations to an empty database, run the tests.
4. **It compares.** A test that fails in some configurations and passes in others depends on a feature, and it looks for which.
5. **It checks its own answer.** It runs a failing configuration again with only that feature changed. If the tests pass, the cause is confirmed.
6. **It cleans up.** Every container and network is removed, also when you press Ctrl-C.

The features are the newest releases in the marketplace. To test code you have not released, see [Testing your own changes](#with).

---

## Seeing the sample first
{: #list }

`--list` shows the configurations and tests nothing. It takes a second.

```bash
splent product:test-matrix cms_spl --list
```

```
  product:test-matrix  cms_spl
  12 configurations of 9,967,104, pairwise
  1,712 of the 1,712 pairs of choices (100%)
  Every configuration has admin, auth, public, settings, theme
```

The line has almost ten million products, and twelve of them cover every pair. The same model always gives the same sample.

---

## Reading the result
{: #reading-the-result }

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

| In the table | Means |
|--------------|-------|
| `pass` | Every test of that level passed |
| `FAIL` | At least one failed |
| `-` | No test of that level ran |
| `all but cache` | The configuration has every optional feature except `cache` |

Under **What fails**, each block is one problem, however many configurations it shows in.

| It says | Means | What to do |
|---------|-------|------------|
| `Fails without mail … Confirmed` | The feature needs `mail` and nothing says so. Proven with an extra run | Remove the need, or add the constraint it prints |
| `What they share: without mail` | The same, but the extra run did not prove it | Treat it as a clue and open the log |
| `with cloudflare or with recaptcha. Either one is enough` | Two features fail for the same reason, often something both need and the line does not have | Read the error, then add what is missing to the line, or take the two features out |
| `Fails in every configuration` | The choice of features is not the reason | Fix the test or the feature, as with any other failure |
| `No one or two features explain it` | It takes three or more features, or the test fails at random | Run it again. If it changes, the test is not reliable |

Lines in yellow with `not tested` are problems of the lab, such as a server it cannot run, and say nothing about your features.

---

## Fixing what it finds
{: #fixing }

The last line of a block is a constraint, ready to use.

```
      profile => mail
```

You have two ways out, and only you know which is right.

- **The feature should work without it.** Change the code so it does, for instance with [`optional_module`](/framework/site), and leave the model alone.
- **The feature really needs it.** Add that line under `constraints` in the model, `splent_spl_<name>/<name>.uvl`, and publish it with [`spl:publish`](/cli/spl/publish).

[`spl:add-constraints`](/cli/spl/add-constraints) writes it for you when the feature imports the other one openly in its code. The matrix also finds the needs it cannot read there.

Then run the matrix again. Those configurations no longer exist, so they are not tested.

---

## Testing your own changes
{: #with }

`--with` tests the working copy of a feature in your workspace instead of its release, and `--feature` keeps only the configurations that have it. Together they answer the question you have before a release: does what I just changed work wherever this feature is used?

```bash
splent product:test-matrix my_spl --with notes --feature notes
```

---

## What part of the line fails
{: #random }

The default sample looks for the choices that break something. It cannot tell you how much of the line is broken, because it picks unusual products on purpose. For that, use `--strategy random`.

```bash
splent product:test-matrix cms_spl --strategy random --failing 5
```

```
  product:test-matrix  cms_spl
  59 configurations of 9,967,104, uniform random
  Finds a failure that affects 5.0% of the products or more, with 95% confidence
```

Every product of the line has the same probability of being picked, so what happens in the sample is an estimate of the whole line. It ends with a sentence like one of these.

| It says | Means |
|---------|-------|
| `None failed. At most 5.0% of the products of the line fail, with 95% confidence.` | There may still be a failure, in one product out of twenty at most |
| `Between 2.8% and 18.7% of the products of the line fail, with 95% confidence.` | Some failed, and the real figure for the line is in between |
| `Every one of the products of the line was tested, and 25.0% fail.` | The line is small and nothing is estimated |

**How many products to test** depends on how rare the failures you want to find are, and hardly at all on the size of the line. `--failing` works it out.

| You want to find a failure that affects | Use | Products to test |
|------------------------------------------|-----|------------------|
| One product in four | `--failing 25` | 11 |
| One in twenty | `--failing 5` | 59 |
| One in a hundred | `--failing 1` | 299 |

A line of a few hundred products needs fewer. `--confidence 99` makes the answer surer and the sample larger. If you prefer to set the size, use `--max`, and it tells you what a sample that size can find.

| | `pairwise` | `random` |
|---|---|---|
| Answers | Do any two choices break each other? | What part of the line fails? |
| Finds a failure that needs one rare pair | Yes, always | Only by luck |
| Lets you talk about the whole line | No | Yes, with a margin |

With `--feature notes`, the estimate is about the products that have `notes`.

The sampling is the one in [flamapy](https://www.flamapy.org), based on [Heradio, Fernandez-Amoros, Galindo, Benavides and Batory, *Uniform and scalable sampling of highly configurable systems*, Empirical Software Engineering 27, 2022](https://doi.org/10.1007/s10664-021-10102-5). A product counts once, however many nodes without a package or parameter values the model has for it.

---

## Making it shorter
{: #shorter }

A configuration of the sample line takes about 20 seconds and a large one several minutes. The first run also builds the lab's image, which takes one minute more.

| You want | Use |
|----------|-----|
| A quick look | `--max 5`. The first ones cover the most pairs, and it says how many |
| One level of tests | `--level integration` |
| No extra runs after a failure | `--no-confirm` |
| More at a time | `--jobs 4`. Each one takes about 3 GB of memory |

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `SPL_NAME` | The line to test. Without it, the line of the selected product |
| `--strategy` | `pairwise` (default), `all` for every configuration, or `random`, where [every product is as likely as any other](#random) |
| `--max N` | At most N configurations. Without it, all that `pairwise` needs, 200 for `all` and 10 for `random` |
| `--failing PERCENT` | With `random`, test the products needed to find a failure that affects this part of the line or more |
| `--confidence PERCENT` | With `random`, how sure `--failing` and the estimate are. Default, 95 |
| `--level` | `unit`, `integration` or `functional`. Can be repeated. Default, the three |
| `--feature NAME` | Only configurations that have this feature |
| `--with FEATURE` | Test your working copy of the feature. Can be repeated |
| `-j`, `--jobs N` | Configurations at a time. Default, one for every eight CPUs, up to 4, while they fit in the free memory |
| `--seed N` | Another sample, for `--strategy random` |
| `--list` | Show the sample and test nothing |
| `--no-confirm` | Leave out the runs that confirm a cause |
| `--json` | Print the result as JSON, for a script |

It exits 0 when every configuration passes and 1 otherwise, so a CI job can use it.

The full output of each configuration is in `.splent_cache/test_matrix/<line>/<date>/`, one file each, with every command it ran.

Parameters with a node in the model keep their default value. Their other values are not sampled.

---

## Requirements

- Docker, running.
- Internet, to download the features.
- `flamapy`, to read the model. The CLI container has it. Elsewhere, `pip install splent_cli[uvl]`.

---

## If something goes wrong
{: #troubleshooting }

| Message | What to do |
|---------|------------|
| `Docker daemon is not running` | Start Docker and try again |
| `<feature> has no release in the marketplace index` | Publish it, or test your copy with `--with` |
| `not tested, … a service the CI does not know how to run` | A feature brings a server the lab has no recipe for. See [the servers the CI runs](/foundations/continuous-delivery) |
| The computer slows down | Run it with `--jobs 1` |

---

## See also

- [Testing a whole product line](/foundations/testing-a-line) explains the idea step by step.
- [`feature:impact --products`](/cli/feature/impact#across-products) asks the opposite question, what a release does to the products that exist.
- [`product:validate`](/cli/product/validate) checks one configuration without running it.
- [`spl:configurations`](/cli/spl/configurations) counts the products of a line.
