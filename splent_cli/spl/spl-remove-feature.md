---
layout: default
title: "spl:remove-feature"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/remove-feature
nav_order: 5.5
---

# spl:remove-feature
{: .no_toc }

Remove a feature from an SPL, together with the constraints that name it.

---

## Usage

```
splent spl:remove-feature <spl_name> <feature> [--force]
```

Requires **detached mode** (no product selected).

`<feature>` is the short name (`notes`) or the package
(`splent_feature_notes`).

## Options

| Option | Description |
|--------|-------------|
| `--force` | Remove the feature even when other features depend on it, dropping their constraints too. |

---

## How it works

The counterpart of [`spl:add-feature`](/cli/spl/add-feature). Editing the
`.uvl` by hand is how a model and its constraints drift apart. The
declaration is easy to find, the constraints naming it are further down.

1. Resolves the model like every `spl:*` command. Working copy, then cache,
   then UVLHub.
2. Looks the feature up by short name or package. When it is not declared,
   the command lists the features that are and exits non zero.
3. Refuses while another feature still depends on it (`a => <feature>`),
   because the model would no longer describe a satisfiable configuration.
   `--force` removes it anyway and drops those constraints.
4. Removes the declaration and every `a => b` constraint that names the
   feature on either side. A `constraints` section left empty is removed,
   and so is any `optional`, `mandatory`, `alternative` or `or` group left
   with nothing under it, since UVL rejects both.
5. Writes to the working copy, never to the cache. A model that so far
   only exists in the cache is first copied to `splent_spl_<name>/`, as
   [`spl:add-feature`](/cli/spl/add-feature#how-it-works) does.
6. Keeps the previous model as `<file>.uvl.bak`, writes atomically and
   re-reads the result with the same declaration pattern `spl:add-feature`
   parses with, so the two commands agree on what counts as declared. If
   the feature is still there or the file no longer parses, the original
   is restored and the command exits non zero.

Unlike `spl:add-feature`, nothing is asked. Once the checks pass the
removal happens; the dependency refusal in step 3 is the only guard.

---

## Example

```
$ splent spl:remove-feature sample_splent_spl mailhog

  Removed 'mailhog' from sample_splent_spl.
     dropped constraint: mailhog => mail
```

Refused while something depends on the feature.

```
$ splent spl:remove-feature sample_splent_spl mail
  mail cannot be removed: confirmemail, mailhog, reset depend on it.
  Remove those first, or pass --force to drop their constraints along with it.
```

---

## See also

- [spl:add-feature](/cli/spl/add-feature). Add a feature with auto-detected constraints
- [spl:features](/cli/spl/features). List all features in the SPL
- [spl:deps](/cli/spl/deps). Show feature dependencies
