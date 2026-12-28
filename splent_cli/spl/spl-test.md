---
layout: default
title: "spl:test"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/test
nav_order: 14
---

# spl:test
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:test` builds a sample of the products of a line and runs their tests. There are two ways to choose the sample, and each one answers a different question.

| | Pairwise | Uniform random |
|---|---|---|
| **Answers** | Which features break each other? | What part of the line fails? |
| **Tests** | Every pair of choices, at least once | Products picked with the same probability |
| **Tells you** | The cause, and how to fix it | A percentage, with its margin |
| **Command** | `splent spl:test my_spl` | `splent spl:test my_spl --strategy random` |

Start with pairwise. New to this? Read [Testing a whole product line](/foundations/testing-a-line).

---

## Pairwise
{: #pairwise }

```bash
splent spl:test sample_splent_spl
```

```
  9 configurations of 432, pairwise
  ...
  #   Unit   Integ  Func   Time    Features
  2   pass   pass   pass   21s     mail, mailhog, phpmyadmin, profile, session_filesystem
  3   pass   FAIL   pass   26s     admin, nginx, profile, redis, session_filesystem
  ...
  What fails

  profile, 1 integration test(s)
    test_digest.py::test_digest_is_sent_by_mail
      ModuleNotFoundError: No module named 'splent_io.splent_feature_mail'
    Fails without mail, in 3, 5, 7. Confirmed: one of them passes with that one choice changed.
    Make it work there, or leave those configurations out of the line:
      profile => mail

  6 passed, 3 failed, in 1m42s
```

To fix it, make `profile` work without `mail`, or add `profile => mail` to the constraints of the model and publish it with [`spl:publish`](/cli/spl/publish).

| It says | Means |
|---------|-------|
| `Fails without mail … Confirmed` | That is the cause, proven with an extra run |
| `What they share: without mail` | A clue, not proven |
| `with cloudflare or with recaptcha. Either one is enough` | Both fail for the same reason, often something the line lacks |
| `Fails in every configuration` | The test or the feature is broken, whatever you choose |
| `No one or two features explain it` | It takes three or more features, or the test fails at random |
| `not tested` | The lab could not run it. It says nothing about your features |

---

## Uniform random
{: #random }

```bash
splent spl:test cms_spl --strategy random --failing 5
```

```
  59 configurations of 9,967,104, uniform random
  Finds a failure that affects 5.0% of the products or more, with 95% confidence
  ...
  None failed. At most 5.0% of the products of the line fail, with 95% confidence.
```

`--failing` works out how many products to test.

| To find a failure that affects | Use | Products |
|--------------------------------|-----|----------|
| One product in four | `--failing 25` | 11 |
| One in twenty | `--failing 5` | 59 |
| One in a hundred | `--failing 1` | 299 |

| It says | Means |
|---------|-------|
| `None failed. At most 5.0% …` | There may still be a failure, in one product out of twenty at most |
| `Between 2.8% and 18.7% …` | Some failed, and the real figure is in between |
| `Every one of the products of the line was tested …` | The line is small, so the figure is exact |

The sampling is [flamapy](https://www.flamapy.org)'s, by [Heradio et al., 2022](https://doi.org/10.1007/s10664-021-10102-5).

---

## Variants
{: #variants }

They work with both types, unless they say otherwise.

| You want | Add |
|----------|-----|
| See the sample and test nothing | `--list` |
| A quick look | `--max 5` |
| Test a feature you have not released | `--with notes --feature notes` |
| Only the products that have a feature | `--feature notes` |
| Only one level of tests | `--level integration` |
| Every product of a small line | `--strategy all` |
| A surer answer, with random | `--confidence 99` |
| Another sample, with random | `--seed 7` |
| No extra runs to confirm a cause | `--no-confirm` |
| More or fewer products at a time | `--jobs 2`. Each one takes about 3 GB of memory |
| The result for a script | `--json` |

---

## Reference

- **Your workspace is not touched.** Each product gets its own containers and an empty database, removed at the end.
- **It tests the newest releases** of the features, unless you use `--with`.
- **Without a line**, it takes the one of the selected product.
- **Without `--max`**, it tests all that pairwise needs, 10 products with `random` and 200 with `all`.
- **It exits 0** when everything passes and 1 otherwise, so it works in CI.
- **The full logs** are in `.splent_cache/spl_test/<line>/<date>/`.
- **Parameters** keep their default value. Their other values are not tested.
- **It needs** Docker running and Internet.
