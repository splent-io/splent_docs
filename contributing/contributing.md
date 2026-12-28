---
layout: default
title: Contributing
has_children: true
permalink: /contributing
nav_order: 10
---

# Contributing

These guides are for developers working on SPLENT itself. They cover how to test the CLI and the framework, and what to run before a release.

## Submitting a change

Every SPLENT repository lives in the `splent-io` organisation on [git.splent.io](https://git.splent.io/splent-io). Work on a branch and open a pull request there.

[github.com/splent-io](https://github.com/splent-io) holds read-only copies of the public repositories. They are updated from git.splent.io automatically, so a change made on GitHub is overwritten.

Before you open it, run the repository's tests and lint with Ruff.

```bash
ruff check
ruff format --check
```

Use the Ruff the CLI pins in its `dev` extra, `ruff==0.11.8`, since the formatter's output changes between releases. The release pipeline runs the same two checks before the tests, and stops when either fails.
