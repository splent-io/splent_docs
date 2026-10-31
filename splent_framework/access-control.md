---
layout: default
title: Access control
parent: SPLENT Framework
permalink: /framework/access-control
nav_order: 10
---

# Access control
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

A feature keeps its screens for the right people with `role_required`, and hides the links to them with `has_role`. When another feature brings finer rules for those screens, it registers an access policy, and the gate and the links both follow it.

```python
from splent_framework.decorators.decorators import role_required
from splent_framework.roles import PANEL_ROLES


@notes_bp.route("/admin/notes")
@role_required(*PANEL_ROLES)
def admin_notes():
    ...
```

---

## How a request is checked

<figure class="splent-figure">
<svg viewBox="0 28 760 264" role="img" aria-labelledby="ac-fig-title">
  <title id="ac-fig-title">How role_required decides whether a request reaches the view</title>
  <defs>
    <marker id="ac-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="40" width="150" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="66" font-size="13" font-weight="600" fill="var(--fg-strong)">Request</text>
  <text x="36" y="88" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">shop.admin_edit</text>

  <line x1="172" y1="72" x2="206" y2="72" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ac-arrow)"/>

  <rect x="210" y="40" width="150" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="226" y="66" font-size="13" font-weight="600" fill="var(--fg-strong)">Signed in?</text>
  <text x="226" y="88" font-size="11" fill="var(--fg-muted)">no, to the login page</text>

  <line x1="362" y1="72" x2="396" y2="72" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ac-arrow)"/>

  <rect x="400" y="40" width="160" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="416" y="66" font-size="13" font-weight="600" fill="var(--fg-strong)">Active?</text>
  <text x="416" y="88" font-size="11" fill="var(--fg-muted)">no, 403</text>

  <line x1="480" y1="106" x2="480" y2="136" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ac-arrow)"/>

  <rect x="360" y="140" width="240" height="70" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="376" y="164" font-size="13" font-weight="600" fill="var(--fg-strong)">A policy covers the endpoint?</text>
  <text x="376" y="184" font-size="11" fill="var(--fg)">True lets in, False answers 403</text>
  <text x="376" y="200" font-size="11" fill="var(--fg)">None asks a shorter prefix, then goes on</text>

  <line x1="358" y1="175" x2="276" y2="175" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ac-arrow)"/>

  <rect x="40" y="140" width="232" height="70" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="56" y="164" font-size="13" font-weight="600" fill="var(--fg-strong)">Role in the roles asked?</text>
  <text x="56" y="184" font-size="11" fill="var(--fg)">yes, the view runs</text>
  <text x="56" y="200" font-size="11" fill="var(--fg)">no, 403</text>

  <rect x="20" y="230" width="720" height="52" rx="10" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="3 6"/>
  <text x="36" y="252" font-size="12" fill="var(--fg)">has_role asks the same questions without answering the request, so a link is drawn only</text>
  <text x="36" y="270" font-size="12" fill="var(--fg)">for an account the screen would let in.</text>
</svg>
<figcaption>A policy is asked only about a signed-in, active account, and only for the endpoints under its prefix.</figcaption>
</figure>

---

