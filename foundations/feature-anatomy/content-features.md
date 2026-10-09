---
layout: default
title: Content features
parent: Feature anatomy
grand_parent: Foundations
permalink: /foundations/feature-anatomy/content-features
nav_order: 5
---

# Content features
{: .no_toc }

A content feature is a real domain feature that owns its own model and table (events, team, projects, tools) and renders public pages from it.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## What is a content feature?

A **content feature** is a `full` archetype (see [Archetypes](/foundations/feature-anatomy/archetypes)) whose job is to own one **content type** and surface it on the public site. It bundles everything for that type, including a model and table, a repository and service, public routes that render themed templates, admin screens of its own for back-office CRUD, and a seeder.

The canonical example is `splent_feature_events`. The rest of this page walks through it file by file.

### One content type, one feature
{: .text-purple-000 }

The most important rule is that **each content type is its own feature.** Events, team members, projects and tools are four separate features (`splent_feature_events`, `splent_feature_team`, …), each with its own table.

SPLENT deliberately does **not** model content as a single generic "collection" or WordPress-style custom-post-type table where everything shares one polymorphic row. Instead, SPLENT works as follows.

- Each type has a **typed model** (`Event`, with `speaker`, `room`, `starts_at` …). No `meta` blob, no string keys.
- A type is **shared across products** by *installing the feature* into each product that needs it, not by copying rows between databases.
- You compose a site by **selecting features**, the same way you select any other capability in the SPL.

This keeps every content type strongly typed, independently versioned, and independently installable.

---

## The model

`models.py` defines a normal SQLAlchemy model on `splent_framework.db.db`. The columns are the real fields of the domain, not a generic key/value bag.

```python
from datetime import datetime  # noqa: F401 — used by seeders/migrations

from splent_framework.db import db


class Event(db.Model):
    """An event/activity: a talk, workshop, competition or ceremony."""

    __tablename__ = "event"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), nullable=False, unique=True, index=True)
    kind = db.Column(db.String(64), default="talk")  # talk|workshop|competition|ceremony
    summary = db.Column(db.Text, default="")
    description = db.Column(db.Text, default="")      # rich text / HTML
    speaker = db.Column(db.String(255), default="")
    room = db.Column(db.String(128), default="")
    starts_at = db.Column(db.DateTime)
    ends_at = db.Column(db.DateTime)
    image = db.Column(db.String(512), default="")
    link = db.Column(db.String(512), default="")
    published = db.Column(db.Boolean, default=True)
    order = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"Event<{self.slug}>"
```

A few conventions are worth copying.

- A unique, indexed **`slug`** drives clean public URLs (`/events/<slug>`).
- A **`published`** flag lets editors hide drafts from the public site.
- An **`order`** column gives editors manual control over listing order.

---

## The repository

`repositories.py` extends `BaseRepository` and adds the queries this content type needs.

```python
from __future__ import annotations

from splent_io.splent_feature_events.models import Event
from splent_framework.repositories.BaseRepository import BaseRepository


class EventsRepository(BaseRepository):
    def __init__(self):
        super().__init__(Event)

    def list_published(self) -> list[Event]:
        return (
            Event.query.filter_by(published=True)
            .order_by(Event.order.asc(), Event.starts_at.asc())
            .all()
        )

    def get_by_slug(self, slug: str) -> Event | None:
        return Event.query.filter_by(slug=slug).first()
```

{: .warning }
> **Always start the file with `from __future__ import annotations`.**
> `BaseRepository` defines a method named `list()`. Inside a class that inherits it, the bare name `list` resolves to that *method*, not the built-in, so an annotation like `-> list[Event]` would try to subscript the method and blow up. With `from __future__ import annotations`, all annotations become strings (PEP 563) and are never evaluated at definition time, so `list[Event]` is safe. Add this import to **every** repository.

---

## The service

`services.py` extends `BaseService` and is the only layer routes are allowed to talk to. It delegates to the repository and is what gets registered in the service locator.

