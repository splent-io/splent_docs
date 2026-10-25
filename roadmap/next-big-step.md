---
layout: default
title: Roadmap
permalink: /roadmap
nav_order: 11
---

# Next big step for SPLENT
{: .no_toc }

Where SPLENT could go next. Three directions, not mutually exclusive, each with a different impact. They are proposals, and none of the commands they sketch exists yet.
{: .fs-5 .fw-300 }

---

## Where SPLENT stands

| Area | What exists |
|------|-------------|
| Variability | Modular features, a UVL model per line, pre-flight checks over the model, the contracts and the infrastructure |
| Extension | Refinement between features, with service and template overrides, model extension and hook replacement |
| Lifecycle | Install, migrate, roll back and uninstall a feature, and dev and prod deployment in one command |
| Delivery | Multi-stage production images with health checks, CI that checks each change as a configuration of the line, feature upgrades as checked pull requests, and [deploying as a feature of the line](/foundations/continuous-delivery#automatic-deployment) |
| Configuration | [The configurator](/marketplace/configurator) in the marketplace validates a selection against the parsed model and emits the commands that build it |
| Analysis | [`spl:configurations`](/cli/spl/configurations) enumerates every valid selection of a line with Flamapy. `feature:impact` shows, for the selected product, what a feature depends on, what depends on it and what would break without it |

What is missing is what turns a framework that works into an ecosystem that changes how you work.

---

## Option A. Automated combinatorial testing

SPLENT checks that a configuration is satisfiable (`product:validate`), but not that it **works at runtime**. A command such as `product:test-matrix` would close that gap.

1. Take the valid configurations of the line, all of them or a sample (pairwise or t-wise). `spl:configurations` already enumerates them.
2. Derive a temporary product for each one (`product:derive --dev` in an isolated environment).
3. Run `feature:test --unit --integration --functional`.
4. Report which configurations pass, which fail and which feature is responsible.

```
  Configuration matrix for my_product

  #   Features                                    Unit  Integ  Func
  ------------------------------------------------------------------
  1   notes, landing, cache                        pass  pass   pass
  2   notes, landing, cache, reports               pass  pass   pass
  3   notes, landing, cache, mailer, followers     pass  pass   warn
  4   notes, landing, cache, mailer, digest        pass  pass   pass
  5   notes, landing, mailer, reports, digest      pass  FAIL   skip
      └─ integration: test_digest_schedule FAILED (cache required)

  5 configurations tested, 1 failure.
  Root cause: splent_feature_digest requires cache at runtime (not declared in UVL).
```

It finds what no other tool finds, such as a dependency between features the UVL does not capture, or a conflict that appears only in some combinations. It bridges the formal model and reality, and it is publishable as an original contribution ("Automated combinatorial testing of SPL products using UVL-driven configuration sampling"), with Flamapy for sampling and SPLENT for derivation and execution.

---

## Option B. Feature impact analysis across products

Each product's CI checks a feature upgrade in its own pull request. What is missing is one view, before a feature is released, of every product it would break. The existing `feature:impact` works on one product, so this needs another name.

1. Scan every product in the workspace, or in a remote registry.
2. Run the pre-flight checks and the tests of each product that uses the feature.
3. Report the impact of the change.

```
  Impact analysis for splent_feature_notes (v1.2.7 to v1.2.8)

  Product                  UVL    Contracts   Tests   Verdict
  ----------------------------------------------------------
  my_product               pass   pass        pass    safe
  my_other_product         pass   warn route  skip    review
  research_portal          pass   pass        FAIL    broken
    └─ test_notes_index: expected 200, got 404 (route changed)

  1 safe, 1 needs review, 1 broken.
```

It makes SPLENT a CI system that understands variability, not a wrapper around a CI service, which matters once five or more products share features. It is the natural step after A. If you can test one configuration, you can test the impact of a change across all of them.

---

## Option C. Remote derivation

The configurator already turns a selection into commands. The next step is a **Derive** button that generates the product on a server, or hands over its `deploy/` bundle and image, so someone who does not use a terminal can configure and get a variant. It is the most visible option and the least urgent, since the CLI is already usable.

---

## Recommendation

**Option A** first.

1. The pieces exist (Flamapy and `spl:configurations` for sampling, `product:derive` for derivation, `feature:test` for execution). What remains is orchestration.
2. Nobody has it. Academic SPL frameworks stop at model analysis, and DevOps tools do not understand variability.
3. It finds real bugs the formal model does not capture.
4. It is publishable.
5. Developers would run it every time they add a feature or change a contract.

Then **Option B**, and **Option C** when the audience grows beyond developers.

---

## Implementation sketch for Option A

```
splent product:test-matrix [--strategy pairwise|all|random] [--max N] [--level unit|integration|functional]
```

1. **Configuration sampling.** Use Flamapy to pick configurations from the UVL.
   - `all`. Every valid configuration, feasible for small models
   - `pairwise`. T-wise coverage, the default, which scales to large models
   - `random`. N random valid configurations
2. **Isolated derivation.** For each configuration, write a temporary `pyproject.toml` with only the selected features, run `product:derive --dev` in Docker-in-Docker or a worktree, and run `feature:test` at the chosen level.
3. **Result aggregation.** Collect pass and fail per configuration, find the failing feature, and detect patterns ("every configuration with X and without Y fails").
4. **Root cause analysis.** When a test fails, diff the failing configuration against passing ones to isolate the feature responsible.

| Part | Estimated size |
|------|----------------|
| Flamapy sampling | about 200 lines |
| Test orchestration (derive and test loop with isolation) | about 300 lines |
| Reporting (table and root cause heuristic) | about 150 lines |
| Tests | about 200 lines |
| Total | about 850 lines and one new command |
