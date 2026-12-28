---
layout: default
title: feature:compat
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/compat
nav_order: 7
---

# feature:compat
{: .no_toc }

`feature:compat` compares the contracts of two features and shows what would clash if a product had both. To check every feature of a product, use [`product:validate`](/cli/product/validate).

```bash
splent feature:compat splent_feature_notes splent_feature_accounts
```

```
  Compatibility · splent_feature_notes  vs  splent_feature_accounts
  ──────────────────────────────────────────────────────────────────────
  splent_feature_notes: Notes with title and body owned by the authenticated user
  splent_feature_accounts: User accounts with sign in, sign out and sessions

  ℹ️  INFO     [hooks]
           Hook slot 'layout.authenticated_sidebar' has callbacks in both, both will run.
           Features: splent_feature_notes, splent_feature_accounts

  ℹ️  INFO     [requires]
           splent_feature_notes declares a dependency on splent_feature_accounts.

  ──────────────────────────────────────────────────────────────────────
  2 info
```

| Severity | Finding |
|----------|---------|
| error | The same route, or the same blueprint name, in both |
| warning | The same model class, or the same service class, in both |
| info | A hook slot both fill (both callbacks run), an environment variable both require, or one declaring a dependency on the other |

With nothing to report, it prints `✅ Compatible.`

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF_A`, `FEATURE_REF_B` | Package names, not short names. Also `namespace/name` or `name@version` |
| `--min-severity` | `error`, `warning` or `info` (default). Hides what is below |
| `--json` | Print a JSON array, each finding with `severity`, `field`, `values`, `features` and `message` |

Each feature is read from the workspace root first, then from `.splent_cache/features/<namespace>/`, at the version given or else the first cached one by name.

It exits 0 whatever it finds, and 1 with `Not found: <name>` when a feature is missing. It needs a selected product (`SPLENT_APP`).
