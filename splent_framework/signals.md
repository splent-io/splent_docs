---
layout: default
title: Signals
parent: SPLENT Framework
permalink: /framework/signals
nav_order: 8
---

# Signals
{: .no_toc }

A signal lets a feature announce that something happened and lets other features react, without either one importing the other. Signals are [blinker](https://blinker.readthedocs.io/) signals kept in one registry, so [`product:signals`](/cli/product/signals) can show who emits what and who listens.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 290" role="img" aria-labelledby="sg-fig-title">
  <title id="sg-fig-title">A producer sends a signal and every listener answers</title>
  <defs>
    <marker id="sg-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRODUCER</text>
  <text x="280" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">REGISTRY</text>
  <text x="540" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">LISTENERS</text>

  <rect x="20" y="34" width="220" height="110" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">comments</text>
  <text x="36" y="82" font-size="11" fill="var(--fg-muted)">signals.py</text>
  <text x="36" y="98" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">define_signal(...)</text>
  <text x="36" y="118" font-size="11" fill="var(--fg-muted)">routes.py</text>
  <text x="36" y="134" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">comment_submitting.send()</text>

  <line x1="242" y1="89" x2="276" y2="89" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sg-arrow)"/>

  <rect x="280" y="34" width="200" height="110" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="296" y="58" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">comment-submitting</text>
  <text x="296" y="84" font-size="11" fill="var(--fg-muted)">provided by comments</text>
  <text x="296" y="102" font-size="11" fill="var(--fg-muted)">listeners recorded</text>
  <text x="296" y="128" font-size="11" fill="var(--fg)">a blinker NamedSignal</text>

  <line x1="482" y1="70" x2="536" y2="60" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sg-arrow)"/>
  <line x1="482" y1="108" x2="536" y2="118" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sg-arrow)"/>

  <rect x="540" y="34" width="200" height="50" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="556" y="55" font-size="12.5" font-weight="600" fill="var(--fg-strong)">captcha</text>
  <text x="556" y="73" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">@connect_signal(...)</text>
  <rect x="540" y="94" width="200" height="50" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="556" y="115" font-size="12.5" font-weight="600" fill="var(--fg-strong)">a feature of yours</text>
  <text x="556" y="133" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">@connect_signal(...)</text>

  <path d="M 640 146 V 168 H 130 V 150" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#sg-arrow)"/>
  <text x="385" y="188" text-anchor="middle" font-size="12" fill="var(--fg)">each listener's answer comes back, and a False vetoes the comment</text>

  <rect x="20" y="206" width="720" height="66" rx="10" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="3 6"/>
  <text x="36" y="232" font-size="12" fill="var(--fg)">A listener that loads before its producer waits in a pending list, and define_signal attaches it.</text>
  <text x="36" y="254" font-size="12" fill="var(--fg)">Without the producer installed, the listener never fires and nothing fails.</text>
</svg>
<figcaption>Neither side imports the other. The registry knows the provider and the listeners of each signal, which is what <code>product:signals</code> prints.</figcaption>
</figure>

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Why signals

When a user registers, a profile feature may need to create a `UserProfile`. Called directly, auth would import profile.

| Auth calls profile directly | Auth sends `user-registered` |
|-----------------------------|------------------------------|
| Without profile in the product, auth fails on import | Without profile, the signal fires and nobody listens |
| Each new reaction (billing, a welcome mail) means editing auth | A new reaction is one more `@connect_signal` in its own feature |
| The coupling hides inside service methods | `product:signals` lists who emits and who listens |

`splent_feature_profile` and `splent_feature_billing` are illustrative here. `user-registered` is real, auth defines and sends it.

```python
# splent_feature_auth/signals.py. Auth defines the signal
from splent_framework.signals.signal_utils import define_signal

user_registered = define_signal("user-registered", "splent_feature_auth")
```

```python
# splent_feature_auth/services.py. Auth emits it
from splent_io.splent_feature_auth.signals import user_registered

class AuthenticationService:
    def create_user(self, email, password, **kwargs):
        user = User(email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        # Auth knows nothing about profile, billing, email...
        user_registered.send(self, user=user, **kwargs)
        return user
```

