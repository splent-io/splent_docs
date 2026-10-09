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
| `--force` | Remove the feature even when other constraints still need it, dropping those constraints too. It never removes a feature that has child features. |

---

## How it works

The counterpart of [`spl:add-feature`](/cli/spl/add-feature). Editing the
`.uvl` by hand is how a model and its constraints drift apart. The
declaration is easy to find, the constraints naming it are further down.

1. Resolves the model like every `spl:*` command. Working copy, then cache,
   then UVLHub.
2. Looks the feature up by short name or package. When it is not declared,
   the command lists the features that are and exits non zero.
3. Refuses while another constraint still needs it. That covers any
   constraint naming the feature other than its own requirements, for
   example `a => <feature>` or `a => b & <feature>`, because the model
   would no longer describe the same configurations. `--force` removes it
   anyway and drops those constraints. A feature with child features is
   always refused, `--force` included, until its children are removed,
   since dropping only its line would hang them from the sibling above.
4. Removes the declaration and every constraint that names the feature,
   simple or compound. The `constraints` header is removed only when
   nothing but blank lines and comments is left under it, and so is any
   `optional`, `mandatory`, `alternative` or `or` group left with nothing
   under it, since UVL rejects both.
5. Writes to the working copy, never to the cache. A model that so far
   only exists in the cache is first copied to `splent_spl_<name>/`, as
   [`spl:add-feature`](/cli/spl/add-feature#how-it-works) does.
6. Keeps the previous model as `<file>.uvl.bak`, writes atomically and
   re-reads the result with the declaration pattern `spl:add-feature`
   uses. When flamapy is installed the model is also parsed with the same
   UVL parser product derivation uses. If the feature is still
   there or the file no longer parses, the original is restored and the
   command exits non zero.

Unlike `spl:add-feature`, nothing is asked. Once the checks pass the
removal happens. The refusals in step 3 are the only guards.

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

A compound constraint that names the feature refuses the same way. In a
model `my_spl` that declares `notes => auth & profile`, removing `profile`
gives this.

```
$ splent spl:remove-feature my_spl profile
  profile cannot be removed: it is named in this constraint.
     notes => auth & profile
  Remove those first, or pass --force to drop their constraints along with it.
```

When simple dependents exist as well, they come first and the second line
reads `  <feature> is also named in these constraints.` (or `this
constraint` when there is one).

A feature with child features is refused even with `--force`. In a model
`my_spl` where `editions` is declared under `events`, removing `events`
gives this.

```
$ splent spl:remove-feature my_spl events
  events cannot be removed: it has child features (editions).
  Remove those first.
```

---

## See also

- [spl:add-feature](/cli/spl/add-feature). Add a feature with auto-detected constraints
- [spl:features](/cli/spl/features). List all features in the SPL
- [spl:deps](/cli/spl/deps). Show feature dependencies
