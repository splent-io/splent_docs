---
layout: default
title: "spl:blame"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/blame
nav_order: 18
---

# spl:blame
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:blame` says which [release of a line](/foundations/line-releases) brought each feature to the version it has. When something broke, look here first.

```bash
splent spl:blame my_spl
```

```
1.2.0  2026-12-29  notes    v1.5.8
1.0.0  2026-12-20  profile  v1.5.1
1.2.0  2026-12-29  reports  v0.6.1
```

It reads the tags of the line's repository, so it needs no working copy.

---

## From the feature to the cause
{: #cause }

`reports` fails since you moved to 1.2.0. Ask which release brought it, and what else came with it.

```bash
splent spl:blame my_spl reports
splent spl:diff my_spl 1.1.0 1.2.0
```

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `SPL_NAME` | The line |
| `FEATURE` | Only this feature, by its name in the model |
| `--at VERSION` | Look from this release back, instead of from the newest |
