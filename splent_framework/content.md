---
layout: default
title: Content helpers
parent: SPLENT Framework
permalink: /framework/content
nav_order: 18
---

# Content helpers
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Helpers for features that publish things, such as posts, events or pages.

| You want | Use |
|----------|-----|
| A unique slug for an item | [`unique_slug`](#giving-an-item-a-slug) |
| Drafts only the panel's people can see | [`public_or_preview`](#previewing-a-draft) |
| A list in numbered pages | [`page_of` and `pager`](#paging-a-list) |
| Your pages in `/sitemap.xml` | [`register_sitemap`](#adding-pages-to-the-sitemap) |
| A short plain-text summary | [`summary`](#writing-a-summary) |
| Screens to add, edit and delete items | [`Panel`](/framework/admin-screens) |
| A safe number from a form | [`form_int`](#reading-a-number-from-a-form) |

---

## Giving an item a slug

```python
from splent_framework.content import unique_slug

unique_slug(Post, "Jesús Moreno León")    # "jesus-moreno-leon"
unique_slug(Post, "Welcome")              # "welcome-2" while another post is "welcome"
```

Pass `exclude_id` when you rename an item, so it may keep its own slug. Any other keyword narrows where the slug must be unique.

```python
page.slug = unique_slug(Page, title, exclude_id=page.id, course_id=course.id)
```

If you look items up through a repository, pass `taken`, a function that says whether a slug is in use.

```python
slug = unique_slug(value=title, taken=posts_repository.slug_exists)
```

| Option | Default | Means |
|--------|---------|-------|
| `field` | `"slug"` | The column that holds the slug |
| `fallback` | `"item"` | The slug of a title with nothing to keep, such as `"¡¿?!"` |

---

## Previewing a draft

```python
from splent_framework.content import public_or_preview


@events_bp.route("/events/<slug>")
def show(slug):
    event = events_service.by_slug(slug)
    event = public_or_preview(
        event,
        event is not None and event.published,
        endpoint="events.admin_index",
        notice=_("This event is a draft. Only the people who manage events see it."),
    )
    return render_template("events/show.html", event=event)
```

| Who opens a draft | Gets |
|-------------------|------|
| A visitor | 404 |
| An account that may open the panel screen `endpoint`, its [access policies](/framework/access-control#access-policies) included | The page, with the notice flashed as a warning |

A missing item, `None`, is a 404 for everyone. Pass `view_args` when the panel screen takes arguments, and `roles` for other roles than `PANEL_ROLES`.

---

## Paging a list

```python
from splent_framework.pages import page_of


@notes_bp.route("/admin/notes")
def admin_index():
    page = page_of(Note.query.order_by(Note.created_at.desc(), Note.id.desc()))
    return render_template("notes/admin/list.html", page=page)
```

{% raw %}
```html
{% for note in page.items %}
  <tr><td>{{ note.title }}</td></tr>
{% endfor %}
{{ pager(page) }}
```
{% endraw %}

Order by columns that end in a unique one, as above, or rows can move between pages.

`page_of` reads `page` and `per_page` from the request. A page that is not a number is the first, and one past the end is the last. `per_page` is 25 by default and goes from 1 to 100.

`pager` draws Bootstrap's pagination in the page's language and keeps the request's other arguments, such as a search. A list of one page draws nothing.

| `page` attribute | Holds |
|------------------|-------|
| `items` | The rows of this page |
| `page`, `pages` | This page's number and how many there are |
| `per_page`, `total` | The size of a page and the rows in all |
| `first`, `last` | The positions of the first and last row shown, from 1 |
| `has_prev`, `has_next` | Whether there is a page before or after |
| `url(number)` | This address on another page |

For an API, [page by cursor](/framework/http-apis#paging-a-list).

---

## Adding pages to the sitemap

```python
from splent_framework.sitemap import register_sitemap
from splent_framework.urls import external_url_for


def init_feature(app):
    register_sitemap(app, "notes", public_entries)


def public_entries():
    yield external_url_for("notes.index"), None
    for note in notes_service.public_notes():
        yield external_url_for("notes.show", slug=note.slug), note.updated_at
```

`/sitemap.xml` has the entries of every feature, and `/sitemap/notes.xml` only yours. Each entry is an absolute address and when it last changed, a date, a datetime or `None`.

- List only what an anonymous visitor can open. Crawlers keep a sitemap for days.
- A provider that fails is logged and left out.
- A sitemap holds at most 50,000 addresses. The rest are left out with a warning.
- A route of your own at `/sitemap.xml` wins over the framework's.
- `has_sitemap()` tells a `robots.txt` whether there is a sitemap to point at.

---

## Writing a summary

{% raw %}
```html
<meta name="description" content="{{ post.content | summary }}">
<p class="card-text">{{ post.content | summary(80) }}</p>
```
{% endraw %}

`summary` turns HTML or Markdown into plain text and cuts it at a word within 160 characters, or the length you pass, with an ellipsis. In Python, import it from `splent_framework.utils.text`.

---

## Reading a number from a form

```python
from splent_framework.utils.form_helpers import form_int

position = form_int(request.form, "position", default=0, low=0, high=100)
```

A missing value, or one that is not a whole number, gives the default. The result always stays between `low` and `high`.

---

## Reference

| Call | Signature |
|------|-----------|
| `unique_slug` | `unique_slug(model=None, value="", exclude_id=None, *, field="slug", fallback="item", taken=None, **scope)` |
| `public_or_preview` | `public_or_preview(item, published, *, endpoint, notice, view_args=None, roles=PANEL_ROLES)` |
| `page_of` | `page_of(query, per_page=None, page=None, most=100)` |
| `pager` | `pager(page, label=None)`, a template global. `label` names the navigation for screen readers |
| `register_sitemap` | `register_sitemap(app, name, entries)` |
| `has_sitemap` | `has_sitemap(app=None)` |
| `summary` | `summary(value, length=160)`, a template filter |
| `form_int` | `form_int(form, key, default=0, low=None, high=None)` |
