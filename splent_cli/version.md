---
layout: default
title: Version
command: version
parent: SPLENT CLI
permalink: /cli/version
nav_order: 23
---

# version
{: .no_toc }

`splent version` shows the versions your workspace runs, with a fingerprint. Two workspaces with the same fingerprint run the same versions. Paste it when you report a bug.

```bash
splent version
```

```
SPLENT workspace snapshot
────────────────────────────────────────────────────────
  CLI            1.63.1
  Framework      1.33.0      ✔ compatible
  Python         3.13.18
  Product        my_first_app  0.0.1

  Features declared in pyproject:
  ├── splent_feature_accounts          @v1.19.4            ✔ in cache
  ├── splent_feature_notes             editable            ✔ workspace root
  └── splent_feature_billing           @v1.4.2             ✔ in cache
────────────────────────────────────────────────────────
  Fingerprint  cf65705b
```

| Line | Shows |
|------|-------|
| CLI, Framework | The version this Python runs. For an editable install, the version in its checkout's `pyproject.toml`. `unknown` when neither is found |
| `✔ compatible` | The CLI and the framework share their major version. Otherwise `✖ mismatch` |
| Python | The running interpreter |
| Product | The selected product and its version, `(not selected)`, or `✖ not found` when `SPLENT_APP` names a missing directory |
| Features | Each entry of `[tool.splent].features`, pinned or `editable`, and whether it was found `in cache`, at the `workspace root` or `not found`. `features_dev` and `features_prod` are not listed |
| Fingerprint | Eight characters hashed from every version above |

---

## Getting JSON for a script

```bash
splent version --json
```

```json
{
  "cli": "1.63.1",
  "framework": "1.33.0",
  "python": "3.13.18",
  "compatible": true,
  "product": {
    "name": "my_first_app",
    "version": "0.0.1",
    "found": true
  },
  "features": [
    {
      "name": "splent_feature_notes",
      "version": null,
      "location": "workspace",
      "ref": "splent-io/splent_feature_notes"
    }
  ],
  "warning": null,
  "fingerprint": "cf65705b"
}
```

`location` is `cache`, `workspace` or `missing`. With no product selected, `product` is `null` and `features` is empty.

When the product's `pyproject.toml` is not valid TOML, the parser error goes in `warning`, or in place of the features in the text output, and the command still exits 0.

[`check:env`](/cli/check/env) checks the environment the versions run in.
