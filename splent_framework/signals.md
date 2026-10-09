---
layout: default
title: Signals
parent: SPLENT Framework
permalink: /framework/signals
nav_order: 8
---

# Signals
{: .no_toc }

Signals provide event-driven pub/sub for inter-feature communication. A producer feature emits a signal when something happens; consumer features react without importing the producer's internals.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The problem of tight coupling between features

When a user registers, a profile feature needs to create a `UserProfile`. Without signals, the auth feature has to know about profile and call it directly.

{: .note }
`splent_feature_profile` and `splent_feature_billing` are illustrative in this section. They are not shipped features; they stand for any feature that reacts to a registration. The `user-registered` signal itself is real, auth defines and emits it, and the shipped producer and consumer pair is shown further down.

### Without signals (the wrong way)

```python
# splent_feature_auth/services.py

from splent_io.splent_feature_profile.models import UserProfile  # direct import!
from splent_framework.db import db

class AuthenticationService:
    def create_user(self, email, password, name, surname):
        user = User(email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        # Auth knows about profile, tight coupling
        profile = UserProfile(user_id=user.id, name=name, surname=surname)
        db.session.add(profile)
        db.session.commit()

        return user
```

This creates three problems.

1. **Auth depends on profile.** If you remove `splent_feature_profile` from the product, auth crashes on import. In an SPL where profile is optional, this is unacceptable.
2. **Every new listener means editing auth.** Want to create a billing account on registration? Edit auth again. Want to send a welcome email? Edit auth again. Auth becomes a dumping ground.
3. **You can't see who reacts to what.** The coupling is hidden inside service methods. No way to inspect it.

### With signals (the right way)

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

This fixes three things.

1. **Auth has zero knowledge of profile.** Remove profile from the product and auth keeps working. The signal fires, nobody listens, nothing happens.
2. **Adding a new listener never touches auth.** Billing just adds its own `@connect_signal("user-registered", ...)` handler. Auth is never modified.
3. **Full introspection.** Run `splent product:signals` and see exactly who emits what and who listens.

```
  SIGNAL           EMITTED BY           LISTENERS
  ──────────────────────────────────────────────────────────
  user-registered  splent_feature_auth  splent_feature_profile, splent_feature_billing
```

---

## How it works

