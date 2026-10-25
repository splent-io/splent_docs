---
layout: default
title: feature:install
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/install
nav_order: 1
---

# feature:install
{: .no_toc }

Installs a feature into the active product in one step. It clones the feature, installs its missing dependencies first, registers it, merges its environment variables and starts its own services. It is the usual way to add a feature, and it runs the lower-level commands for you.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 146" role="img" aria-labelledby="fi-fig-title">
  <title id="fi-fig-title">The steps feature:install runs</title>
  <defs>
    <marker id="fi-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <g text-anchor="middle">
    <rect x="20" y="20" width="128" height="72" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="84" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Fetch</text>
    <text x="84" y="72" font-size="11" fill="var(--fg-muted)">version and clone</text>
    <rect x="168" y="20" width="128" height="72" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="232" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Dependencies</text>
    <text x="232" y="72" font-size="11" fill="var(--fg-muted)">missing ones first</text>
    <rect x="316" y="20" width="128" height="72" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="380" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Register</text>
    <text x="380" y="72" font-size="11" fill="var(--fg-muted)">attach or add</text>
    <rect x="464" y="20" width="128" height="72" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="528" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Env merge</text>
    <text x="528" y="72" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">product:env</text>
    <rect x="612" y="20" width="128" height="72" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="676" y="52" font-size="13" font-weight="600" fill="var(--fg-strong)">Services</text>
    <text x="676" y="72" font-size="11" fill="var(--fg-muted)">the feature's own</text>
  </g>

  <line x1="150" y1="56" x2="164" y2="56" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fi-arrow)"/>
  <line x1="298" y1="56" x2="312" y2="56" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fi-arrow)"/>
  <line x1="446" y1="56" x2="460" y2="56" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fi-arrow)"/>
  <line x1="594" y1="56" x2="608" y2="56" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fi-arrow)"/>

  <path d="M 232 94 V 120 H 84 V 98" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#fi-arrow)"/>
  <text x="248" y="124" font-size="11.5" fill="var(--fg-muted)">each missing dependency goes through the same steps first</text>
</svg>
<figcaption>Pinned mode clones a tag into the cache and attaches it. Editable mode clones to the workspace root and adds it.</figcaption>
</figure>

---

## Example

```bash
splent feature:install splent-io/splent_feature_proxy                         # asks the mode and the version
splent feature:install splent-io/splent_feature_cache --pinned --version v1.5.6   # no prompts
splent feature:install drorganvidez/fake_users --editable --dev                 # editable, dev only
```

```
  installing cache (pinned)

  version  fetching available versions...

    1)  v1.5.6 (latest)
    2)  v1.5.5
    3)  v1.5.4

  Select version [1]: 1
  version  selected v1.5.6
  cache    cache@v1.5.6 already cached
  attach   cache@v1.5.6
  env      generate + merge
  docker   starting cache services

  cache installed.
```

```
  installing proxy (editable)

  clone    proxy (editable)
  add      proxy
  env      generate + merge
  docker   starting proxy services

  proxy installed.
```

## Options

| Option | Description |
|--------|-------------|
| `--editable` | Clone as an editable copy at the workspace root. |
| `--pinned` | Pin a released version, from the cache. |
| `--version <tag>` | The version to pin, such as `v1.2.3`. Pinned mode only. Skips the version prompt. |
| `--dev` | Add to `features_dev`, development only. |
| `--prod` | Add to `features_prod`, production only. |

Without `--editable` or `--pinned`, a feature that already exists at the workspace root is installed as editable. Otherwise the command asks.

---

## What it does

| Step | Pinned | Editable |
|------|--------|----------|
| **1. Fetch** | Lists the newest semver tags on the forge, up to ten, latest by default, unless `--version` names one. Clones exactly that tag into `.splent_cache/` with [`feature:clone`](/cli/feature/clone) when it is not cached, with no fallback to the default branch. | `git clone` to the workspace root at the latest tag, or the default branch when there is none, SSH first and HTTPS as fallback. A fresh clone is switched to `main` with its full history, as [`feature:unlock`](/cli/feature/unlock) does. Skipped when the directory exists. |
| **2. Dependencies** | See [Dependency resolution](#dependency-resolution). | The same. |
| **3. Register** | [`feature:attach`](/cli/feature/attach) pins `ns/feature@version`, links it, runs `pip install -e` in the web container and reloads Flask. | [`feature:add`](/cli/feature/add) declares `ns/feature`, links it, runs `pip install -e` and reloads Flask. |
| **4. Env merge** | `product:env --generate` and `--merge`, so the new variables (ports, upstream hosts) are available. | The same. |
| **5. Services** | Starts the feature's own Docker services, when it has a compose file. The product is not restarted. | The same. |

Once the install succeeds, the product's forge workflows follow the new feature, as after any command that changes the features (see [Keeping the workflows in step](/foundations/continuous-delivery#keeping-the-workflows-in-step)). `feature:attach` and `feature:add` run with their output captured, so they write the workflow and `feature:install` prints the line, `Updated .forgejo/workflows/splent-validate.yml for the product's features.`

A version whose tag does not exist is refused with `<feature> has no version <version> on the forge, so nothing was installed.` and exit 1, and nothing is cached or pinned. An editable clone that cannot switch to `main` prints `Could not switch <short> to its main branch.` and the install goes on, at the release it was cloned from.

### Dependency resolution

After cloning and before registering, the command reads `[tool.splent.contract.requires].features` from the feature's `pyproject.toml`. The contract is used rather than the UVL because a new or third-party feature may be in no UVL model yet.

```toml
# splent_feature_notes_tags/pyproject.toml
[tool.splent.contract.requires]
features = ["notes"]
```

When a required feature is missing from the product, the command lists it and asks.

```
  notes_tags requires features not installed in my_first_app:
    - notes

  Install them first? [Y/n]: y
```

Yes runs `feature:install` for each one, recursively, so the dependencies of `notes` are resolved too.

| Rule | Detail |
|------|--------|
| Compared against | Every feature the product declares, in `features`, `features_dev` and `features_prod`, whatever `SPLENT_ENV` is |
| Matching | By short name, so `"notes"` matches `splent-io/splent_feature_notes` and `splent-io/splent_feature_notes@v1.5.7` |
| Namespace of a missing one | As it is declared in any product of the workspace. Failing that, the namespace of its copy in `.splent_cache`, then of an editable copy at the workspace root, then `splent-io`. Never the namespace of the feature that requires it |

### When to use the lower-level commands

| Command | Use it directly when |
|---------|----------------------|
| [`feature:clone`](/cli/feature/clone) | You only want a version in the cache |
| [`feature:add`](/cli/feature/add) | The feature is at the workspace root and you need no env merge or services |
| [`feature:attach`](/cli/feature/attach) | The feature is cached and you need no env merge or services |

---

## Requirements

- A selected product (`SPLENT_APP`). `SPLENT_ENV`, `dev` by default, chooses the environment for the env merge and the services.
- Pinned mode reaches the forge (`git.splent.io` by default) for the tags and the clone, unless `--version` names a cached version.
- Editable mode reaches the repository over SSH or HTTPS.

## See also

- [`feature:remove`](/cli/feature/remove). Take a feature out of the product
- [Env placeholders](/foundations/env-placeholders). `__PRODUCT__` and `__FEATURE_HOST_DIR__`, resolved during the env merge
