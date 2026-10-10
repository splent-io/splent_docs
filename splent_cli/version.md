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

Show a complete version snapshot of the SPLENT workspace.

---

## Usage

```
splent version [--json]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--json` | Output in JSON format (useful for CI and scripting). |

---

## Description

Displays the full version state of the workspace in a single view.

- `splent_cli` and `splent_framework` versions, read directly from their `pyproject.toml` files in the workspace (always up to date, regardless of when the editable install was last run)
- Python version
- Active product and its version
- Every feature declared in `[tool.splent].features`, with its pinned version (or `editable`) and where it was found, in the cache, at the workspace root (an editable feature), or nowhere
- A short **fingerprint**, an 8-character hash of the entire version state

{: .important }
Two workspaces with the same fingerprint are identical in terms of versions. Use it when reporting bugs or comparing environments.


### Example output

```
SPLENT workspace snapshot
────────────────────────────────────────────────────────
  CLI            1.28.2
  Framework      1.18.1      ✔ compatible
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

### JSON output

```
splent version --json
```

```json
{
  "cli": "1.28.2",
  "framework": "1.18.1",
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

## Version source

CLI and Framework versions are read directly from their `pyproject.toml` files in the workspace, not from installed package metadata. This ensures the version shown is always current, even if the editable install has not been refreshed since the last version bump.

If there is no local source (e.g. installed from PyPI), `importlib.metadata` is used as a fallback, and `unknown` is shown when neither is available.

`location` in the JSON output is `cache`, `workspace` or `missing`. A feature
that is declared but found nowhere shows `✖ not found` in the text output.
With no product selected, `product` is `null` and `features` is empty.

If `SPLENT_APP` names a directory that does not exist, the text output shows
`Product  <name>  ✖ not found` and the JSON has `"found": false`. If the
product's `pyproject.toml` is not valid TOML, the command still exits 0. It
prints `⚠ <path>/pyproject.toml is not valid TOML (<parser error>); features could not be read.`
in place of the feature list, and puts the same text in `warning` with
`features` empty. `warning` is `null` when everything could be read.