```python
from splent_io.splent_feature_events.repositories import EventsRepository
from splent_framework.services.BaseService import BaseService


class EventsService(BaseService):
    def __init__(self):
        super().__init__(EventsRepository())

    def list_published(self):
        return self.repository.list_published()

    def get_by_slug(self, slug: str):
        return self.repository.get_by_slug(slug)
```

---

## Public routes

A content feature is **public-facing**. Its routes render templates that extend the theme's `public_base.html`. They are resolved through the service locator with `service_proxy`, never by importing the service class directly.

```python
from flask import abort, render_template

from splent_io.splent_feature_events import events_bp
from splent_framework.services.service_locator import service_proxy

events_service = service_proxy("EventsService")


@events_bp.route("/events", methods=["GET"])
def index():
    events = events_service.list_published()
    return render_template("events/list.html", events=events)


@events_bp.route("/events/<slug>", methods=["GET"])
def detail(slug):
    event = events_service.get_by_slug(slug)
    if event is None:
        abort(404)
    return render_template("events/detail.html", event=event)
```

The typical pair of routes is a **list** (`/events`) and a **detail** (`/events/<slug>`).

---

## Templates extend the theme

Templates live under `templates/<type>/` and {% raw %}`{% extends "public_base.html" %}`{% endraw %}, the base layout provided by the **`theme`** feature. Nothing in the contract records that pairing, because template inheritance is not something the contract generator sees (see the contract below). The templates rely on the theme's blocks (`title`, `hero`, `content`), the `render_block()` helper, and the `_()` translation helper.

Here is `templates/events/list.html`.

{% raw %}
```jinja
{% extends "public_base.html" %}

{% block title %}Events — {{ SPLENT_APP }}{% endblock %}

{% block hero %}
    {{ render_block('hero', eyebrow=_('Programme'), title=_('Events'),
                    subtitle=_('Talks, workshops and competitions.')) }}
{% endblock %}

{% block content %}
<div class="container section">
    <div class="card-grid">
        {% for e in events %}
        <a class="card" href="{{ url_for('events.detail', slug=e.slug) }}">
            {% if e.image %}<img class="card__img" src="{{ e.image }}" alt="">{% endif %}
            <span class="badge">{{ e.kind }}</span>
            <h3 class="card__title">{{ e.title }}</h3>
            {% if e.summary %}<p class="card__text">{{ e.summary }}</p>{% endif %}
        </a>
        {% else %}
        <p class="card__text">{{ _('No events yet.') }}</p>
        {% endfor %}
    </div>
</div>
{% endblock %}
```
{% endraw %}

`templates/events/detail.html` does the same for a single record, using the theme's `hero` block and a `prose` container for the rich-text `description`.

{% raw %}
```jinja
{% extends "public_base.html" %}

{% block hero %}
    {{ render_block('hero', eyebrow=event.kind, title=event.title, subtitle=event.summary) }}
{% endblock %}

{% block content %}
<article class="container section">
    <div class="prose">{{ event.description | safe }}</div>
    <p><a href="{{ url_for('events.index') }}">← {{ _('Back to events') }}</a></p>
</article>
{% endblock %}
```
{% endraw %}

Because the page styling comes from the theme, the **same content feature looks native in any product** that installs it. The product's theme decides the visual identity.

---

## Admin screens of its own

Public routes are read-only. Editors manage content through the admin panel (the wp-admin-style back-office). The shipped content features (`events`, `team`, `projects`, `tools`, `about`) do not use the generic [admin resource registry](/foundations/extensibility/admin-resources). Each ships its own admin screens under `/admin/<type>`, the WordPress-plugin pattern, and adds a link to them through the `layout.authenticated_sidebar` hook. The registry stays available for a feature that would rather have the `admin` feature render its screens, but no shipped feature calls `register_admin_resource` today.

Here is `__init__.py`, trimmed to what every content feature has.