## Choosing the roles
{: #roles }

The framework reads the `role` attribute of the signed-in account, a column the feature that owns the accounts gives its user model. An account without one gets past no gate.

| Constant | Roles | Use it for |
|----------|-------|------------|
| `PANEL_ROLES` | `("admin", "staff")` | The site's content, such as posts, events or the inbox of a form |
| `ADMIN_ROLES` | `("admin",)` | The site itself, such as its accounts, its keys and its settings |

Import them from `splent_framework.roles`, so every gate and every link reads the same tuple. To add a role, use the new name in your gates and your seeders.

---

## Gating a screen
{: #gate-a-screen }

Put `role_required` under the route, as in the introduction. It asks for a login too, so it replaces `login_required`. An anonymous visitor goes to the login page, and an account outside the roles gets 403.

---

## Hiding a link
{: #hide-a-link }

```python
from flask import render_template

from splent_framework.decorators.decorators import has_role
from splent_framework.roles import PANEL_ROLES


def notes_sidebar_link():
    if not has_role(*PANEL_ROLES, endpoint="notes.admin_notes"):
        return ""
    return render_template("hooks/sidebar_notes.html")
```

Pass the `endpoint` the link opens, so the link follows the screen's policies too. Templates have `has_role` as well.

{% raw %}
```html
{% if has_role('admin', 'staff', endpoint='notes.admin_notes') %}
  <a href="{{ url_for('notes.admin_notes') }}">Notes</a>
{% endif %}
```
{% endraw %}

A [menu entry](/framework/menus-and-shells#who-sees-an-entry) needs none of this. The menu reads the roles `role_required` left on the view, through `required_roles(view)`, and asks for you.

---

## Writing an access policy
{: #access-policies }

A policy lets your feature decide who opens another feature's screens. Say your feature names the staff of each collection, whose accounts have the plain `user` role, and lets them into the shop's admin.

```python
from splent_framework.decorators.decorators import register_access_policy

DECIDED = {"shop.admin_index", "shop.admin_edit"}


def staff_of_some_collection(user, endpoint, view_args):
    if user.role == "admin":
        return None  # the roles decide, before any query
    if endpoint not in DECIDED:
        return None  # a screen this feature has not decided
    return bool(staff_service.collections_for(user))


def init_feature(app):
    register_access_policy("shop.admin", staff_of_some_collection)
```

The policy answers for every endpoint that starts with the prefix. The prefix is the blueprint's name, a dot and anything after, such as `shop.admin`, or `shop.` for the whole blueprint.

| The policy returns | The account |
|--------------------|-------------|
| `True` | Gets in, whatever the screen's roles |
| `False` | Gets 403, whatever its role |
| `None` | Is decided by the next shorter prefix, or by the screen's roles when none is left |

Register policies from `init_feature`, never while serving.

- **Pass the accounts the roles already handle, before any query.** A policy that raises refuses, so a failing query would lock the admin out.
- **Answer only for the screens you have decided.** A screen added later keeps its roles.
- **Return `False` for an account you must keep out.** Its link then disappears too.

---

## Deciding who reads a private file
{: #protected-files }

A file served behind a check lives in a feature's [private storage](/framework/storage). The feature that stores it records on each item its `access`, and for a restricted one the `owner_feature` that decides. That owner registers a resolver from `init_feature`.

```python
from splent_framework.services.file_access import register_file_access_resolver


def init_feature(app):
    register_file_access_resolver("splent_feature_reports", ReportAccessPolicy().resolve)
```

`resolver(item, user)` answers whether the user, anonymous included, may read the item. The route asks `resolve_file_access(item, user)`, then sends the file with [`send_protected_file`](/framework/storage#sending-a-private-file-after-a-check).

| The item | `resolve_file_access` |
|----------|-----------------------|
| `access = "public"` | Allows |
| Restricted, and the resolver of its `owner_feature` answers truthy | Allows |
| Restricted, with no `owner_feature`, no resolver for it, or a resolver that raises | Denies, and logs a raising resolver |
| No `access` attribute, such as a dict | Denies, and logs a warning |

A later resolver for the same owner replaces the earlier one.

`send_protected_file` shows PDFs and PNG, JPEG, GIF and WebP images inline. Anything else goes out as an `application/octet-stream` attachment, because an uploaded HTML or SVG file would run in your site. With `PROTECTED_FILES_ACCEL_PREFIX` set, such as `/_protected`, nginx sends the bytes through `X-Accel-Redirect`.

---

## Advanced

{: .note }
> To test your feature's own gate without the policies other features registered, take the `no_access_policies` fixture, or use `with isolated_access_policies()`. Both put the policies back when the test ends.

---

## Reference

| Case | What happens |
|------|--------------|
| Inactive account | 403, even when a policy would answer `True` |
| Several prefixes match | Asked from the longest to the shortest. The first answer that is not `None` decides |
| The same prefix registered twice | The later policy wins, with a warning in the log |
| A prefix without the blueprint and a dot | `register_access_policy` raises `ValueError` |
| A policy raises | 403, and the error is logged |
| A view with only `login_required` | No policy is asked. Gate it with `role_required` |
| Two `role_required` on one view | Both are asked, so only the roles they share get in. `required_roles(view)` returns those |
| `role_required()` with no roles | Only an account a policy lets in gets through |

---

## See also

- [Extension points](/foundations/extensibility/extension-points)
- [Signals](/framework/signals), to veto an action rather than a screen.
