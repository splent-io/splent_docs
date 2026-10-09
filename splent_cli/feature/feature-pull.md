---
layout: default
title: feature:pull
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/pull
nav_order: 1
---

# feature:pull
{: .no_toc }

Run `git pull` on the editable features, the working copies at the workspace root.

---

## Usage

```
splent feature:pull [<feature_name>]
```

| Argument | Description |
|----------|-------------|
| `<feature_name>` | Optional. Pull only this feature (e.g. `splent_io/splent_feature_auth`). If omitted, all editable features are pulled. |

### Examples

Pull all editable features.

```
splent feature:pull
```

Pull a specific feature.

```
splent feature:pull splent_io/splent_feature_auth
```

### Example output

```
Pulling 4 editable feature(s):

  ✔  splent_io/splent_feature_auth  Already up to date.
  ✔  splent_io/splent_feature_redis  Updating a1b2c3d..e4f5a6b
Fast-forward
 src/splent_io/splent_feature_redis/config.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
  ✖  splent_io/splent_feature_mail  not a git repo
  ✔  splent_io/splent_feature_profile  Already up to date.

3/4 pulled successfully.
```

Each line shows what git printed, in full, so a feature that moved forward lists the files it changed. When any feature fails, the command exits 1.

---

## Description

Finds the editable features at the workspace root (`<workspace>/splent_feature_*/`, where `feature:create`, `feature:unlock` and `feature:install --editable` put them) and runs `git pull --ff-only` in each one. Versioned snapshots in `.splent_cache/` are never touched. They are immutable by design.

`<feature_name>` accepts both `namespace/feature_name` and plain `feature_name` formats, with or without the `splent_feature_` prefix. If the namespace is omitted, all editable copies matching the feature name are pulled regardless of namespace. For any other git command, use [`feature:git`](/cli/feature/git).

{: .note }
The pull fails if the feature has local commits that diverge from the remote, because `--ff-only` never merges. It also fails if uncommitted changes touch files the incoming commits change, since git will not overwrite them. Uncommitted changes to other files do not block it. Commit, stash or rebase first, then pull again.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