```python
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.nav.nav_registry import register_nav_item
from splent_framework.services.service_locator import register_service

from splent_io.splent_feature_events.services import EventsService

events_bp = create_blueprint(__name__)


def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    # Events are managed through their OWN custom admin screens (routes.py
    # and hooks.py), the WordPress-plugin pattern, instead of the generic
    # admin resource, so it does not call register_admin_resource.
    register_service(app, "EventsService", EventsService)
    label = app.config.get("EVENTS_NAV_LABEL", "") or "Events"
    register_nav_item(key="events", label=label, href="/events", order=10)
    # Public event-detail stylesheet (token-driven; styled by the active skin).
    register_asset(
        "css", "events.assets", order=100, subfolder="css", filename="events.css"
    )
```

`init_feature` binds the service into the locator with `register_service(app, "EventsService", EventsService)`, which is what makes `service_proxy("EventsService")` resolve, and registers the public nav entry and the feature's stylesheet. The real file also calls `register_settings` to expose two editorial settings in the admin panel (see [Feature settings](/foundations/feature-settings)).

The admin screens are plain routes in `routes.py`, behind `@login_required`, rendering templates under `templates/events/admin/` that extend `base_template.html`, the product's admin shell. The list screen and the create screen look like this.

```python
@events_bp.route("/admin/events", methods=["GET"])
@login_required
def admin_index():
    return render_template(
        "events/admin/list.html",
        groups=_ordered_groups(),
        known_groups=_known_groups(),
    )


@events_bp.route("/admin/events/new", methods=["GET", "POST"])
@login_required
def admin_new():
    if request.method == "POST":
        data = _form_to_data(request.form)
        if not data["title"]:
            flash("Title is required.", "danger")
            return redirect(url_for("events.admin_new"))
        data["slug"] = _unique_slug(data["title"])
        db.session.add(Event(**data))
        db.session.commit()
        flash(f"Added {data['title']}.", "success")
        return redirect(url_for("events.admin_index"))
    return render_template(
        "events/admin/form.html", event=None, known_groups=_known_groups()
    )
```