SPLENT signals are built on [blinker](https://blinker.readthedocs.io/) with a shared namespace so that all feature signals are discoverable and introspectable.

```
auth emits "user-registered"  -->  profile listens  -->  creates UserProfile
                                   billing listens  -->  creates BillingAccount
                                   (auth knows nothing about profile or billing)
```

---

## Defining a signal (producer)

A producer feature defines a signal using `define_signal()` from `splent_framework.signals.signal_utils`. This creates a blinker signal and registers it in the framework's signal registry.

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

`define_signal(name, provider)` returns a blinker `NamedSignal`. The producer emits the signal by calling `.send()` with a sender and keyword arguments. In `AuthenticationService.create_user` (`services.py`), once the user is stored, auth sends the app as sender and passes on every form field it did not consume.

```python
from splent_io.splent_feature_auth.signals import user_registered

# inside create_user(), after user = self.create(**user_data)
from flask import current_app

user_registered.send(current_app._get_current_object(), user=user, **kwargs)
```

`.send()` returns a list of `(receiver, return_value)` pairs, so a producer can also let listeners answer. That is what `splent_feature_comments` does with `comment-submitting` (`signals.py` and `routes.py`). Any listener may return `False` to veto the submission.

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

A consumer feature listens to a signal using the `@connect_signal()` decorator. If the producer feature is not installed in the product, the handler never fires and nothing crashes.

No shipped feature listens to `user-registered` yet. The shipped consumer is anti-spam. `splent_feature_recaptcha` listens to `comment-submitting` and vetoes the submission when the captcha fails.

**File**. `splent_feature_recaptcha/signals.py` (first handler, module docstring omitted)

```python
from splent_framework.signals.signal_utils import connect_signal


@connect_signal("comment-submitting", "splent_feature_recaptcha")
def validate_recaptcha(sender, form=None, remoteip=None, **kwargs):
    from splent_io.splent_feature_recaptcha.services import RecaptchaService

    token = form.get("g-recaptcha-response") if form else None
    return RecaptchaService().verify(token, remoteip)
```

`connect_signal(signal_name, listener_feature)` takes the signal name and the listener's feature package name. The listener feature is recorded in the signal registry for introspection. If the signal is not defined yet when the decorator runs (the producer loads later, or is not installed at all), the handler is parked in a pending list. `define_signal()` flushes that list when the producer finally defines the signal, so load order does not matter. If the producer is never installed, the handler simply never fires.

---

## The account signals of auth

`splent_feature_auth` defines two signals, and between them they are how other features take part in an account's life without auth knowing about them.

### `user-registered` and e-mail confirmation

`AuthenticationService.create_user` sends `user-registered` once the account is stored, with `user` and whatever else its caller passed. The optional `splent_feature_signup` creates its accounts through that service. Its form asks only for what opening an account takes, an e-mail address and a password of at least 8 characters. It passes on every field of the form except the credentials and the form's own plumbing (`email`, `password`, `submit`, `csrf_token`), so a feature that refines `SignupForm` with a field of its own, a profile's name for instance, gets it in the signal's keyword arguments. The sign-up page renders every visible field of the form, those a refiner adds included, and extends the template `AUTH_LOGIN_LAYOUT` names, like the sign-in page.

Signup never passes on a field named `role`, `active`, `user` or `sender`, whatever feature added it. The first two decide who the account is and whether it opens, which is never the visitor's choice, and the last two are the signal's own arguments. A public sign-up always creates a plain `user` account.

E-mail confirmation plugs in through a contract that auth defines. A feature that confirms addresses registers a service named `ConfirmemailService` (the constant `EMAIL_CONFIRMATION_SERVICE` in auth's `services.py`) and listens to `user-registered` to send its e-mail.

```python
# a confirmation feature's __init__.py
from splent_framework.services.service_locator import register_service


def init_feature(app):
    register_service(app, "ConfirmemailService", ConfirmemailService)
```

While such a service is registered, `create_user` makes the account inactive, unless its caller passes `active` itself, and the confirmation feature opens it when the link is followed. Without one, the account opens at once. `email_confirmation_installed()` in auth's `services.py` answers which case applies. No shipped feature registers the service yet, so today every sign-up opens at once.

Sign-up ends in one of two ways, both told with a flashed message.

| The account is | Signup | Message |
|----------------|--------|---------|
| open | signs the person in and sends them where a login would (`landing_url()`) | "Your account was created and you are logged in." (`success`) |
| waiting for its confirmation | sends them to the login page | "Your account was created. We sent a confirmation link to &lt;email&gt;. Follow it to activate the account, then log in." (`info`) |

A login with the right password on an account that is not open says why, instead of "Invalid credentials". With a confirmation service it says "This account is not active yet. Follow the link in the confirmation email we sent you." and without one "This account is not active. Ask an administrator to activate it." A wrong password still gets "Invalid credentials", so the message tells nothing about an address to someone who does not already hold the account.

### `user-deleting`

`user-deleting` is sent while an account is being deleted, before the row goes, with `user` and `session`. Auth sends it from the database session itself, in a `before_flush` listener, so it covers every way an account is deleted, the accounts screen, the admin panel's generic CRUD and the terminal alike. A bulk `query.delete()` bypasses the session and is not announced.

A feature that keeps rows pointing at the account removes them through that `session`, with `session.delete(row)` and never a commit. They then go in the same transaction as the account, and if the database still refuses the deletion, everything is rolled back and the rows are still there. `splent_feature_apikeys` deletes the account's tokens this way.

```python
from splent_framework.signals.signal_utils import connect_signal

from splent_io.splent_feature_apikeys.models import ApiToken


@connect_signal("user-deleting", "splent_feature_apikeys")
def delete_tokens_of_deleted_account(sender, user, session, **kwargs):
    for token in session.query(ApiToken).filter_by(user_id=user.id).all():
        session.delete(token)
```

When rows still point at the account after every listener ran, the database refuses the deletion and `AuthenticationService.delete_account` raises `AccountInUseError`, whose `table` names the table in the way when the database says which one it is. The accounts screen shows it as a message instead of a server error.

```
user@example.com was not deleted because records in spl still belong to it.
Deactivate the account instead, or remove those records first.
```

The admin panel's generic delete gives the same advice for any record with an `active` column. Deactivating shuts the door and keeps the account's records readable, which is what most cases want.

---

## The signals.py convention

A feature may ship a `signals.py` module at the root of its package. It is optional. When it exists, the framework auto-imports it during feature loading (together with `routes`, `models` and `hooks`), so signal definitions and connections are registered at startup without any manual wiring. A feature without one is skipped silently.

```
splent_feature_comments/
  src/splent_io/splent_feature_comments/
    __init__.py
    signals.py          <-- defines "comment-submitting" and "comment-created"
    routes.py
    ...

splent_feature_recaptcha/
  src/splent_io/splent_feature_recaptcha/
    __init__.py
    signals.py          <-- connects to "comment-submitting"
    services.py
    ...
```

When scaffolding a new feature with `feature:create`, the CLI generates a `signals.py` from a template with commented examples for both `define_signal` and `connect_signal`.

---

## Contract integration

Signals are declared in a feature's `pyproject.toml` contract, so a reader can see what a feature emits and what it listens to without opening its code.

### Provider declares `provides.signals`

```toml
# splent_feature_comments/pyproject.toml
[tool.splent.contract.provides]
signals = ["comment-created", "comment-submitting"]
```

### Consumer declares `requires.signals`

```toml
# splent_feature_recaptcha/pyproject.toml
[tool.splent.contract.requires]
signals = ["comment-submitting", "contact-submitting"]
```

`feature:contract` infers both lists from the feature's `signals.py`, from its `define_signal` and `connect_signal` calls, and shows where they differ from what `pyproject.toml` declares. `--write` updates the declaration. It checks one feature against its own source, never against a product.

No command checks that a product provides every signal its features require. A listener whose signal no installed feature defines is harmless. `connect_signal` keeps it in a pending list and it simply never fires. To see what a running product actually wires together, use `product:signals` below. `feature:xray --validate` reports two features that provide the same signal.

---

## Introspecting signals

Use `product:signals` to see all signals, their providers, and their listeners in the active product.

```
splent product:signals
```

```
  sample_splent_app  —  3 signal(s)

  SIGNAL              EMITTED BY               LISTENERS
  ───────────────────────────────────────────────────────────────────────
  comment-created     splent_feature_comments  (none)
  comment-submitting  splent_feature_comments  splent_feature_recaptcha
  user-registered     splent_feature_auth      (none)
```

See [`product:signals`](/cli/product/signals) for full usage.

---

## Signals vs template hooks

Both signals and template hooks enable inter-feature communication, but they serve different purposes.

| | Signals | Template hooks |
|---|---------|----------------|
| **Purpose** | Business logic events | UI extension points |
| **Direction** | Producer emits, consumers react | Layout defines slots, features fill them |
| **Runs during** | Request processing / service calls | Template rendering |
| **Example** | Auth emits "user-registered", profile creates a record | Auth registers a nav item in "layout.navbar.authenticated" |
| **API** | `define_signal` / `connect_signal` | `register_template_hook` / `get_template_hooks` |

Use signals when one feature needs to trigger side effects in other features. Use template hooks when a feature needs to contribute HTML to a shared layout.

---

## Signal registry internals

**File**. `splent_framework/signals/registry.py`

The registry is a module-level dict that tracks every defined signal, its provider, and its listeners.

| Function | Description |
|----------|-------------|
| `register_signal(name, signal, provider)` | Record a new signal definition |
| `register_listener(signal_name, listener)` | Record that a feature listens to a signal |
| `get_signal(name)` | Look up a registered signal by name (returns `None` if not found) |
| `get_registry()` | Return the full registry dict for introspection |
| `clear_registry()` | Reset all registrations (used in test teardown) |

{: .note }
The registry is populated at import time during feature loading. Definitions and connections may run in any order. A connection made before its signal exists is kept in a pending list inside `signal_utils` and attached by `define_signal()` when the producer loads. One caveat for introspection. `register_listener` only records the listener when the signal is already in the registry, so `product:signals` does not list a consumer that loaded before its producer, even though its handler fires.

---

## See also

- [Template system](/framework/template-system). Template hooks for UI extension
- [Feature loading](/framework/feature-loading). How `signals.py` is auto-imported
- [`product:signals`](/cli/product/signals). List all signals in a product
- [`feature:contract`](/cli/feature/contract). Validate signal contracts
