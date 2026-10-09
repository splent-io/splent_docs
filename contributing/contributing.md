---
layout: default
title: Contributing
has_children: true
permalink: /contributing
nav_order: 10
---

# Contributing

Guides for developers working on the SPLENT ecosystem itself. They cover
how to test the CLI and the framework, and what to run before a release.

## Submitting a change

Every SPLENT repository lives in the `splent-io` organisation on
[git.splent.io](https://git.splent.io/splent-io). To propose a change,
work on a branch and open a pull request there.

Before you open it, run the repository's tests and lint the code with
Ruff. The CLI pins `ruff==0.11.8` in its `dev` extra. Use that version,
because the formatter's output can change between Ruff releases. Run
`ruff check` and `ruff format --check` from the repository root. The
release pipeline runs the same two checks before the tests, and stops
when any of them fails.