`/admin/events/<int:event_id>/edit`, `/admin/events/<int:event_id>/move` and `/admin/events/<int:event_id>/delete` complete the set. `_form_to_data` builds the saved data by iterating `Event.__table__.columns`, so a column a refiner adds to the model is persisted by the same route with no change here. That is how [editions](/foundations/extensibility/refinement#shipped-example-of-editions-refining-events) gets its edition selector saved. The selector itself reaches the form through the `events.admin.form.fields` slot, which `admin/form.html` renders with `hook(event)`.

The link in the admin sidebar comes from `hooks.py`.

```python
def events_admin_link():
    """Sidebar entry for the Events management screen (the WP-plugin pattern)."""
    active = (
        "active"
        if request.endpoint and request.endpoint.startswith("events.admin")
        else ""
    )
    return (
        f'<li class="sidebar-item {active}">'
        f'<a class="sidebar-link" href="{url_for("events.admin_index")}">'
        '<i class="align-middle" data-feather="calendar"></i> '
        '<span class="align-middle">Events</span>'
        "</a>"
        "</li>"
    )


register_template_hook("layout.authenticated_sidebar", events_admin_link)
```

---

## Seeders

A `BaseSeeder` ships demo content so a freshly derived product has something to show immediately. The seeder constructs real model instances and hands them to `self.seed()`.

Here is `seeders.py`.

```python
from datetime import datetime

from splent_framework.seeders.BaseSeeder import BaseSeeder

from splent_io.splent_feature_events.models import Event


class EventsSeeder(BaseSeeder):
    def run(self):
        self.seed(
            [
                Event(
                    slug="opening-ceremony", title="Opening Ceremony", kind="ceremony",
                    room="Salón de Actos", order=1, starts_at=datetime(2025, 11, 4, 9, 0),
                    summary="Kick-off of InnoSoft Days XIII at the ETSII.",
                    description="<p>Welcome to three days of talks, workshops, "
                                "competitions and fun.</p>",
                ),
                Event(
                    slug="ai-testing", title="New Ways to Test Software using AI", kind="talk",
                    room="Aula 0.1", order=2, starts_at=datetime(2025, 11, 4, 10, 0),
                    speaker="Andreas Zeller", link="https://andreas-zeller.info",
                    summary="Keynote on AI-assisted software testing.",
                ),
            ]
        )
```

---

## The pyproject contract

The feature contract in `pyproject.toml` is what makes a content feature composable. `check:contracts`, `product:validate` and the pre-flight of `product:derive` validate it. The contract is generated from the source by `splent feature:contract --write`, so it records what the code does rather than what the author remembers. This is the contract of `events`.

```toml
[tool.splent.contract]
description = "Events (talks, workshops, competitions and ceremonies) with public list/detail and admin CRUD"
archetype = "full"

[tool.splent.contract.provides]
routes     = ["/admin/events", "/admin/events/<int:event_id>/delete", "/admin/events/<int:event_id>/edit", "/admin/events/<int:event_id>/move", "/admin/events/new", "/events", "/events/<slug>"]
blueprints = ["events_bp"]
models     = ["Event"]
commands   = ["hello"]
hooks      = ["home.section", "layout.authenticated_sidebar"]
services   = ["EventsService"]
signals    = []
translations = ["en", "es"]
docker     = []

[tool.splent.contract.requires]
features = ["media"]
features_optional = ["team"]
env_vars = ["EVENTS_NAV_LABEL", "EVENTS_SHOW_PAST"]
signals  = []

[tool.splent.contract.extensible]
services  = ["EventsService"]
templates = ["events/admin/form.html", "events/admin/list.html", "events/detail.html", "events/hooks/home_section.html", "events/index.html", "events/list.html"]
models    = ["Event"]
hooks     = ["events.admin.form.fields", "events.admin.list.actions", "events.admin.list.event_meta", "events.detail.before_meta", "events.list.content", "events.list.hero", "events.list.title", "home.section", "layout.authenticated_sidebar"]
routes    = true
```

Some key points are worth noting.

- **`provides.routes`** and **`provides.models`** declare the public and admin surface and the `Event` table the feature introduces.
- **`requires.features = ["media"]`** is inferred from the seeder, which imports `MediaService` to store the seed posters. **`features_optional = ["team"]`** comes from a `service_proxy("TeamService")` call wrapped in `try`, the idiom for a feature that is used when installed and ignored when not. Here it resolves a speaker to a team member.
- **Extending `public_base.html` is not a dependency the generator can see.** It reads imports and `service_proxy` calls, not template inheritance, so nothing here names the `theme` feature that ships the base layout. A dependency that must be enforced and that static analysis cannot find goes in `requires.features_manual`, which survives regeneration (`team` declares `media` there).
- **`extensible.templates`** lists the templates a refiner may override, and **`extensible.hooks`** the slots the feature opens or fills. `events` opens seven slots on its list, detail and admin pages, and `editions` adds the current edition's programme, the edition of each event and the edition selector through them, without overriding any template. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose#worked-example-of-events-and-editions).

---

## Checklist

To build a new content feature (say, `team`), copy the events shape.

1. **Model**. A typed `Team` model with its own `__tablename__`, a unique indexed `slug`, `published` and `order`.
2. **Repository**. Extends `BaseRepository`; **start the file with `from __future__ import annotations`**; add `list_published()` / `get_by_slug()`.
3. **Service**. Extends `BaseService`, delegates to the repository.
4. **Routes**. Public `index` + `detail`, resolved via `service_proxy`, rendering templates. Admin `list`, `new`, `edit` and `delete` under `/admin/team`, behind `@login_required`.
5. **Templates**. Public ones under `templates/team/`, extending `public_base.html`. Admin ones under `templates/team/admin/`, extending `base_template.html`.
6. **`init_feature`** and **`hooks.py`**. Call `register_service(...)` and `register_nav_item(...)`, and register a `layout.authenticated_sidebar` hook for the admin link.
7. **Seeder**. A `BaseSeeder` with a few real records.
8. **Contract**. Run `splent feature:contract --write` and read what it inferred. Put in `requires.features_manual` anything static analysis cannot see.

---

## See also

- [Archetypes](/foundations/feature-anatomy/archetypes). Content features are the `full` archetype
- [Feature contract](/foundations/feature-anatomy/contract). The `pyproject.toml` `[tool.splent.contract]` block
- [Directory structure](/foundations/feature-anatomy/directory-structure). Where each file lives
