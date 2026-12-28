---
layout: default
title: feature:security
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/security
nav_order: 12
---

# feature:security
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:security` finds the lines of a feature open to an SQL injection or an XSS, and the template code the Content-Security-Policy blocks.

```bash
splent feature:security notes
```

```
  Security scan (SQL and XSS sinks)

  splent_feature_notes
    routes.py:42 [sql-from-string] text() takes SQL built with an f-string
      Bind the values, text("... WHERE id = :id").bindparams(id=value), or use the ORM.
    templates/notes/index.html:18 [inline-handler] <button onclick=> runs inline code, which the Content-Security-Policy blocks
      Bind the handler in the feature's JavaScript with addEventListener, and find the element by a data- attribute.

  ❌ 2 finding(s) in 1 of 1 feature.
```

| You want to scan | Command |
|------------------|---------|
| One feature, or several | `splent feature:security notes profile` |
| Every editable feature at the workspace root | `splent feature:security` |
| Every feature of a product | [`splent product:validate`](/cli/product/validate#phase-8-security) |

It exits 0 when there is nothing to fix and 1 when there is. [`feature:release`](/cli/feature/release#security) refuses a feature that fails it.

---

## Rules

{% raw %}
| Rule | Finding |
|------|---------|
| `sql-from-string` | The SQL of `text()`, `execute()`, `exec_driver_sql()` or `literal_column()`, or a string given to `filter()`, `where()`, `order_by()` or `having()`, built with an f-string, `%`, `+` or `format()` from a value that is not a literal |
| `markup-from-string` | `Markup()` of a string built that way from a value not wrapped in `escape()` |
| `template-from-string` | `render_template_string()` of a template that is not a literal |
| `autoescape-off` | `{% autoescape false %}` |
| `inline-handler` | An event handler attribute, such as `onclick=` or `onsubmit=` |
| `inline-script` | A `<script>` with code and no `src` or `nonce`. A data block, such as `type="application/json"` or `type="application/ld+json"`, is fine |
| `javascript-url` | An `href`, `src`, `action` or `formaction` that starts with `javascript:` |
{% endraw %}

Literals, module-level constants, a pick from a constant mapping and local names only ever bound to one of those are fine. A parameter passed through as it is is not reported.

---

## Fixing SQL

Send values as bound parameters, or use the ORM.

```python
# Refused
db.session.execute(text(f"SELECT id FROM notes WHERE title = '{title}'"))

# Fine
db.session.execute(
    text("SELECT id FROM notes WHERE title = :title"), {"title": title}
)
Note.query.filter(Note.title == title)
```

To sort by what the request asks, give `sort_by` the columns it may pick. To search inside a column, use `contains`, which takes the request's `%` and `_` as plain characters.

```python
from splent_framework.security import contains, sort_by

notes = sort_by(
    Note.query,
    request.args.get("sort"),
    {"title": Note.title, "created": Note.created_at},
)
notes = notes.filter(contains(Note.title, request.args.get("q", "")))
```

A table or column name may come from a constant, a model's `__tablename__` or a mapping your code fixes.

```python
TABLE = "notes"
db.session.execute(text(f"SELECT COUNT(*) FROM {TABLE}"))
```

---

## Fixing HTML built in Python

Use `Markup(...).format()`, which escapes each value, or wrap each value in `escape()`.

```python
# Refused
return Markup(f'<a href="{url}">{name}</a>')

# Fine
return Markup('<a href="{}">{}</a>').format(url, name)
return Markup(f'<a href="{escape(url)}">{escape(name)}</a>')
```

Move a template you render from a string to `templates/`, and use `render_template()`.

---

## Fixing a template

Move the code to the feature's JavaScript, and find the element by a `data-` attribute.

{% raw %}
```html
<!-- Refused -->
<button onclick="archive({{ note.id }})">Archive</button>
<a href="javascript:void(0)" class="more">More</a>

<!-- Fine -->
<button type="button" data-archive="{{ note.id }}">Archive</button>
<button type="button" class="more">More</button>
```
{% endraw %}

A `<script>` that must stay inline takes the request's nonce, and data for the page goes in a JSON block.

{% raw %}
```html
<script nonce="{{ csp_nonce() }}">document.documentElement.dataset.theme = "dark";</script>
<script type="application/json" id="notes-config">{{ config | tojson }}</script>
```
{% endraw %}

Never turn escaping off with `autoescape false`. Build HTML as `Markup` in Python. `| safe` cleans any other string as rich text.

---

## Marking a reviewed exception

If you reviewed a line and it is safe, say so on that line with the rule's name. Separate several rules with commas.

{% raw %}
```python
conn.execute(text(f"DROP TABLE {quote(name)}"))  # splent: allow sql-from-string
```

```html
<a href="javascript:history.back()">Back</a>{# splent: allow javascript-url #}
```
{% endraw %}

| In | The comment goes on |
|----|---------------------|
| Python | Any line of the statement. Of an `if`, `with` or `def`, only the first |
| A template | The same line, or the line where the tag starts |

---

## Reference

| Argument | Description |
|----------|-------------|
| `FEATURE_IDENTIFIERS` | Short names (`notes`) or package names (`splent_feature_notes`), each optionally under a namespace (`splent-io/notes`) or with `@<version>`. None scans every editable feature at the workspace root |

It reads the working copy at the workspace root first, then a snapshot in `.splent_cache`. In the package it reads every `.py` file, and the `.html`, `.j2`, `.xml` and `.svg` files under `templates/`. Tests, and files that do not parse, are left out.

| Message | Meaning |
|---------|---------|
| `Feature '<id>' not found at the workspace root or in .splent_cache.` | No copy to read. Exits 1 |

---

## See also

- [`product:validate`](/cli/product/validate#fixing-a-security-finding) explains how to fix a finding in a product.
- [`feature:test`](/cli/feature/test) runs the feature's tests.
