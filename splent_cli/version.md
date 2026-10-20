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

Shows a version snapshot of the workspace, with a fingerprint. Two workspaces with the same fingerprint have the same versions, so paste it when you report a bug or compare environments.

---

## Example

```
splent version
```

```
SPLENT workspace snapshot
────────────────────────────────────────────────────────
  CLI            1.35.0
  Framework      1.19.0      ✔ compatible
  Python         3.13.12
  Product        my_first_app  0.0.1

  Features declared in pyproject:
  ├── splent_feature_notes             editable            ✔ workspace root
  ├── splent_feature_auth              @v1.5.8             ✔ in cache
  ├── splent_feature_public            @v1.6.1             ✔ in cache
  └── splent_feature_session_filesystem editable            ✔ workspace root
────────────────────────────────────────────────────────
  Fingerprint  7c2e91af
```

## Options

| Option | Description |
|--------|-------------|
| `--json` | Print JSON, for CI and scripts. |

```
splent version --json
```

```json
{
  "cli": "1.35.0",
  "framework": "1.19.0",
  "python": "3.13.12",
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
    },
    {
      "name": "splent_feature_auth",
      "version": "v1.5.8",
      "location": "cache",
      "ref": "splent-io/splent_feature_auth@v1.5.8"
    }
  ],
  "warning": null,
  "fingerprint": "7c2e91af"
}
```

---

## What it shows

| Line | Source |
|------|--------|
| CLI and Framework | Their `pyproject.toml` in the workspace, so the value is right even when the editable install was not refreshed. Without a local source, `importlib.metadata`, and `unknown` when neither is there |
| Python | The running interpreter |
| Product | The active product and its version |
| Features | Every feature in `[tool.splent].features`, with its pinned version or `editable`, and where it was found. `location` in JSON is `cache`, `workspace` or `missing` |
| Fingerprint | An 8-character hash of the whole version state |

## Special cases

- **No product selected.** `product` is `null` and `features` is empty.
- **A declared feature found nowhere.** The text output shows `✖ not found`.
- **`SPLENT_APP` names a directory that does not exist.** The text shows `Product  <name>  ✖ not found` and the JSON has `"found": false`.
- **The product's `pyproject.toml` is not valid TOML.** The command still exits 0. It prints `⚠ <path>/pyproject.toml is not valid TOML (<parser error>); features could not be read.` instead of the features, and puts the same text in `warning` with `features` empty. Otherwise `warning` is `null`.