```python
# splent_feature_profile/signals.py. Profile reacts (illustrative)
from splent_framework.signals.signal_utils import connect_signal

@connect_signal("user-registered", "splent_feature_profile")
def on_user_registered(sender, user, **kwargs):
    profile = UserProfile(user_id=user.id, name=kwargs.get("name", ""))
    db.session.add(profile)
    db.session.commit()
```

---

## Defining a signal (producer)

`define_signal(name, provider)` from `splent_framework.signals.signal_utils` creates a blinker `NamedSignal` and records it in the registry with its provider.

**File**. `splent_feature_auth/signals.py`

```python
"""
Signals emitted by the auth feature.

Other features can listen to these signals to react to auth events
without importing auth's internal modules.
"""

from splent_framework.signals.signal_utils import define_signal

user_registered = define_signal("user-registered", "splent_feature_auth")
```

The producer emits with `.send()`, a sender and keyword arguments. Once `AuthenticationService.create_user` has stored the user, it sends the app as sender and passes on every form field it did not consume.

```python
from splent_io.splent_feature_auth.signals import user_registered

# inside create_user(), after user = self.create(**user_data)
from flask import current_app

user_registered.send(current_app._get_current_object(), user=user, **kwargs)
```

`.send()` returns a list of `(receiver, return_value)` pairs, so listeners can answer. `splent_feature_comments` uses this for `comment-submitting`, and any listener may return `False` to veto the submission.

```python
from splent_framework.signals.signal_utils import define_signal

comment_submitting = define_signal("comment-submitting", "splent_feature_comments")
comment_created = define_signal("comment-created", "splent_feature_comments")
```

```python
results = comment_submitting.send(
    None, post_id=post_id, form=request.form, remoteip=request.remote_addr
)
if any(value is False for _, value in results):
    # a listener vetoed the submission, so flash a message and redirect back
    ...
```

---

## Connecting to a signal (consumer)

`connect_signal(signal_name, listener_feature)` takes the signal name and the listener's package name, and records the listener in the registry. [captcha](/catalog/captcha) is a consumer of the `*-submitting` signals of the forms it protects, and vetoes a submission whose answer its provider does not verify, whichever provider the product installs. [audit](/catalog/audit) records auth's and dataset's signals as events.

**File**. `splent_feature_captcha/signals.py` (two of its six handlers, module docstring omitted)

```python
from splent_framework.signals.signal_utils import connect_signal

from splent_io.splent_feature_captcha.services import check


@connect_signal("signup-submitting", "splent_feature_captcha")
def check_signup(sender, form=None, remoteip=None, **kwargs):
    return check("signup", form, remoteip)


@connect_signal("comment-submitting", "splent_feature_captcha")
def check_comment(sender, form=None, remoteip=None, **kwargs):
    return check("comment", form, remoteip)
```

`check` returns None for a form the product left out of `CAPTCHA_PROTECTED_FORMS`, which lets the submission through, and False, which refuses it, unless the provider verifies the posted answer. Up to recaptcha 0.3 and cloudflare 0.2 each provider connected handlers of its own; the providers connect nothing now.

When the signal is not defined yet (the producer loads later, or is not installed), the handler waits in a pending list, and `define_signal()` attaches it when the producer defines the signal. Load order therefore does not matter, and without the producer the handler never fires.

---

## The account signals of auth

`splent_feature_auth` defines five signals through which other features take part in an account's life without auth knowing about them.

### `user-registered` and e-mail confirmation

`AuthenticationService.create_user` sends `user-registered` once the account is stored, with `user` and whatever else its caller passed.

The optional `splent_feature_signup` creates its accounts through that service.

