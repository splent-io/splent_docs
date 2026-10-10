---
layout: default
title: "spl:publish"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/publish
nav_order: 11
---

# spl:publish
{: .no_toc }

Publish the local UVL model of an SPL **through the marketplace**, and
record the DOI it reports.

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent spl:publish <spl_name> [--registry URL] [--dry-run]
```

Requires **detached mode**. The model belongs to the workspace, not to a
product.

---

## Options

| Option | Description |
|--------|-------------|
| `--registry URL` | Marketplace to publish to. Defaults to `SPLENT_MARKETPLACE_URL`, then `https://marketplace.splent.io`. |
| `--dry-run` | Show what would be done without touching the network or `metadata.toml`. |

---

## You do not need a UVLHub key

```
developer --(splent CLI, bearer token)--> MARKETPLACE --(one key)--> UVLHub
```

You authenticate to the marketplace with the token
[`splent login`](/cli/marketplace/login) stored, send the `.uvl`, and get
back the DOI the marketplace recorded. **The marketplace holds one UVLHub
key for everybody.** You never hold one and never need to know UVLHub is
on the other side.

This command used to talk to UVLHub directly and asked every developer for
their own `UVLHUB_API_KEY` with the `write_dataset` scope. That is gone.
If you have that variable set from an older workspace, nothing reads it
any more.

Downloading is unaffected and still needs no account at all.
[`spl:fetch`](/cli/spl/fetch) reads a published model straight from UVLHub
by DOI, and `UVLHUB_URL` still points those reads at another instance.

---

## What happens on the other side

Everything that used to happen locally now happens on the server, on its
key. The command finds the local model, sends it, and reports what came
back.

| The marketplace sees | What it does |
|----------------------|--------------|
| A line it has never seen | Creates a new dataset and mints a DOI |
| A line it knows | Publishes a new version of the DOI it already holds |
| Bytes it has already published | Answers with that DOI instead of minting a second one, reported as `idempotent` |

It also verifies the published file byte for byte against what was sent,
and reports the outcome as `match`, `mismatch`, `pending`, `unknown` or
`imported`. The command prints that verdict in plain words on a `Checked`
line.

Only one release of a line is minted at a time. Each version is minted on
top of the one before it, so a second model sent while the first is still
being minted is refused until the first one settles.

---

## Waiting for the DOI

Minting a DOI is UVLHub waiting on Zenodo, and a new version is six Zenodo
calls in a row. On a slow day that takes minutes, longer than any HTTP
request should be kept open. So the command asks the marketplace to answer
as soon as the release is reserved (`Prefer: respond-async`), and then asks
how it is going every five seconds until it settles.

```
  Release 3 accepted. Minting its DOI, which usually takes a minute or two.
  Still minting (30s).
  Still minting (1m 00s).
```

| The release | What the command does |
|-------------|-----------------------|
| Is published | Prints the DOI and records it, as below |
| Is refused | Says nothing was minted, prints the reason and exits with code 1 |
| Is still being minted after 20 minutes | Stops waiting and exits with code 1. The marketplace carries on with it |
| Lost track of its mint and stays so for 5 minutes | Stops waiting and exits with code 1. The marketplace keeps looking for the DOI |

Nothing local is written until the release is published, so stopping early
loses nothing. That includes Ctrl+C, which exits with code 130.

**Running the same command again is always safe.** The marketplace never
mints two DOIs for the same bytes. A model it already published is answered
with its DOI. A model still being minted is refused until it settles. A
model whose mint lost track is looked for first, and answered with its DOI
once it is found.

A marketplace that predates this ignores the header and answers when the
DOI exists, and the command handles both answers the same way.

### When a mint loses track

If UVLHub does not answer the call that mints the DOI, or the marketplace
restarts in the middle of it, nobody knows whether a DOI exists. The
marketplace does not guess and does not send the model again. It looks.

It walks the versions of the line's dataset on UVLHub, downloads every DOI
it has not recorded yet, and settles the release as published only when
the bytes UVLHub serves hash to the bytes you sent. A matching name, date
or version number is not enough. It looks again each time somebody asks
about the release, at most once a minute, and each time the same model is
sent again. An administrator can ask for every such release at once with
`splent feature:spl_registry reconcile`.

---

## Where the model is read from

It looks in one of two places.

1. The working copy, `splent_spl_<name>/<spl>.uvl`. This is what you edit,
   so this is what gets published. While a working copy exists it is the
   only place looked at, and the cache is never published. The cache may
   hold an older model, and publishing it would record the new DOI in the
   working copy for bytes that are not in it.
2. The cache, `.splent_cache/spls/<spl>@<version or DOI>/<spl>.uvl` (plain
   `<spl>/` when the pin records neither), only when there is no working
   copy. Republishing something you only ever consumed is unusual but not
   wrong, and it is what lets a machine that never authored the model push
   a fix.

When neither exists the command lists every path it looked in and stops.

A working copy whose model has another name is refused before any network
call, `--dry-run` included, and the command exits with code 1.

```
  No cms_spl.uvl in the working copy /workspace/splent_spl_cms.
     Found cms.uvl.
     Rename the model to cms_spl.uvl to publish it. While a working copy exists it is what gets published, never the cache.
```

A working copy with no `*.uvl` at all gets the same first line, followed
by this one.

```
     Put the model there as cms_spl.uvl. While a working copy exists the cache is never published.
```

