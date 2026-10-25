---
layout: default
title: mail
parent: Feature catalog
permalink: /catalog/mail
feature: splent_feature_mail
---

# mail
{: .no_toc }

Transactional mail over SMTP for every other feature: `MailService`, an outbox that records each mail with its state, attempts and last error, retries in the background through the framework's [task runner](/framework/tasks), mails held until whoever sent them says they can go, and a screen of the mails that failed. Standard library only.

- **Package** [`splent-io/splent_feature_mail`](https://git.splent.io/splent-io/splent_feature_mail)
- **Requires** no feature
- **Works with** settings, whose panel may set the sender
- **In the OpenHubs line** optional, in `plataforma`. reset, confirmemail, mailhog and the email backend and channel of observability require it

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Sending a mail

```python
from splent_framework.services.service_locator import service_proxy

mail = service_proxy("MailService")
mail.send("ada@example.org", "Reset your password", body, html=html_body)
```

`send(to, subject, body, reply_to=None, *, html=None, sensitive=None, hold=None)` returns True when the mail went or is on its way, and False when it could not go. It raises nothing for a transport error, which is logged, recorded and shown on `/admin/mail`. An HTML part carries the same links as the text, or `send` refuses it; `html_from_text(body)` builds one.

## The outbox

Every mail is written to `mail_outbox` before anything is sent, on a connection of its own and committed at once, so it is recorded whatever the caller does next.

| State | Means |
|-------|-------|
| `queued` | Waiting for an attempt |
| `sending` | An attempt is under way, claimed in one `UPDATE` so two never send it both |
| `sent` | The server took it |
| `failed` | Nothing more is tried |
| `held` | Waiting for `release` |

A link in a reset or confirmation mail opens an account, and a copy of the outbox must open nothing, so `sensitive` decides what is kept.

| The mail | Kept | Sent |
|----------|------|------|
| No link, or `sensitive=False` | Whole, retryable | In the background, retried |
| A link, `sensitive` left out | Every link cut to its site, not retryable | Once, at once, by the process that holds it whole |
| `sensitive=True` | No body | As above |

A retryable mail goes to the task `tasks.deliver`, so `TASKS_MODE` decides where it runs. A failure that may pass is tried again after 1, 2, 4, 8 and 16 minutes; a permanent one fails at once. In thread mode a retry waits in the web process and a restart loses it, which the sweep, `splent feature:mail retry`, makes up for. Delivery is at least once.

## Held mails

`send(..., hold="rb2")` keeps a mail whole in the outbox, held under the tag `rb2`, and nothing sends it until `splent feature:mail release --tag rb2` queues its batch. A migration holds the notices a rollback would make false this way, until it can no longer be rolled back. Only a mail whose links carry no secret can wait. Held mails came in 1.6.0.

## TLS

Both TLS ways verify the server's certificate and its name. `MAIL_TLS_VERIFY=false` skips the check only in development with mailhog installed, and the start refuses it anywhere else, and so does `MAIL_USE_TLS` with `MAIL_USE_SSL`, and, in production, a `MAIL_USERNAME` with neither, which would send the password in clear.

## Parameters

Every parameter is the deployment's, in its `.env`, and `MAIL_PASSWORD` a secret.

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `MAIL_HOST` | str | `"localhost"` | deploy | The SMTP server mail goes through. |
| `MAIL_PORT` | int | `1025` | deploy | Its port: 587 with STARTTLS, 465 with TLS from the start. From `1` to `65535`. |
| `MAIL_USE_TLS` | bool | `false` | deploy | STARTTLS on a plain connection, with the server's certificate checked. |
| `MAIL_USE_SSL` | bool | `false` | deploy | TLS from the first byte, with the server's certificate checked. Not with MAIL_USE_TLS. |
| `MAIL_TLS_VERIFY` | bool | `true` | deploy | Whether the server's certificate and name are checked. Off only in development with MailHog. |
| `MAIL_USERNAME` | str | `""` | deploy | The account the app signs in to the server with. Empty sends without signing in. |
| `MAIL_PASSWORD` | secret | `""` | deploy | The password of MAIL_USERNAME on the server. |
| `MAIL_FROM` | str | `"no-reply@localhost"` | deploy | The address a recipient sees and may reply to. Matches `.+@.+`. |
| `MAIL_TIMEOUT` | int | `10` | deploy | Seconds each exchange with the server may take. From `1` to `300`. |
| `MAIL_OUTBOX_KEEP_DAYS` | int | `30` | deploy | Days a mail sent or given up on stays in the outbox. At least `1`. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:mail purge` | Delete the mails sent or given up on long ago. |
| `splent feature:mail release [OPTIONS]` | Send the mails held under a tag. |
| `splent feature:mail retry [OPTIONS]` | Send the mails still waiting whose retries were lost. |
| `splent feature:mail test EMAIL` | Send a test mail to EMAIL now, and say what the server answered. |

`retry` and `purge` do not run by themselves.

```
*/15 * * * * docker exec -u splent <product>_web_deploy splent feature:mail retry
20 4 * * *   docker exec -u splent <product>_web_deploy splent feature:mail purge
```
