---
layout: default
title: auth
parent: Feature catalog
permalink: /catalog/auth
feature: splent_feature_auth
---

# auth
{: .no_toc }

Accounts, sign-in, sign-out and sessions, which every SPLENT product installs. It owns the `User` model, the login page, the accounts screen for administrators (`/admin/users`), a person's own account page (`/account`), the login throttle and one password policy for every form that sets a password.

- **Package** [`splent-io/splent_feature_auth`](https://git.splent.io/splent-io/splent_feature_auth)
- **Requires** no feature
- **Works with** legal
- **In the OpenHubs line** mandatory, in `identidad`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Account state

Whether an account may sign in is two facts, kept apart: `email_verified_at`, when the owner proved the address is theirs, and `disabled_at`, when an administrator switched it off. `User.active` is computed from them, in Python and in SQL: switched on, not waiting for a [new password](#a-new-password-before-the-next-sign-in), and verified when the product requires it. `AUTH_REQUIRE_VERIFIED_EMAIL` decides, and unset it requires it exactly when a feature that confirms addresses, confirmemail, is installed. Code calls `enable()`, `disable()` and `mark_email_verified()`.

Every lookup by address compares `email_canonical` (NFKC and casefold, unique), so `ADA@example.com` reaches `ada@example.com`. Use `AuthenticationService.find_by_email` rather than filtering on `email`.

| Column | Says |
|--------|------|
| `account_origin` | Where the account was opened: `local`, a provider's name (`orcid`, `github`), or `legacy_v2`, an account a migration carried over from an older site |
| `email_verified_via` | What proved the address: `confirmemail`, `reset`, `admin`, a provider, or what a migration found |
| `has_usable_password` | False for an account whose password nobody knows, one a provider opened |
| `is_service_account` | An account a program signs in with, set only by an administrator or the terminal |
| `must_reset_password` | The account stays out until its owner chooses a new password through a reset link |

### Accounts carried over

An account with `account_origin = "legacy_v2"` and no confirmed address signs in whatever `AUTH_REQUIRE_VERIFIED_EMAIL` says, since the older site never confirmed one. Its first sign-in mails the confirmation link, every session asks it to confirm, and what would hand the account over waits: `User.may_act_sensitively()` is false until then. A feature gates such an action with `decorators.verified_email_required`, or `confirm_email_first()` inside a view, which a JSON caller gets as a 403 with `{"code": "email_unconfirmed", "confirm_url": ...}`. dataset gates publishing this way, and apikeys the scopes that write.

### A new password before the next sign-in
{: #a-new-password-before-the-next-sign-in }

`User.must_reset_password`, set by an administrator, the terminal or a migration, keeps an account out until its owner chooses a new password. Signing in with the right password mails a reset link through the `ResetService` the reset feature registers, at most once every five minutes, and a new password set anywhere clears it.

## Password policy

One rule for every place that sets a password: the accounts screen, My account, sign-up, reset and the `create-user` and `set-password` commands. It applies when a password is set, never at login. `AUTH_PASSWORD_MIN_LENGTH` is the shortest, from 8 to 128, `AUTH_PASSWORD_CONFIRM` asks twice, and `AUTH_PASSWORD_BREACH_CHECK` refuses a password found in a known breach, asking Have I Been Pwned's range API with only the first five characters of its SHA-1. A feature that sets a password uses the same rule.

```python
from splent_io.splent_feature_auth.passwords import PasswordPolicy, password_problem

password = PasswordField(_l("Password"), validators=[DataRequired(), PasswordPolicy()])
problem = password_problem(password, confirmation)   # the translated reason, or None
```

## Sessions and recent sign-ins

Every session and "Remember me" cookie carries the account's `session_version`, and the user loader refuses one whose version is not the account's. A new password, switching the account off and "Sign out everywhere else" raise it. `/logout` signs out by POST; `AUTH_LOGOUT_GET` keeps a GET working for this minor.

What gives an account a new way in, a linked provider or a first password, asks for a sign-in made less than `AUTH_REAUTH_SECONDS` ago, through `decorators.recent_login_required` or `reauthenticate_first()`. `/account/reauthenticate` asks for the password, and other features add ways in its `auth.reauthenticate.methods` slot, as identities does with the providers.

Failed logins are counted per address and account, per account and per address in a table every worker shares, `auth_throttle_failure`. See [Failed logins](/cli/product/deploy#failed-logins).

## My account

`/account` is every signed-in person's: the address, the password, "Sign out everywhere else", and two rights, both behind a recent sign-in.

- **Your data**, `/account/export`, hands its owner one JSON file: what auth keeps of the account, never its password or tokens, and under its own key the part of every feature that registered an exporter.

  ```python
  from splent_io.splent_feature_auth.account_data import register_account_exporter

  register_account_exporter("reports", lambda user: [r.to_dict() for r in reports_of(user)])
  ```

- **Delete your account**, `/account/delete`, asks for the address typed again and goes through `user-deleting` like every deletion, so each feature removes or keeps what is its own. The last administrator left cannot delete itself, and rows the database will not let go of, such as a published dataset, are said with nothing deleted. `AUTH_SELF_DELETION = false` takes the page away.

## Signals

auth announces an account's life with five signals, `user-registered`, `user-deleting`, `user-password-changed`, `user-disabled` and `user-enabled`. All but the first are sent from the database session just before it flushes, so a receiver's rows go in the same transaction as the change. See [The account signals of auth](/framework/signals#the-account-signals-of-auth).

## Refusals

What the service refuses is an exception of `errors.py`: `EmailTaken`, `WrongPassword`, `RecentSignInRequired`, `EmailConfirmationRequired`, `LastAdministrator` and `AccountInUseError`. Each is a `ValueError` with a `code` and a message in the request's language. A unique key the database violated is told apart by its name, never by the driver's wording.

## One-time links

`OneTimeTokenService` issues the links reset and confirmemail mail. A token is 32 random bytes, and `auth_token` keeps its SHA-256, its purpose, the address it was mailed to and its expiry. `redeem` spends it with one `UPDATE`, together with the account's other tokens for the same purpose, so two requests with the same link change one thing once. `tokens.keep_token_private(response)` is for a page whose address or body carries a token: no Referer, no cache, and no script of another site.

## The login page

| Slot | Where it renders |
|------|------------------|
| `auth.login.providers` | After the submit button, under "or continue with", only when a callback returns something |
| `auth.login.error_hint` | Under the error, only after a wrong email or password |
| `auth.login.form_footer` | At the bottom of the form |

The login page extends `shell('login')`, which is `AUTH_LOGIN_LAYOUT` or the application shell. auth declares its entries in the [menu registry](/framework/menus-and-shells): the login for visitors, the accounts screen for administrators, and My account and the logout for every signed-in account.

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `AUTH_NAV_LOGIN` | bool | `true` | runtime | The way in at the far right of the public nav. Off suits a site where staff reach the panel by typing the URL. |
| `AUTH_FOOTER_LOGIN` | bool | `false` | runtime | A quiet way in from the footer, for sites that keep it out of the nav. |
| `AUTH_LOGIN_LAYOUT` | template | `""` | derivation | The shell the sign-in page renders in. Empty means the application shell. |
| `AUTH_MIGRATION_LEGACY_ROLE` | str | `""` | deploy | The role the migration that introduced roles gives every existing account. Matches `admin\|staff\|user`. |
| `AUTH_MIGRATION_INACTIVE_ACCOUNTS` | str | `""` | deploy | What the migration that split active reads an inactive account as: pending (waiting for its link) or disabled. Empty lets it decide. Matches `pending\|disabled`. |
| `AUTH_LANDING_ENDPOINT` | endpoint | `"public.index"` | derivation | Where logging in and out sends a reader who asked for no page. An endpoint the product does not have sends them to /. |
| `AUTH_LOGIN_MAX_ATTEMPTS` | int | `10` | deploy | Failed logins allowed from one address against one account in a window. 0 turns the check off. At least `0`. |
| `AUTH_LOGIN_MAX_ACCOUNT_ATTEMPTS` | int | `50` | deploy | Failed logins allowed against one account from every address together. 0 turns the check off. At least `0`. |
| `AUTH_LOGIN_MAX_ADDRESS_ATTEMPTS` | int | `200` | deploy | Failed logins allowed from one address against every account together. 0 turns the check off. At least `0`. |
| `AUTH_LOGIN_WINDOW_SECONDS` | int | `900` | deploy | The window the three budgets are counted over, in seconds. At least `1`. |
| `AUTH_PASSWORD_MIN_LENGTH` | int | `8` | derivation | The shortest password accepted when one is set: sign-up, reset, My account and the accounts screen. From `8` to `128`. |
| `AUTH_PASSWORD_CONFIRM` | bool | `false` | derivation | Whether the forms that follow the policy ask for a new password twice. |
| `AUTH_PASSWORD_BREACH_CHECK` | bool | `false` | derivation | Whether a password found in a known data breach is refused, asking Have I Been Pwned's range API. |
| `AUTH_PASSWORD_BREACH_URL` | url | `"https://api.pwnedpasswords.com/range/"` | deploy | The range API the breach check asks. Matches `https?://.+`. |
| `AUTH_PASSWORD_BREACH_TIMEOUT` | float | `3` | deploy | Seconds the breach check waits before letting the password through. At least `0.1`. |
| `AUTH_REAUTH_SECONDS` | int | `900` | derivation | Seconds a sign-in counts as recent for what asks for one. At least `1`. |
| `AUTH_REMEMBER_DAYS` | int | `30` | derivation | Days a Remember me cookie keeps a browser signed in. 0 takes the box off the login form. At least `0`. |
| `AUTH_LOGOUT_GET` | bool | `true` | derivation | Whether a plain GET of /logout still signs out. auth 2.0 turns it off. |
| `AUTH_SELF_DELETION` | bool | `true` | derivation | Whether a person may delete their own account from My account. |
| `AUTH_REQUIRE_VERIFIED_EMAIL` | bool | unset | derivation | Whether an account whose address nobody confirmed is kept out of sign-in. Unset: only when a feature that confirms addresses is installed. |
| `AUTH_NEW_USER_PASSWORD` | secret | unset | deploy | The password feature:auth create-user gives the new account when --password is left out, read when the command runs. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:auth create-user EMAIL [OPTIONS]` | Create a user who can sign in right away. |
| `splent feature:auth list-users` | List all users in the active product. |
| `splent feature:auth purge-tokens` | Remove the expired one-time links (reset, confirmation). |
| `splent feature:auth require-password-reset EMAIL [OPTIONS]` | Make ANY account choose a new password before it signs in, by email. |
| `splent feature:auth set-password EMAIL [OPTIONS]` | Change ANY user's password, by email. |
| `splent feature:auth set-role EMAIL ROLE` | Change ANY user's role, by email. ROLE is one of admin, staff, user. |
| `splent feature:auth set-service-account EMAIL [OPTIONS]` | Mark ANY account as one a program signs in with, by email. |

```bash
splent feature:auth create-user admin@example.com --role admin
splent feature:auth set-service-account marketplace@example.com
splent feature:auth require-password-reset someone@example.com --off
```

`create-user` asks for the password without echo, and a script sets `AUTH_NEW_USER_PASSWORD` instead, so the password stays out of the shell history.

## See also

- [Access control](/framework/access-control), the roles and `role_required`.
- [apikeys](/catalog/apikeys), which revokes tokens on auth's signals.
