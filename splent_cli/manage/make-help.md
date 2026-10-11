---
layout: default
title: make help
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/help
nav_order: 11
---

# make help
{: .no_toc }

Lists every Make target with a one-line description. It is the default goal, so a bare `make` prints the same list. The list comes from the `## ` comment next to each target in the Makefiles, so a documented target shows up by itself.

---

## Example

```
make help
```

```
SPLENT CLI — host-side Make targets

  cli            Enter the CLI container (full pre-flight; day-to-day shortcut)
  cli-enter      Enter the running CLI container (quiet pre-flight)
  docker-up      Ensure .env, then start the CLI container (host pre-flight)
  env-check      Validate ../.env (duplicate/overlapping/malformed keys, paths, app)
  env-prepare    Ensure ../.env exists and is correct (create from template + repair)
  fix-app        Clear a dangling SPLENT_APP in ../.env (back to detached mode)
  fix-env        Repair workdir + app, then re-validate ../.env
  fix-workdir    Repair SPLENT_HOST_PROJECT_DIR / WORKING_DIR in ../.env
  help           Show this help (list of make targets)
  preflight      Run host pre-flight checks only (no container)
  setup          Full setup: ensure+validate .env, start Docker, enter CLI
  setup-rebuild  Tear down, rebuild images from scratch, re-enter (DESTRUCTIVE — asks first)
```
