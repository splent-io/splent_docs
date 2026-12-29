---
layout: default
title: "spl:log"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/log
nav_order: 16
---

# spl:log
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:log` shows the [releases of a line](/foundations/line-releases), the newest first, and what each one changed.

```bash
splent spl:log my_spl
```

```
release 1.1.0
Date: 2026-12-29

    + search
    ~ notes v1.5.7 -> v1.5.8

release 1.0.0
Date: 2026-12-20

    First release, 9 features
```

It reads the tags of the line's repository, so it needs no working copy.

---

## The marks
{: #marks }

| Mark | Meaning |
|------|---------|
| `+` | New in the line |
| `-` | No longer in the line |
| `~` | Moved to another version |

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `SPL_NAME` | The line |
| `--oneline` | One line for each release |
