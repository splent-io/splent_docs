---
layout: default
title: feature:sync-template
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/sync-template
nav_order: 8
---

# feature:sync-template
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:sync-template` updates the scaffold files SPLENT owns in a feature to the current templates. Run it when [`feature:drift`](/cli/feature/drift) reports a difference, usually after a CLI upgrade.

```bash
splent feature:sync-template notes
```

```
  Files to update (1):

    MANIFEST.in  (3 line(s) changed)

  Proceed with update? [y/N]: y

  ✔  MANIFEST.in

  Done.
```

| Feature | Files SPLENT owns |
|---------|-------------------|
| With `frontend/` | `.gitignore`, `MANIFEST.in`, `frontend/.npmrc` |
| Without `frontend/` | `.gitignore`, `MANIFEST.in`, `src/<namespace>/<feature>/assets/js/webpack.config.js` |

Of these, only a file that exists and differs is rewritten. The rules you added to `MANIFEST.in` and `.gitignore` are kept, at the end of the file. Your sources, templates, `scripts.js` and `pyproject.toml` are never touched. For the contract, use [`feature:contract`](/cli/feature/contract).

---

## The CI of a feature
{: #ci }

```bash
splent feature:sync-template notes --ci
```

It writes the file that runs the feature's tests on every push to its main branch and every pull request, for the host the feature lives on. Commit it with the feature.

| Host | File |
|------|------|
| Forgejo | `.forgejo/workflows/splent-feature.yml` |
| GitHub | `.github/workflows/splent-feature.yml` |
| GitLab | `.gitlab/ci/splent.yml`, and a `.gitlab-ci.yml` that includes it when there is none |

The job runs Ruff and then [`feature:test --neutral`](/cli/feature/test#the-neutral-app), so it needs no product and no secrets. It starts MariaDB and the servers of the feature's own `docker/docker-compose.dev.yml` that SPLENT knows (Redis, Elasticsearch and MailHog). Declare any other in the feature's `pyproject.toml`.

```toml
[tool.splent.ci.services.notes_broker]
image = "rabbitmq:4"
```

Once you edit the file, `feature:sync-template` leaves it alone, and only `--ci` writes it again.

[`feature:create`](/cli/feature/create) writes it too, for your default host. A fork on another host brings the file of the original, which your host does not read, so run `--ci` once in your fork.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_IDENTIFIER` | A short name (`notes`), a package name (`splent_feature_notes`), or either under a namespace (`splent-io/notes`). The editable copy at the workspace root, or an unversioned copy in `.splent_cache` |
| `--ci` | Only the CI file, over your own changes too |
| `--dry-run` | Show what would change and write nothing |
| `--yes` | Skip the confirmation prompt |

Each of these exits 1.

| Message | What to do |
|---------|------------|
| `<name>@<version> is a pinned snapshot in .splent_cache, which is never modified.` | Run `feature:unlock <name>`, then sync the editable copy |
| `Feature '<name>' not found at the workspace root or in .splent_cache.` | Check the name |
| `Refusing to write to <path>: it is not an editable feature copy ...` | The copy resolves elsewhere, such as a link into a snapshot. Unlock the feature |
| `Could not write <file>: <reason>` | Fix the file's permissions and run again |

It needs no product. For products, use [`product:sync-template`](/cli/product/sync-template).