- Its form asks for an e-mail address and a password of at least 8 characters.
- It passes on every form field except `email`, `password`, `submit` and `csrf_token`, so a feature that refines `SignupForm` with a field (a profile's name, say) gets it in the signal's keyword arguments.
- It never passes on a field named `role`, `active`, `user` or `sender`, whatever feature added it. The first two are never the visitor's choice, the last two are the signal's own arguments. A public sign-up always creates a plain `user` account.
- The sign-up page renders every visible field of the form, a refiner's included, and extends the template `AUTH_LOGIN_LAYOUT` names, like the sign-in page.

E-mail confirmation plugs in through a contract auth defines. A feature that confirms addresses registers a service named `ConfirmemailService` (the constant `EMAIL_CONFIRMATION_SERVICE` in auth's `services.py`) and listens to `user-registered` to send its mail.

```python
# a confirmation feature's __init__.py
from splent_framework.services.service_locator import register_service


def init_feature(app):
    register_service(app, "ConfirmemailService", ConfirmemailService)
```

While such a service is registered, `create_user` makes the account inactive, unless its caller passes `active`, and the confirmation feature opens it when the link is followed. Without one, the account opens at once. `email_confirmation_installed()` in auth's `services.py` says which case applies. No shipped feature registers the service, so every sign-up opens at once.

| The account is | Signup | Flashed message |
|----------------|--------|-----------------|
| open | signs the person in and sends them where a login would (`landing_url()`) | "Your account was created and you are logged in." (`success`) |
| waiting for its confirmation | sends them to the login page | "Your account was created. We sent a confirmation link to &lt;email&gt;. Follow it to activate the account, then log in." (`info`) |

A login with the right password on an account that is not open says why. With a confirmation service it says "This account is not active yet. Follow the link in the confirmation email we sent you." and without one "This account is not active. Ask an administrator to activate it." A wrong password still gets "Invalid credentials", so the message reveals nothing about an address to someone who does not hold the account.

### `user-deleting`

`user-deleting` is sent while an account is being deleted, before the row goes, with `user` and `session`. Auth sends it from a `before_flush` listener on the database session, so it covers every way an account is deleted (the accounts screen, the admin panel's generic CRUD, the terminal, and, from auth 1.27, its owner on My account at `/account/delete`). A bulk `query.delete()` bypasses the session and is not announced.

A feature with rows pointing at the account removes them through that `session`, with `session.delete(row)` and never a commit. They go in the same transaction as the account, and if the database still refuses the deletion, everything rolls back. `splent_feature_apikeys` deletes the account's tokens this way.

```python
from splent_framework.signals.signal_utils import connect_signal

from splent_io.splent_feature_apikeys.models import ApiToken


@connect_signal("user-deleting", "splent_feature_apikeys")
def delete_tokens_of_deleted_account(sender, user, session, **kwargs):
    for token in session.query(ApiToken).filter_by(user_id=user.id).all():
        session.delete(token)
```

When rows still point at the account after every listener ran, the database refuses the deletion and `AuthenticationService.delete_account` raises `AccountInUseError`, whose `table` names the table in the way when the database says. The accounts screen shows it as a message.

```
user@example.com was not deleted because records in spl still belong to it.
Deactivate the account instead, or remove those records first.
```

The admin panel's generic delete gives the same advice for any record with an `active` column. Deactivating keeps the account's records readable, which is what most cases want.

An owner deleting their own account is told, without the table, that part of what they published has to stay, and nothing is deleted. The only administrator left switched on cannot delete itself (`LastAdministrator`), and `AUTH_SELF_DELETION = false` takes the page away. Every refusal of auth's service is a class of `splent_feature_auth.errors` (`EmailTaken`, `WrongPassword`, `AccountInUseError`...): a `ValueError` with a `code` and a message that reads in the request's language with `str(exc)`.

### `user-password-changed`, `user-disabled` and `user-enabled`

Sent like `user-deleting`, from a `before_flush` listener on the database session, with `user` and `session`, so every way the change is made counts: a reset link, My account, the accounts screen, the admin panel's generic CRUD, the terminal. They need auth 1.25.0. A bulk `query.update()` bypasses the session and is not announced.

| Signal | Sent when | Not sent |
|--------|-----------|----------|
| `user-password-changed` | An account that had a password of its own gets a new hash, or loses it (`set_unusable_password`) | A first password on an account whose password nobody knew (a provider opened it, `has_usable_password` was false), which is no sign an old one leaked. The same hash written back by a form that posts every column |
| `user-disabled` | `disabled_at` goes from nothing to a time | An account created switched off. A switched-off account stamped again |
| `user-enabled` | `disabled_at` goes from a time back to nothing | |

A receiver writes through `session` and never commits, so its rows go in the same transaction as the change and a rollback undoes both. Work outside the database, a mail, waits for the commit: a task enqueued there with `splent_framework.tasks.enqueue` waits for it and is dropped on a rollback.

### Service accounts

`User.is_service_account` (auth 1.25.0) marks an account a program signs in with, a marketplace's client or a CI job, rather than a person. Only an administrator sets it, on the accounts screen or the admin panel's generic CRUD, or the terminal (`splent feature:auth set-service-account EMAIL [--off]`).

auth treats it like any other account and announces what happens to it like any other. A receiver that would cut a program off spares it, since a password reset or a switch off meant for the person who runs the program must not break the program.

```python
from splent_framework.signals.signal_utils import connect_signal

from splent_io.splent_feature_apikeys.models import ApiToken, utcnow


@connect_signal("user-password-changed", "splent_feature_apikeys")
def revoke_tokens(sender, user, session, **kwargs):
    if user.is_service_account:
        return
    for token in session.query(ApiToken).filter_by(user_id=user.id, revoked_at=None):
        token.revoked_at = utcnow()
```

---

## The signals.py convention

A feature may ship a `signals.py` at the root of its package. The framework imports it while loading the feature, with `routes`, `models` and `hooks`, so definitions and connections are registered at startup with no wiring. A feature without one is skipped. `feature:create` scaffolds a `signals.py` with commented examples of `define_signal` and `connect_signal`.

```
splent_feature_comments/
  src/splent_io/splent_feature_comments/
    __init__.py
    signals.py          <-- defines "comment-submitting" and "comment-created"
    routes.py
    ...

splent_feature_captcha/
  src/splent_io/splent_feature_captcha/
    __init__.py
    signals.py          <-- connects to "comment-submitting" and five more
    services.py
    ...
```

---

## Contract integration

A feature's `pyproject.toml` contract declares the signals it emits and listens to.

```toml
# splent_feature_comments/pyproject.toml
[tool.splent.contract.provides]
signals = ["comment-created", "comment-submitting"]
```

```toml
# splent_feature_captcha/pyproject.toml
[tool.splent.contract.requires]
signals = ["careers-submitting", "comment-submitting", "contact-submitting", "login-submitting", "reset-submitting", "signup-submitting"]
```

| Command | Checks |
|---------|--------|
| [`feature:contract`](/cli/feature/contract) | Infers both lists from the feature's `define_signal` and `connect_signal` calls and shows where they differ from the declaration. `--write` updates it. One feature against its own source, never a product |
| [`feature:xray --validate`](/cli/feature/xray) | Two features that provide the same signal |
| [`product:signals`](/cli/product/signals) | What a running product wires together |

No command checks that a product provides every signal its features require. A listener whose signal nobody defines is harmless, it waits in the pending list and never fires.

---

## Introspecting signals

```
splent product:signals
```

```
  sample_splent_app  —  3 signal(s)

  SIGNAL              EMITTED BY               LISTENERS
  ───────────────────────────────────────────────────────────────────────
  comment-created     splent_feature_comments  (none)
  comment-submitting  splent_feature_comments  splent_feature_captcha
  user-registered     splent_feature_auth      (none)
```

---

## Signals vs template hooks

| | Signals | Template hooks |
|---|---------|----------------|
| **Purpose** | Business logic events | UI extension points |
| **Direction** | Producer emits, consumers react | Layout defines slots, features fill them |
| **Runs during** | Request processing and service calls | Template rendering |
| **Example** | Auth emits "user-registered", profile creates a record | Auth registers a nav item in "layout.navbar.authenticated" |
| **API** | `define_signal` / `connect_signal` | `register_template_hook` / `get_template_hooks` |

Use a signal to trigger side effects in other features, a [template hook](/framework/template-system) to contribute HTML to a shared layout.

---

## Signal registry internals

**File**. `splent_framework/signals/registry.py`, a module-level dict of every signal, its provider and its listeners.

| Function | Description |
|----------|-------------|
| `register_signal(name, signal, provider)` | Record a signal definition |
| `register_listener(signal_name, listener)` | Record that a feature listens to a signal |
| `get_signal(name)` | A registered signal by name, or `None` |
| `get_registry()` | The full registry, for introspection |
| `clear_registry()` | Reset every registration (test teardown) |

The registry fills at import time while features load, in any order. `register_listener` records a listener only when the signal is already registered, so `product:signals` does not list a consumer that loaded before its producer, although its handler fires.

---

## See also

- [Template system](/framework/template-system). Template hooks for UI extension
- [Feature loading](/framework/feature-loading). How `signals.py` is imported
- [`product:signals`](/cli/product/signals). List all signals in a product
- [`feature:contract`](/cli/feature/contract). Validate signal contracts
