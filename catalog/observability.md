---
layout: default
title: observability
parent: Feature catalog
permalink: /catalog/observability
feature: splent_feature_observability
---

# observability
{: .no_toc }

Where the errors of a product go, and who is told when something breaks. The error backend and the alert channels are parameters, so each product of a line chooses its own: uvlhub sends its errors to a self-hosted GlitchTip and its alerts by email and to a Matrix room. It is what the framework's [`report_degraded`](/framework/audit-and-reports#degraded-services) and [readiness listeners](/framework/audit-and-reports#readiness-listeners) hand their reports to.

- **Package** [`splent-io/splent_feature_observability`](https://git.splent.io/splent-io/splent_feature_observability)
- **Requires** no feature. The email backend and channel send through mail
- **In the OpenHubs line** optional, in `plataforma`, with the [parameter nodes](/catalog/openhubs#parameter-nodes) of its backend and channels. `errors_email => mail`, `alerts_email => mail`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Errors

Every backend gets the same errors: an exception no handler caught in a request, every line logged at ERROR or above, and what a feature reports with `report_degraded`, as a warning.

| `OBSERVABILITY_BACKEND` | Where they go |
|-------------------------|---------------|
| `glitchtip`, `sentry` | The Sentry SDK, which GlitchTip speaks, at `OBSERVABILITY_DSN`, with the environment, the release, the request id and the id of the account signed in. Needs `sentry-sdk[flask]`, a dependency of the feature |
| `email` | One mail per kind of error to `OBSERVABILITY_EMAIL_TO`, through mail's outbox, at most once per `OBSERVABILITY_ALERT_DEDUP_MINUTES`, with the traceback |
| `none` | The log only |

A report leaves the site, so it carries what finds the bug and nothing that opens an account or says who a user is: no cookies, body or query string, no header but a few harmless ones, no IP or email address, no local variables, and a path segment or word that looks like a token becomes `[token]`. `error_reference()`, in every template, is the id the backend gave the error being shown, else the request id, for a product's `500.html` to quote.

## Alerts

| `OBSERVABILITY_ALERT_ON` | When |
|--------------------------|------|
| `errors` | An exception no handler caught in a request, once per kind of error per window |
| `readiness` | A check of `/readyz` that has failed for `OBSERVABILITY_READINESS_GRACE_SECONDS`, again once per window while it fails, and once more when it passes |
| `degraded` | What a feature reports with `report_degraded`, once per window per feature and message |

They go to the channels `OBSERVABILITY_ALERT_CHANNELS` names: `email` through mail, `matrix` to a room as a bot account, `telegram` to a chat as a bot. The processes of a container agree on what was alerted through small files in `OBSERVABILITY_STATE_DIR`, so the workers of a gunicorn send one copy. Alerts never go from the request: a thread of the process sends them, so a slow homeserver delays no page. The readiness alerts come from the probes, so a product needs a healthcheck that asks `/readyz`.

## At start

A DSN that is not one and a Matrix alias in place of a room id are refused anywhere. A backend or a channel the product chose without what it needs (glitchtip without a DSN, matrix without a token) stops the start in production, since errors would go nowhere while the site looks watched, and is a warning elsewhere. The backend and the channels are the product's, in its `[tool.splent.config]`; the credentials, room and chat are secrets of the deployment's `.env`.

```toml
[tool.splent.config]
OBSERVABILITY_BACKEND = "glitchtip"
OBSERVABILITY_ALERT_CHANNELS = ["email", "matrix"]
```

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `OBSERVABILITY_BACKEND` | enum | `"none"` | derivation | Where the errors go. One of `glitchtip`, `sentry`, `email`, `none`. A node of the feature model (`uvl`). |
| `OBSERVABILITY_DSN` | secret | `""` | deploy | The DSN of the GlitchTip or Sentry project. |
| `OBSERVABILITY_ENVIRONMENT` | str | `""` | deploy | The environment the reports are filed under. Empty: the app's profile. Matches `[A-Za-z0-9_.-]{1,64}`. |
| `OBSERVABILITY_RELEASE` | str | `""` | deploy | The release the reports are filed under. Empty: &lt;product&gt;@&lt;version&gt;. Matches `[^\s/]{1,200}`. |
| `OBSERVABILITY_SAMPLE_RATE` | float | `1.0` | deploy | The share of errors sent. From `0` to `1`. |
| `OBSERVABILITY_TRACES_SAMPLE_RATE` | float | `0.0` | deploy | The share of requests traced. From `0` to `1`. |
| `OBSERVABILITY_ALERT_CHANNELS` | list | `[]` | derivation | Who is told when something breaks. Items among `email`, `matrix`, `telegram`. A node of the feature model (`uvl`). |
| `OBSERVABILITY_ALERT_ON` | list | `["errors", "readiness", "degraded"]` | derivation | What is alerted on. Items among `errors`, `readiness`, `degraded`. |
| `OBSERVABILITY_ALERT_DEDUP_MINUTES` | int | `60` | deploy | Minutes the same alert is not sent again. From `1` to `10080`. |
| `OBSERVABILITY_READINESS_GRACE_SECONDS` | int | `60` | deploy | Seconds a readiness check fails before it is alerted on. From `0` to `3600`. |
| `OBSERVABILITY_EMAIL_TO` | list | `[]` | deploy | The addresses of the email backend and channel. Matches `[^@\s]+@[^@\s]+`. |
| `OBSERVABILITY_MATRIX_HOMESERVER` | url | `""` | deploy | The Matrix homeserver, https://matrix.example.org. |
| `OBSERVABILITY_MATRIX_ROOM_ID` | secret | `""` | deploy | The room the alerts go to, !id:server. |
| `OBSERVABILITY_MATRIX_TOKEN` | secret | `""` | deploy | The access token of the account that posts the alerts. |
| `OBSERVABILITY_TELEGRAM_BOT_TOKEN` | secret | `""` | deploy | The token of the bot that posts the alerts. |
| `OBSERVABILITY_TELEGRAM_CHAT_ID` | secret | `""` | deploy | The chat the alerts go to. |
| `OBSERVABILITY_HTTP_TIMEOUT` | int | `5` | deploy | Seconds a Matrix or Telegram request may take. From `1` to `60`. |
| `OBSERVABILITY_STATE_DIR` | str | `""` | deploy | Where the processes agree on what was alerted. Empty: the temporary directory. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:observability status` | Where the errors go and who the alerts reach. |
| `splent feature:observability test` | Send a test alert to every channel and a test error to the backend. |

`test` exits 1 when a channel did not take the alert, so a deployment checks its settings before it needs them. Run it in the web container after a deploy.

## See also

- [Audit and reports](/framework/audit-and-reports), the framework's side.
- [audit](/catalog/audit), the trail of what accounts did.
