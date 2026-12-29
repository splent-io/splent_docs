---
layout: default
title: Before a release
parent: Contributing
permalink: /contributing/before-a-release
nav_order: 4
---

# Before a release
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Before you release the CLI or the framework, run Getting Started and the tutorials end to end, in a new workspace. The runner takes the commands, files and expected output from the pages themselves.

```bash
cd splent_docs
python3 e2e/run.py --cli ../splent_cli --framework ../splent_framework
```

It covers Getting Started and Tutorials 1 to 7, reports each section as passed, failed or skipped, keeps a full log, and exits 1 if any failed. A full run takes about 12 minutes with Docker's cache warm.

{: .warning }
> Stop your own `my_first_app` first, since only one workspace can use the tutorials' container names at a time. The runner refuses otherwise and names what is in the way. `--clean-conflicts` removes those containers and their volumes, with their data, so use it only on a workspace you can throw away.

---

## Running it before a release
{: #running-it }

1. Commit what you are about to release. A local clone is tested at its HEAD. Without `--cli` and `--framework`, the run tests `main` of the forge.
2. Add `--with-claude` when the Claude Code plugin changed. It runs Tutorial 8, which calls Claude and costs tokens. `--claude-plugin ../splent_claude` tests your local checkout.
3. When a section fails, fix the code, or the page if the code is right. Run that section again with `--root <run dir> --from <section>`, and release only on a clean pass.
4. After the release, update the version lines of Getting Started. The run notes when they are older than the versions under test.

---

## Options
{: #options }

| Option | Does |
|--------|------|
| `--cli`, `--framework` | What to test, a local clone or a forge ref |
| `--root <dir>` | Where the run lives. Default `~/Escritorio/splent_e2e_<date>_<time>`. Each run needs a new one |
| `--from <section>`, `--to <section>` | The first and last section to run |
| `--from-step <id>` | With `--from`, start inside the section |
| `--with-claude`, `--claude-plugin <dir>` | Run Tutorial 8, with a local plugin checkout |
| `--keep` | Leave the environment up at the end |
| `--keep-going` | Carry on after a failed section |
| `--clean-conflicts` | Remove the containers and volumes in the way |

How pages are marked for the runner, and how output is compared, is in `e2e/README.md` in the docs repository.
