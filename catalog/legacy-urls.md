---
layout: default
title: legacy_urls
parent: Feature catalog
permalink: /catalog/legacy-urls
feature: splent_feature_legacy_urls
---

# legacy_urls
{: .no_toc }

The addresses a hub used to answer, kept answering. A hub that moves, renames a route or takes a page down leaves its old addresses in citations, bookmarks, mails and other sites. This feature keeps one row per address with what it answers now: a permanent redirect, 301 or 308, or 410, gone.

- **Package** [`splent-io/splent_feature_legacy_urls`](https://git.splent.io/splent-io/splent_feature_legacy_urls)
- **Requires** no feature. Its screen reads the signed-in administrator from auth
- **In the OpenHubs line** optional, in `repositorio`. `legacy_urls => auth`

## What an old address answers

A row answers only an address nothing else answers. The lookup runs on a response that is a 404, whoever made it, so a route of the hub always wins over a row and an address the hub answers is never looked up. It runs in an `after_request` of the app, one indexed query on a 404 and nothing on any other response.

| Status | Answers |
|--------|---------|
| `301`, `308` | A redirect to the row's target, a path of the hub or an http(s) address. 308 keeps the method and the body. The query string goes along when the target has none |
| `410` | The product's `410.html`, else a theme's `errors/410.html`, else this feature's page in the public shell, and JSON to a client that asks for it |

The path is compared as a route reads it, percent-decoded and without the query string, byte for byte, with or without its last `/`. A row whose target is the very address asked for answers nothing.

## Importing

```bash
splent feature:legacy_urls import addresses.csv
splent feature:legacy_urls import addresses.json --dry-run
```

A CSV starts with `path,target,status,ref`, and a JSON file is a list of objects with those keys. Every row is checked before any is written, so one refused row means nothing changes: a path that does not start with one `/` or holds a query string, a status other than 301, 308 or 410, a redirect without a valid target, a path named twice, or a target that leads back to it through the other redirects. `LegacyUrlService().import_rows(rows)` does the same in code.

`/admin/legacy-urls`, in the Administration section of the menu, lists the rows, read only.

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:legacy_urls import SOURCE [OPTIONS]` | Import the old addresses of a file: path, target, status and ref. |
