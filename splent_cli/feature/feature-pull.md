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

Runs `git pull --ff-only` in the editable features, the working copies at the workspace root. Snapshots in `.splent_cache` are never touched. For any other git command, use [`feature:git`](/cli/feature/git).

---

## Example

```bash
splent feature:pull
splent feature:pull splent_io/splent_feature_notes
```

```
Pulling 4 editable feature(s):

  ✔  splent_io/splent_feature_notes Already up to date.
  ✔  splent_io/splent_feature_cache  Updating a1b2c3d..e4f5a6b
Fast-forward
 src/splent_io/splent_feature_cache/config.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
  ✖  splent_io/splent_feature_mailer not a git repo
  ✔  splent_io/splent_feature_reports  Already up to date.

3/4 pulled successfully.
```

Each line shows git's whole output, so a feature that moved lists the files it changed. When any feature fails, the command exits 1.

## Options

| Argument | Description |
|----------|-------------|
| `<feature_name>` | Optional. Pull only this feature, as `namespace/feature_name` or `feature_name`, with or without the `splent_feature_` prefix. Without a namespace, every editable copy with that name is pulled. Without the argument, every editable feature is pulled. |

The editable features are the `<workspace>/splent_feature_*/` folders, where `feature:create`, `feature:unlock` and `feature:install --editable` put them.

{: .note }
`--ff-only` never merges, so a feature with local commits that diverge from the remote fails. So do uncommitted changes to files the incoming commits change. Uncommitted changes to other files do not block it. Commit, stash or rebase, then pull again.

## Requirements

- A selected product (`SPLENT_APP`).
