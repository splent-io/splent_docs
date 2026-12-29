---
layout: default
title: "spl:diff"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/diff
nav_order: 17
---

# spl:diff
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:diff` shows what changes between two [releases of a line](/foundations/line-releases), with the ones in between added up. Read it before you move a product several releases ahead.

```bash
splent spl:diff my_spl 1.0.0 1.2.0
```

```
my_spl 1.0.0..1.2.0
+ search
~ notes v1.5.7 -> v1.5.8
~ reports v0.5.0 -> v0.6.1
```

It reads the tags of the line's repository, so it needs no working copy.

---

## Options

| Argument | Description |
|----------|-------------|
| `SPL_NAME` | The line |
| `OLD` | The release to start from |
| `NEW` | The release to go to. The newest one without it |

The marks are the ones of [`spl:log`](/cli/spl/log#marks).
