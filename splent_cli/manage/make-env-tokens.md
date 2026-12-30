---
layout: default
title: make env-tokens
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/env-tokens
nav_order: 12
---

# make env-tokens
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`make env-tokens` copies to the workspace `.env` the sessions that `gh` and `glab` have open on your machine. With it you create no token by hand for github.com or gitlab.com.

```bash
make env-tokens
```

```
🔑 SPLENT tokens

  [✔] github.com takes the session you have open as alice (GITHUB_TOKEN)
  • gitlab.com has no session of glab open. Open one with: glab auth login
      Check them in the CLI with: splent check:forge
```

Run it on your machine, not in the CLI container, which cannot see those sessions. A token already in `.env` is kept, and none is printed.

---

## When you need it

You need no token to use public features, products and lines. You need the one of a host to release there, to fork from the CLI, or to read private repositories.

{: .warning }
> The token stays in `.env`, which git ignores. When you close the session with `gh auth logout`, take it out of `.env` too.

[env:tokens](/cli/env/tokens) has the hosts without such a tool.