Only `spl:publish` requires the file to be named exactly `<spl>.uvl`. The
resolution every other `spl:*` command and product derivation use accepts
any `*.uvl` in the working copy, so a model kept under the name UVLHub
knows it by resolves fine everywhere else and must be renamed to publish.

---

## What it writes locally

Only the working copy's `metadata.toml`, only under `[spl.uvl]`, and only
when the marketplace reports the name of the file it stored. When the
answer carries no file name, nothing local is written.

- `doi` and `file`, `file` being the name the server reports, which
  is not always the local one.
- `concept_doi` and `version` when the marketplace reports them. Empty
  values are skipped rather than written blank, so a server that says
  nothing about the concept DOI never erases one already recorded.

A working copy without a `metadata.toml` gets one created, holding the
name, `doi`, `concept_doi`, `version` and `file`.

The edit is text level, so comments and formatting survive. It is backed
by a `.bak` copy, written atomically, then re-parsed to confirm the values
landed. On any failure the original file is restored, so `metadata.toml`
is never left half written.

The DOI is minted by then, so a failure to record it never hides it. The
command prints what to record by hand and still exits with code 0.

```
  The DOI could not be recorded in /workspace/splent_spl_cms/metadata.toml (<reason>).
     Record it by hand under [spl.uvl] in that file.
       doi = "10.5281/zenodo.21610307"
       file = "cms_spl.uvl"
       concept_doi = "10.5281/zenodo.21610306"
       version = "v3"
```

The `concept_doi` and `version` lines appear only when the marketplace
reported them.

The cache is never written to. A DOI recorded there would be lost the
moment the cache is cleared.

If there is no working copy, nothing local records the DOI, and the
command says so whenever the marketplace reported a file name. Products
that derive from the line need it in their own `pyproject.toml` under
`[tool.splent.spl_model]`.

---

## Publishing does not move any product

A new DOI is minted, and every product carries on deriving from the
version it pins. The command finishes by naming them.

```
  Products pinning this model, none of them updated here:
    innosoft_app  v2
    diversolab_app  v2
  Move one forward with: splent product:select <product> && splent spl:pin cms_spl
```

That is the difference between a DOI that was minted and a DOI that is in
use. See [`spl:pin`](/cli/spl/pin) and
[`spl:outdated`](/cli/spl/outdated).

---

## The marketplace index is asked to catch up

The last step asks the forge to run the index build workflow
(`build-index.yml` in `splent-io/splent_index` on git.splent.io, overridable
with `SPLENT_INDEX_REPO`, `SPLENT_INDEX_WORKFLOW` and `SPLENT_INDEX_REF`),
so the new model shows in the marketplace within minutes instead of at the
next scheduled build. It needs `SPLENT_FORGE_TOKEN` (or the legacy
`GITHUB_TOKEN`) with write access to the index repository. It is best
effort. Without a token, or when the forge refuses, a yellow `index` line
says the index will catch up on its own schedule, and the publication
still succeeds.

---

## Example

```
splent spl:publish cms_spl

  Publishing cms_spl to https://marketplace.splent.io

  Release 3 accepted. Minting its DOI, which usually takes a minute or two.
  Still minting (30s).
  DOI         10.5281/zenodo.21610307
  Concept DOI 10.5281/zenodo.21610306
  Version     v3
  File        cms_spl.uvl
  Checked     the published file matches the model that was sent
  Recorded    /workspace/splent_spl_cms/metadata.toml

  'cms_spl' published (DOI 10.5281/zenodo.21610307).
```

Use `--dry-run` first to see the model it picked, the registry it resolved
and whether you are logged in. It touches neither the network nor
`metadata.toml`.

---

## When it refuses

| Situation | What happens |
|-----------|--------------|
| No local model | Every candidate path is listed, plus how to create or fetch one |
| Not logged in | Refuses before sending anything and points at `splent login` |
| Token expired or revoked | Reported, and the stored credential is dropped so the next run says "not logged in". A token from `SPLENT_MARKETPLACE_TOKEN` is reported instead, since the CLI does not manage it |
| Publishing switched off on that marketplace | Reported apart from a server error. Nothing is broken and retrying will not help |
| Another release of the line still being minted | Refused until that one settles |
| Published but no DOI reported | Treated as a failure, because nothing usable came back |
| Upload sent but no answer within 60 seconds | Not reported as unreachable, because the release may have completed. See below |

A marketplace that answers as soon as the release is reserved answers in
well under a second, so this is rare. When the upload was sent but no
answer came back within 60 seconds, the command does not say it could not
reach the marketplace. It reached it, and the release may well have
completed. Publishing the same model again is safe, for the reasons in
[Waiting for the DOI](#waiting-for-the-doi).

```
  Unexpected marketplace error (no status).
  The upload of cms_spl was sent to the marketplace at https://marketplace.splent.io but no answer came back within 60 seconds. The release may have completed. Publishing the same model again is safe. The marketplace answers it with the DOI it minted and never mints a second one.
  Retry the command, and report it if it happens again.
```

---

## See also

- [`login`](/cli/marketplace/login). Required before publishing
- [`spl:fetch`](/cli/spl/fetch). The reverse direction, by DOI, no account
- [`spl:pin`](/cli/spl/pin). Move a product onto the new model
- [`spl:outdated`](/cli/spl/outdated). Which products fell behind
