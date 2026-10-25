---
layout: default
title: Access control
parent: SPLENT Framework
permalink: /framework/access-control
nav_order: 10
---

# Access control
{: .no_toc }

A feature gates its screens with `role_required`, hides the links to them with `has_role`, and a feature with finer rules for another feature's screens registers an access policy for them.
{: .fs-4 .fw-300 }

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
  <text x="36" y="88" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">events.admin_edit</text>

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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Roles

The account's role lives in the `role` column that splent_feature_auth adds to `User`. Auth's vocabulary is `admin`, `staff` and `user`, and a product adds a role by using a new name in its gates and seeders.

The catalog features follow two conventions, the same pair the admin panel uses for its dashboard.

| Constant | Roles | Used for |
|----------|-------|----------|
| `PANEL_ROLES` | `("admin", "staff")` | Content and inbox screens in the panel, such as posts, team members or contact messages |
| `ADMIN_ROLES` | `("admin",)` | The site's secrets and site-wide switches, such as captcha keys |

Each feature declares the constant it uses next to its routes, so the gate and the sidebar link read the same tuple.

## Gate a screen

```python
from splent_framework.decorators.decorators import role_required

# Who manages courses in the panel. The admin dashboard lands the same roles.
PANEL_ROLES = ("admin", "staff")


@courses_bp.route("/admin/courses")
@role_required(*PANEL_ROLES)
def admin_courses():
    ...
```

`role_required` already asks for a login, so it replaces `login_required` on the view. An anonymous visitor goes to the login page, a signed-in account outside the roles gets 403.

## Hide a link

```python
from splent_framework.decorators.decorators import has_role


def courses_sidebar_link():
    if not has_role(*PANEL_ROLES, endpoint="courses.admin_courses"):
        return ""
    return render_template("hooks/sidebar_courses.html")
```

Pass the `endpoint` the link opens. Without it `has_role` reads the roles alone, and a link to a screen some policy opens to other accounts would be missing for them.

A template asks the same function, a global of every template:

{% raw %}
```html
{% if has_role('staff', 'admin', endpoint='courses.admin_courses') %}
  <a href="{{ url_for('courses.admin_courses') }}">Courses</a>
{% endif %}
```
{% endraw %}

An entry of the [menu registry](/framework/menus-and-shells#who-sees-an-entry) needs none of this. `role_required` leaves the roles it asks for on the view, `required_roles(view)` reads them, and the menu asks `has_role` with them and the endpoint for every entry that names no roles of its own.

## Access policies

A feature that brings finer rules for another feature's screens registers a policy for their endpoints. edition_staff lets the staff of an edition into the events and editions admin, although their accounts have the plain `user` role, and every other panel screen keeps refusing them.

```python
from splent_framework.decorators.decorators import register_access_policy

# The screens this feature has decided, each with its per-edition check.
STAFF_ENDPOINTS = {
    "events.admin_index": any_edition_role,
    "events.admin_edit": on_the_event("edit_event"),
    "editions.admin_edit": on_the_edition("manage_edition"),
}


def staff_of_some_edition(user, endpoint, view_args):
    if staff_service.is_admin(user):
        return None  # the roles decide, before any query
    if endpoint not in STAFF_ENDPOINTS:
        return None  # a screen this feature has not decided
    return bool(staff_service.editions_for(user))


def init_feature(app):
    register_access_policy("events.admin", staff_of_some_edition)
    register_access_policy("editions.admin", staff_of_some_edition)
```

Three habits keep a policy safe.

- **Pass the accounts the roles already handle**, first and without a query. A policy that raises refuses, so a failing query would otherwise lock the site admin out.
- **Answer only for the screens the feature has decided.** A new screen added later stays with its roles until someone decides it.
- **Say False to an account the feature knows it must keep out**, so the sidebar link disappears for it instead of opening a page that answers 403.

The per-edition checks in `STAFF_ENDPOINTS` run in a `before_request` hook of the same feature, which reads the same table, so the policy and the narrowing cannot drift apart.

`policy(user, endpoint, view_args)` answers for every endpoint whose name starts with the prefix. The prefix starts with the blueprint's name and a dot (`events.admin`, or `events.` for the whole blueprint), so it never covers another blueprint whose name merely starts the same way.

| Answer | Effect |
|--------|--------|
| `True` | The account gets in, whatever the screen's roles |
| `False` | The account gets 403, whatever its role |
| `None` | The policy passes. The next shorter prefix decides, or the screen's roles when none is left |

Register policies from `init_feature`. The registry is filled at startup and only read while serving.

## Protected files
{: #protected-files }

A file the app serves behind a check lives outside `static/`, under [`PROTECTED_UPLOADS_DIR`](/framework/configuration#environment-variables). The feature that stores it records whose it is, and the feature that owns the record decides who may read it, by registering a resolver for its files from `init_feature`.

```python
from splent_framework.services.file_access import register_file_access_resolver


def init_feature(app):
    register_file_access_resolver("splent_feature_dataset", DatasetAccessPolicy().resolve)
```

`resolver(item, user)` receives the stored item and the current user, anonymous included, and answers whether that user may read it. The serving route asks `resolve_file_access(item, user)` before it sends a byte.

| The item | `resolve_file_access` |
|----------|-----------------------|
| `access = "public"` | Allows |
| Restricted, and the resolver of its `owner_feature` answers truthy | Allows |
| Restricted, with no `owner_feature`, no resolver for it, or a resolver that raises | Denies, and a raising resolver is logged |
| No `access` attribute at all, such as a row of another model or a dict | Denies, and logs `file access asked for '<type>', which has no access attribute; denying` |

The contract is deny by default. Up to framework 1.22 an item without `access` counted as public, so a caller that passed the wrong object served a file nobody had cleared. A later registration for the same owner replaces the earlier one, as a refiner would.

Once access is granted, `send_protected_file(abs_path, base_dir, mimetype, download_name)` sends the bytes. It refuses a path outside `base_dir` with 404, serves only PDF and PNG, JPEG, GIF and WebP images inline and everything else as an `application/octet-stream` attachment, since the stored type came from the uploader and an HTML or SVG file would run in the product's origin, and marks the answer `private, no-store`. With `PROTECTED_FILES_ACCEL_PREFIX` set (`/_protected`), the front nginx sends the file through `X-Accel-Redirect` instead of Flask.

## Special cases

| Case | Behaviour |
|------|-----------|
| Anonymous visitor | Sent to the login page. No policy is asked |
| Inactive account | 403, even when a policy would answer True |
| Several prefixes match | Asked from the longest to the shortest, and the first answer that is not `None` decides |
| The same prefix registered twice | The later policy replaces the earlier one, with a warning in the log |
| A prefix without the blueprint and a dot | `register_access_policy` raises `ValueError` |
| A policy raises | The request is refused with 403 and the error is logged |
| A view with only `login_required` | Policies are not asked. Gate it with `role_required` first |
| Two `role_required` stacked on one view | Both are asked, so only the roles they share get in, and `required_roles(view)` returns those |
| Tests of a feature's own gate | Use the `no_access_policies` fixture, or `with isolated_access_policies():`. Policies other features registered at startup come back when the test ends. The registry belongs to the process, not to one app |

## See also

- [Extension points](/foundations/extensibility/extension-points)
- [Signals](/framework/signals), for vetoing an action instead of a screen
