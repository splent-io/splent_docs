---
layout: default
title: Editable and pinned features
parent: Foundations
permalink: /foundations/editable-and-pinned
nav_order: 5
---

# Editable and pinned features
{: .no_toc }

Every feature a product declares is either editable or pinned. An editable feature, `splent_io/splent_feature_reports`, is a working copy you change, and the product runs whatever is in it. A pinned feature, `splent_io/splent_feature_shop@v1.17.0`, is a read-only snapshot of a release, the same on every machine. You develop with editable features, ship pinned ones, and the CLI moves a feature between the two without you copying code.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Side by side

| | Editable | Pinned |
|---|---|---|
| Entry in `pyproject.toml` | The name alone | The name plus a version, `@v1.17.0` |
| Code lives in | A working copy at the workspace root | A snapshot under `.splent_cache/features/` |
| Files | Read-write | Read-only, a shallow clone of the tag |
| Copies in a workspace | One, shared by every product that declares the feature without a version | One per version, side by side |
| Your edits | Reach the development app without reinstalling | Not allowed. Unlock the feature first |
| `db:migrate` | Generates migrations | Skips the feature and tells you to unlock it |
| `mode` in `splent.manifest.json` | `editable` | `pinned` |
| Production image installs | Whatever PyPI serves under the package name, never your working copy | That exact release from PyPI, or its git tag when PyPI does not serve it |
| `product:build` and `product:release` | Refused (see [Environment rules](#environment-rules)) | Required |
| Brought in with | [`feature:add`](/cli/feature/add) | [`feature:attach`](/cli/feature/attach) |
| Good for | Changing the feature | Using it, and anything that goes to production |

Pinned features are also called versioned features, and the cache calls their directories versioned snapshots.

---

## Declaring each kind

A product declares features in the three lists under `[tool.splent]` described in [Feature groups](/foundations/sources-of-truth/pyproject#feature-groups). Each list accepts both kinds, in any order.

```toml
[tool.splent]
features = [
    "splent_io/splent_feature_shop@v1.17.0",    # pinned
    "splent_io/splent_feature_notes@v0.12.1",   # pinned
    "splent_io/splent_feature_reports",         # editable
]
features_dev = [
    "splent_io/splent_feature_debug@v1.0.7",    # pinned, development only
]
features_prod = []
```

- The part after `@` is the release's git tag, `v` included. The production image asks PyPI for the same version without the `v`, so `@v1.17.0` becomes `splent_feature_shop==1.17.0`.
- An entry without `@` is editable. Nothing else decides the mode.
- The namespace can be written `splent_io` or `splent-io`. Commands that write entries keep the spelling the product already uses.
- A feature is declared once. [`feature:add`](/cli/feature/add) and [`feature:attach`](/cli/feature/attach) replace any earlier declaration of the same feature, in any list and in either mode, with its symlink.

The commands below keep these lines up to date. If you edit the file by hand, run [`product:resolve`](/cli/product/resolve) so the symlinks follow.

---

## Where each lives on disk

A product holds no feature code. Its `features/<namespace>/` directory holds one relative symlink per declared feature, named like the entry, version included.

```
splent_workspace/
├── splent_framework/
├── splent_cli/
├── splent_feature_reports/           ← working copy, read-write
├── .splent_cache/
│   └── features/
│       └── splent_io/
│           ├── splent_feature_shop@v1.16.0/   ← snapshot, read-only
│           └── splent_feature_shop@v1.17.0/   ← snapshot, read-only
└── my_first_app/
    ├── pyproject.toml
    └── features/
        └── splent_io/
            ├── splent_feature_shop@v1.17.0    → the v1.17.0 snapshot
            └── splent_feature_reports         → the working copy
```

At start the framework turns each entry back into the symlink path to find the feature (see [Feature loading](/framework/feature-loading)). The working copy is shared, so two products that declare `splent_io/splent_feature_reports` without a version run the same code, and a change for one is seen by the other. A product that must stay on a known release pins the feature. The [SPLENT Cache](/cache) page covers the cache and the commands that inspect and prune it.

---

## What happens to your edits

**Editable.** The development container installs the feature with `pip install -e` through the symlink, so a change to its code or templates reaches the development server without reinstalling or deriving again. You commit and push from the working copy like any git repository.

**Pinned.** When the CLI clones a version into the cache it makes every file read-only (except git's own files under `.git`), and commands that change code keep away.

- [`db:migrate`](/cli/database/migrate) skips a pinned feature and tells you to run `feature:unlock`. A release ships its migrations, and only an editable feature gets new ones.
- [`lint`](/cli/testing/linter) only checks the features at the workspace root.

A change forced into a snapshot would not travel anyway. `product:resolve --force` clones it again, and the production image never reads the cache. To change a pinned feature, unlock it.

---

## Moving between the two

<figure class="splent-figure">
<svg viewBox="0 0 760 236" role="img" aria-labelledby="eap-fig-title">
  <title id="eap-fig-title">The commands that move a feature between pinned and editable</title>
  <defs>
    <marker id="eap-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="24" width="230" height="188" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="36" y="50" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PINNED</text>
  <text x="36" y="80" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_shop@v1.17.0</text>
  <text x="36" y="112" font-size="12" fill="var(--fg)">A snapshot in .splent_cache/</text>
  <text x="36" y="132" font-size="12" fill="var(--fg)">Read-only, one per version</text>
  <text x="36" y="172" font-size="12" fill="var(--fg-muted)">What production accepts</text>

  <rect x="510" y="24" width="230" height="188" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="526" y="50" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">EDITABLE</text>
  <text x="526" y="80" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_shop</text>
  <text x="526" y="112" font-size="12" fill="var(--fg)">A working copy at the root</text>
  <text x="526" y="132" font-size="12" fill="var(--fg)">Read-write, shared</text>
  <text x="526" y="172" font-size="12" fill="var(--fg-muted)">Development only</text>

  <text x="380" y="48" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">feature:unlock</text>
  <text x="380" y="66" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">feature:add</text>
  <line x1="256" y1="80" x2="504" y2="80" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#eap-arrow)"/>

  <line x1="504" y1="128" x2="256" y2="128" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#eap-arrow)"/>
  <text x="380" y="152" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">feature:release --attach</text>
  <text x="380" y="170" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">feature:attach &lt;version&gt;</text>
  <text x="380" y="188" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">feature:pin, feature:upgrade</text>
</svg>
<figcaption>Unlocking turns a snapshot into a working copy. Releasing, attaching, pinning or upgrading points the product at a snapshot again.</figcaption>
</figure>

| Command | From | To | What it does |
|---------|------|----|--------------|
| [`feature:add`](/cli/feature/add) | Not declared, or pinned | Editable | Declares `<namespace>/<name>`, links the working copy at the workspace root and reinstalls the feature in the running web container. The working copy must exist. It replaces a pinned declaration, so it is the quick way back to a working copy you already have |
| [`feature:attach`](/cli/feature/attach) | Not declared, editable, or another version | Pinned | Declares `<namespace>/<name>@<version>`, fetching the version into the cache if needed, links the snapshot and reinstalls. A version whose tag is not on the forge is refused, and nothing is cloned under that name. The working copy stays where it is |
| [`feature:unlock`](/cli/feature/unlock) | Pinned | Editable | Copies the snapshot to the workspace root when no working copy is there, makes it writable, points `origin` at the forge, switches to `main` and pulls. Then it drops `@version` from the entry, swaps the symlink and reinstalls. The snapshot stays in the cache |
| [`feature:release`](/cli/feature/release) | Editable | Pinned, once attached | Cuts a version from the working copy (tag on the forge, package on PyPI), clones the tag into the cache and attaches it, after asking or straight away with `--attach`. It refuses a reference that already carries a version |
| [`feature:pin`](/cli/feature/pin) | Editable | Pinned | Pins every editable entry, in all three lists, to the highest version already in the cache. It does not ask the forge, and leaves the symlinks to `product:resolve` |
| [`feature:upgrade`](/cli/feature/upgrade) | Pinned or editable | Pinned | Moves an entry to the latest tag on the forge, cloning it when needed and replacing the symlink. An editable entry is offered that tag too |
| [`feature:outdated`](/cli/feature/outdated) | Pinned | Pinned | Reports which pinned features are behind the latest tag on the forge. `--upgrade` runs `feature:upgrade` for each |
| [`feature:detach`](/cli/feature/detach) | Pinned | Editable entry, no symlink | Removes the snapshot's symlink and uninstalls the feature, but only drops `@version`, so the entry stays as an editable declaration |
| [`feature:remove`](/cli/feature/remove) | Either | Not declared | Removes the entry, its symlink and its manifest record, and uninstalls the feature. The working copy and the cache stay |

None of these commands rewrites `pyproject.toml`. Each edits only the entries it changes, as [Commands that edit it](/foundations/sources-of-truth/pyproject#commands-that-edit-it) explains.

- To take a pinned feature out of a product, use `feature:remove`. `feature:detach` leaves an editable entry that points at a working copy the product may not have.
- [`feature:pull`](/cli/feature/pull) runs `git pull` in every working copy at the workspace root, and [`feature:discard`](/cli/feature/discard) deletes one, after warning about the products that declare it without a version. Neither touches a snapshot.
- [`feature:install`](/cli/feature/install) does the first steps in one. With `--editable` it clones the working copy if needed, on `main` with its full history, and runs `feature:add`. With `--pinned` it clones the version into the cache and runs `feature:attach`, refusing a tag the forge does not have. Both also merge the feature's environment variables and start its Docker services.

### A typical round trip

The product pins `splent_io/splent_feature_shop@v1.17.0` and shop needs a fix.

```bash
# Turn the pinned feature into a working copy at the workspace root
splent feature:unlock splent_feature_shop

# Edit, test, commit and push in <workspace>/splent_feature_shop

# Cut v1.17.1 from the working copy and pin the product to it
splent feature:release splent_feature_shop --bump patch --attach
```

The product now declares `splent_io/splent_feature_shop@v1.17.1`. The working copy stays at the workspace root, so the next `feature:unlock` reuses it and pulls `main`, which can be ahead of the version you had pinned.

---

## How each is installed

| | Development container | Production image |
|---|---|---|
| What installs features | `scripts/00_install_features.sh` when the container starts, and `feature:add`, `feature:attach` and `feature:unlock` when the web container is running | [`splent feature:pip-install`](/cli/feature/pip-install), in the builder stage of `docker/Dockerfile.<product>.prod` |
| Editable entry | `pip install -e` from the working copy, through the symlink | `pip install splent_feature_reports`, whatever PyPI serves under that name |
| Pinned entry | `pip install -e` from the snapshot, through the symlink | `pip install splent_feature_shop==1.17.0`, or the `v1.17.0` git tag when PyPI does not serve it |

{: .important }
> pip's `-e` and SPLENT's editable are different ideas. In development both kinds are installed with `pip install -e`, and only the directory behind the symlink differs. Production installs nothing from the workspace, so an editable entry gets whatever PyPI has under the package name, which may be an old release or nothing.

---

## Environment rules

Development accepts both kinds. Production accepts only pinned features, because the image installs from PyPI or a git tag and cannot reach a working copy.

| Command | Editable entries | Pinned entries |
|---------|------------------|----------------|
| [`product:resolve`](/cli/product/resolve) | Links the working copy. Without one at the workspace root it reports the feature as not found and moves on, and never clones one | Clones the tag into the cache when missing, then links the snapshot |
| [`product:derive --dev`](/cli/product/derive) | Accepted. After the pre-flight, the pipeline runs `product:resolve` | Accepted |
| [`product:build`](/cli/product/build) | Fails the [pre-flight](/cli/product/build#pre-flight-checks) for any entry in `features` or `features_prod` | Each version must be on PyPI or tagged on the forge, and [resolved in the workspace](/cli/product/build#pre-flight-checks) |
| [`product:derive --prod`](/cli/product/derive) | Skips that pre-flight phase, so `product:build` warns and asks whether to continue, defaulting to no | Accepted. The pipeline runs `product:resolve --prod` before the build |
| [`product:deploy`](/cli/product/deploy) | No check of its own. It deploys what `product:build` produced | Same |
| [`product:release`](/cli/product/release) | Refuses while any entry in `features`, `features_dev` or `features_prod` has no version | Required |

`product:build` never reads `features_dev`, so an editable feature declared only there does not block a build. `product:release` reads all three lists, because a release names a state of the repository, and an editable entry anywhere in it is not reproducible.

---

## Which one should I use

**Editable**, while you work on the feature itself.

- You are writing a new feature. [`feature:create`](/cli/feature/create) puts it at the workspace root, editable from the start.
- You need to fix or extend a feature, or generate a migration for it.
- You want a change to reach every product of the workspace that uses the feature.

**Pinned**, whenever you only use the feature.

- The product consumes the feature as released.
- The product is built, deployed or released for production. It has to be.
- A product must not pick up work in progress from a shared working copy.
- Every machine and every teammate should run the same code.

A product in daily development is often mixed, most features pinned and the one or two you are changing editable. Before production, release each editable feature you changed and attach the new version, or run [`feature:pin`](/cli/feature/pin) when the versions you want are already in the cache. The `product:build` pre-flight names any feature still without a version.

---

## See also

- [SPLENT Cache](/cache). How snapshots are stored, and the commands that inspect and prune them
- [pyproject.toml](/foundations/sources-of-truth/pyproject). The three feature lists and what reads each
- [Feature state](/foundations/sources-of-truth/feature-state). Where the manifest records each feature's mode
- [Feature lifecycle commands](/cli/feature/lifecycle). Add, attach, unlock, detach and remove
- [Feature release commands](/cli/feature/releasing). Release, upgrade, pin and outdated
- [`feature:pip-install`](/cli/feature/pip-install). How the production image installs features
