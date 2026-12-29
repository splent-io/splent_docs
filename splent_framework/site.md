---
layout: default
title: The site
parent: SPLENT Framework
permalink: /framework/site
nav_order: 17
---

# The site
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

These helpers tell a feature about the site it runs in, such as its name, its time and its address, and whether another feature is installed.

```python
from splent_framework.site import local_today, site_name
from splent_framework.urls import external_url_for

subject = _("A reminder from %(site)s", site=site_name())
link = external_url_for("notes.show", note_id=note.id)
overdue = note.due_on < local_today()
```

## Naming the site

```python
from splent_framework.site import site_name

site_name()   # "Example Lab"
```

`site_name()` is never empty. It takes the first of these.

1. The name stored under `site_name` in the site's settings, which an editor in the panel can change.
2. The `SITE_NAME` config key.
3. The product's name, `SPLENT_APP`.
4. The app's package.

---

## Telling the time

```python
from splent_framework.site import local_now, local_today, site_timezone

local_now()             # now, on the site's clock, with its zone
local_now(naive=True)   # the same, without the zone, for a column that keeps local time
local_today()           # the site's calendar day
site_timezone()         # ZoneInfo("UTC"), unless the product names its zone
```

Use these instead of `datetime.now()`, which is the server's clock. The zone is the product's `TIMEZONE`, `UTC` by default. A name the system does not know falls back to that default.

{: .warning }
> The `date`, `datetime` and `time_tag` template filters read a datetime without a zone as UTC and show it in the site's zone. A column you fill with `local_now(naive=True)` shows shifted through them, so keep UTC in the columns a page shows that way.

### Keeping a moment in a column

`utcnow` is now in UTC and without the zone, as a `DateTime` column gives it back, so the two compare.

```python
from splent_framework.dates import utcnow

created_at = db.Column(db.DateTime, default=utcnow)
```

### Asking for a moment in a form

A `datetime-local` field sends the time on the wall and no zone. Read it with `from_field`, which returns the UTC datetime your column keeps, and write it back with the `datetime_field` filter.

```python
from splent_framework.dates import from_field

survey.closes_at = from_field(request.form.get("closes_at"))
```

{% raw %}
```html
<input type="datetime-local" name="closes_at"
       value="{{ survey.closes_at | datetime_field }}">
```
{% endraw %}

An empty field gives `None`. Text that is not a date raises `ValueError`.

---

## Building links for mails and documents

```python
from splent_framework.urls import external_url_for

link = external_url_for("notes.show", note_id=note.id)
# "https://notes.example.org/notes/12"
```

Use `external_url_for` for a link that leaves the site, in a mail, a feed or a PDF. It is a template global too.

{% raw %}
```html
<a href="{{ external_url_for('notes.show', note_id=note.id) }}">{{ note.title }}</a>
```
{% endraw %}

{: .warning }
> Do not use `url_for(..., _external=True)` there. It takes the host from the request's `Host` header, which the client writes, so a reset link can point anywhere.

Set the site's address in the deployment's environment.

```bash
SERVER_NAME=notes.example.org
PREFERRED_URL_SCHEME=https
```

`https` is the default scheme. Behind a path prefix, name it too, as in `SERVER_NAME=https://example.org/notes`.

Without `SERVER_NAME`, links use the address the request reached. Outside a request, in a command or a task, `external_url_for` raises `RuntimeError`, so set `SERVER_NAME` wherever tasks send mail.

`site_root()` gives the address alone, and `absolute_url("/terms")` puts a path on it.

---

## Sending the reader back safely

```python
from splent_framework.urls import safe_next_url

target = safe_next_url(request.args.get("next")) or url_for("notes.index")
return redirect(target)
```

`safe_next_url` answers the `next` only when it is a path on this site. A full URL, `//elsewhere.example`, its backslash spelling, a scheme such as `javascript:` or a control character gives `None`.

---

## Linking to a page that may not be there

`has_endpoint(name)` says whether this product serves the endpoint. It is a template global too.

```python
from splent_framework.urls import has_endpoint

if has_endpoint("reviews.index"):
    links.append(url_for("reviews.index"))
```

{% raw %}
```html
{% if has_endpoint("reviews.index") %}
  <a href="{{ url_for('reviews.index') }}">{{ _("Reviews") }}</a>
{% endif %}
```
{% endraw %}

The contract scan reads such a link as an [optional dependency](/cli/feature/contract#links-under-has_endpoint).

---

## Using another feature when it is there

```python
from splent_framework.optional import optional_attr, optional_module

reviews = optional_module("splent_io.splent_feature_reviews.services")
if reviews is not None:
    reviews.ReviewsService().count_for(item)

register_badge = optional_attr("splent_io.splent_feature_reviews.badges", "register_badge")
```

`optional_module` answers the module, or `None` when its feature is not installed. `optional_attr` answers one name of it, or the `default` you pass, which also covers an older release that lacks the name. A module that is installed but fails while importing still raises.

{: .note }
> The contract scan does not see these calls. List the feature under `requires.features_optional` in your `pyproject.toml` yourself, and the scan keeps the entry.

---

## Choosing who manages a screen

```python
from splent_framework.decorators.decorators import role_required
from splent_framework.roles import PANEL_ROLES


@notes_bp.route("/admin/notes")
@role_required(*PANEL_ROLES)
def admin_index():
    ...
```

| Constant | Roles | For |
|----------|-------|-----|
| `PANEL_ROLES` | `("admin", "staff")` | The site's content, which the people who run it edit day to day |
| `ADMIN_ROLES` | `("admin",)` | The site itself, its appearance, accounts, keys and settings |

[Access control](/framework/access-control) explains gates, links and policies.

---

## Reference

| Call | Answers |
|------|---------|
| `site_name(app=None)` | The site's name, never empty |
| `site_timezone(app=None)` | The product's `ZoneInfo` |
| `local_now(naive=False)`, `local_today()` | Now and today on the site's clock |
| `utcnow()` | Now, as a `DateTime` column keeps it. In `splent_framework.dates` |
| `from_field(text)`, `to_field(value)` | A `datetime-local` field to a UTC datetime, and back. In `splent_framework.dates` |
| `site_root()` | The site's address, without a trailing slash |
| `absolute_url(path)` | `path` on that address |
| `external_url_for(endpoint, **values)` | `url_for` on that address |
| `safe_next_url(candidate)` | The path, or `None` |
| `has_endpoint(name)` | Whether the product serves `name` |
| `optional_module(name)`, `optional_attr(name, attr, default=None)` | The module or name, or `None` |

| Setting | Default | Read from |
|---------|---------|-----------|
| `SITE_NAME` | (none) | The app's config |
| `TIMEZONE` | `UTC` | The product's `[tool.splent.config]` or the environment |
| `SERVER_NAME` | (none) | The environment only, so it never binds Flask's routing to a host |
| `PREFERRED_URL_SCHEME` | `https` | The environment |
| `SPLENT_SITE_SERVER_NAME` | (none) | The app's config, when the environment has no `SERVER_NAME` |
