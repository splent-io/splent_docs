---
layout: default
title: audit
parent: Feature catalog
permalink: /catalog/audit
feature: splent_feature_audit
---

# audit
{: .no_toc }

The audit trail of a product: who did what, to what, from where and when. Any feature writes to it through the framework's [`record_event`](/framework/audit-and-reports#the-audit-trail), without importing this feature, and the call does nothing in a product without it. Administrators read it on `/admin/audit`, and a daily purge deletes what is past retention.

- **Package** [`splent-io/splent_feature_audit`](https://git.splent.io/splent-io/splent_feature_audit)
- **Requires** no feature
- **Works with** auth, dataset and identities, whose signals it records
- **In the OpenHubs line** optional, in `plataforma`. `audit => auth`

## What it records already

The flows that announce themselves with a signal are recorded with no change to the feature that sends it.

| Signal | Event |
|--------|-------|
| auth's `user-registered`, `user-deleting`, `user-password-changed`, `user-disabled`, `user-enabled` | `account.created`, `account.deleted`, `account.password_changed`, `account.disabled`, `account.enabled` |
| Flask-Login's `user_logged_in`, `user_logged_out` | `account.signed_in`, `account.signed_out`, unless `AUDIT_SIGN_INS = false` |
| identities' `identity-linked`, `identity-disconnected` | `account.identity_linked`, `account.identity_unlinked` |
| dataset's `dataset-published`, `dataset-withdrawn`, `dataset-deleted` | `dataset.published`, `dataset.withdrawn`, `dataset.deleted` |

auth sends its account signals from the database session before it flushes, so a deletion the database refuses leaves no `account.deleted` behind. Anything else, a failed sign-in or a role changed, is a call to `record_event` in the feature that does it.

## The table

`audit_event` holds one row per event, indexed on the time, the action, the actor and the target. No column points at another table, so an account that is deleted leaves its events behind with an id that names nobody. The rows are append-only: the ORM refuses to change, delete or write one by hand, so neither the admin panel's generic CRUD nor a script can rewrite history. Only the purge touches them.

## Retention

`purge` deletes the events older than `AUDIT_RETENTION_DAYS` and, with `AUDIT_PSEUDONYMIZE_AFTER_DAYS` set, blurs the address of older events to its /24 or /48 network and drops their user agent. It deletes in batches of a thousand, and records itself as `audit.purged`.

```
15 3 * * * docker exec -u splent <product>_web_deploy splent feature:audit purge
```

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `AUDIT_RETENTION_DAYS` | int | `90` | derivation | Days an event is kept. From `1` to `3650`. |
| `AUDIT_PSEUDONYMIZE_AFTER_DAYS` | int | `0` | derivation | Days after which an event's address is blurred. 0: never before it is deleted. From `0` to `3650`. |
| `AUDIT_SIGN_INS` | bool | `true` | derivation | Whether every sign-in and sign-out is an event. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:audit purge` | Delete the events past retention and blur the old addresses. |
