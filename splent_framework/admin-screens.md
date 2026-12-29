---
layout: default
title: Admin screens
parent: SPLENT Framework
permalink: /framework/admin-screens
nav_order: 19
---

# Admin screens
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`Panel` lists, adds, edits, regroups and deletes the items of a model. Your feature keeps its routes and its templates.

| You want | Go to |
|----------|-------|
| The five screens | [Writing the routes](#writing-the-routes) |
| The variables each template gets | [Writing the templates](#writing-the-templates) |
| To refuse a value | [Checking what is saved](#checking-what-is-saved) |
| A list split by status or kind | [Grouping the list](#grouping-the-list) |
| A form with more than one field per column | [Reading the form your way](#reading-the-form-your-way) |

---

## Writing the routes

```python
from splent_framework.admin import Panel
from splent_framework.decorators.decorators import role_required
from splent_framework.roles import PANEL_ROLES

panel = Panel(projects_bp, Project, group="status", groups=["active", "past"])
admin = projects_bp.group("/admin/projects", role_required(*PANEL_ROLES))


@admin.get("")
def admin_index():
    return panel.index()


@admin.route("/new", methods=["GET", "POST"])
def admin_new():
    return panel.new()


@admin.route("/<int:project_id>/edit", methods=["GET", "POST"])
def admin_edit(project_id):
    return panel.edit(project_id)


@admin.post("/<int:project_id>/move")
def admin_move(project_id):
    return panel.move(project_id)


@admin.post("/<int:project_id>/delete")
def admin_delete(project_id):
    return panel.delete(project_id)
```

- The panel does not check who is asking. Put `role_required` on the group.
- Name the list's view `admin_index`. The other screens go back to it.
- `move` is only for a panel with a `group`.
- After a change the reader sees `Added X.`, `Updated X.`, `Moved X to Y.` or `Removed X.`, in their language.
- If the model has a `slug`, the panel makes it from the title, and again when the title changes.

---

## Writing the templates

The panel draws `<blueprint>/admin/list.html` and `<blueprint>/admin/form.html`.

| Template | Variable | Holds |
|----------|----------|-------|
| List, with a `group` | `groups` | The items by group |
| List, without one | `projects` | The items. The name is the item's with an `s` |
| Form | `project` | The item being edited, `None` for a new one |
| Form | `submitted` | What was typed, after a refused save |
| Both, with a `group` | `known_groups` | The groups to offer |

Fill the fields from `submitted` when there is one, so nobody types a form twice.

{% raw %}
```html
{% set values = submitted or project %}

{{ flashes() }}

<form method="POST">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <input name="title" required value="{{ values.title if values else '' }}">
  <input name="starts_on" type="date" value="{{ values.starts_on or '' if values else '' }}">
</form>
```
{% endraw %}

In the list, [`delete_button`](/framework/template-system#drawing-notices-and-delete-buttons) draws the button that removes an item.

{% raw %}
```html
{{ delete_button(url_for('projects.admin_delete', project_id=project.id), project.title) }}
```
{% endraw %}

Any keyword you pass to `index`, `new` or `edit` reaches the template too.

```python
return panel.edit(partner_id, media=images())
```

---

## Checking what is saved

`check` receives the values by column name and returns the reasons they cannot be saved.

```python
def address_errors(values):
    if not is_safe_url(values.get("link")):
        return [_("The link must start with http:// or https://.")]
    return []


panel = Panel(projects_bp, Project, check=address_errors)
```

A refused save changes nothing, answers 400 and brings the form back with the reasons and what was typed. The panel itself refuses an empty title, a text longer than its column, and a number or a date that is not one.

| The form sends | The panel saves |
|----------------|-----------------|
| A field with a value | The value, as the column's type |
| An empty text | `""` |
| An empty number or date | The column's default, or `None` |
| No field for a column | Nothing. The column keeps its value |
| No checkbox for a boolean column | `False` |

The form can set any column of the model except `id` and `slug`. Name in `readonly` the ones it must not touch, such as the author or a boolean the form does not show.

---

## Grouping the list

```python
panel = Panel(events_bp, Event, group="kind", groups=["talk", "workshop"])
```

`groups` come first, in that order, followed by any other value the items have. An item without a group is listed under `ungrouped`, which is the column's default unless you pass it.

---

## Reading the form your way

Extend `read` when a field is not a column, such as a relationship.

```python
class MemberPanel(Panel):
    def read(self, form):
        values, errors = super().read(form)
        ids = form.getlist("roles", type=int)
        values["roles"] = Role.query.filter(Role.id.in_(ids)).all()
        return values, errors


panel = MemberPanel(team_bp, TeamMember, item="member", title="name")
```

A `datetime-local` field is read as the site's wall clock and kept in UTC, so write it back with the [`datetime_field`](/framework/site#asking-for-a-moment-in-a-form) filter. To keep the time as typed, pass `moment=datetime.fromisoformat`.

---

## Reference

`Panel(blueprint, model, **options)`

| Option | Default | Means |
|--------|---------|-------|
| `item` | The model's name in lower case | What the templates call an item |
| `title` | `"title"` | The column that names an item |
| `required` | `True` | Whether the title may not be empty |
| `order` | `("order", title)` | The columns the list is sorted by. `"-published_at"` puts the latest first |
| `group` | `None` | The column that splits the list |
| `groups` | `()` | The groups offered first |
| `ungrouped` | The column's default | The group of an item without one |
| `check` | `None` | A function that returns why the values cannot be saved |
| `readonly` | `()` | Columns the form never sets |
| `moment` | [`from_field`](/framework/site#asking-for-a-moment-in-a-form) | How a `datetime-local` field is read |

| Method | Returns |
|--------|---------|
| `index(**context)`, `new(**context)`, `edit(id, **context)` | A page, or the redirect after saving |
| `move(id)`, `delete(id)` | The redirect to the list |
| `items()` | Every item, in order |
| `grouped()`, `known_groups()` | The items by group, and the groups there are |
| `read(form)` | The values by column and the reasons they cannot be saved |
| `saved(item)` | The answer to a save, the redirect to the list. Extend it to go elsewhere |
