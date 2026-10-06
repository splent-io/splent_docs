---
layout: default
title: Command index
parent: SPLENT CLI
permalink: /cli/commands
nav_order: -1
---

# Command index
{: .no_toc }

Every `splent` command in alphabetical order, {{ site.data.command_index.count }} in all. Each name links to its reference page.
{: .fs-4 .fw-300 }

{% for group in site.data.command_index.commands %}[{{ group.letter }}](#{{ group.letter | downcase }}){% unless forloop.last %} · {% endunless %}{% endfor %} · [Make targets](#make-targets)

This list is built from the reference pages, so it always matches them. To find the commands for one task, such as setting up a product or releasing a feature, browse the sections in the sidebar instead.

---
{% for group in site.data.command_index.commands %}
## {{ group.letter }}

| Command | What it does |
|---------|--------------|
{% for command in group.commands -%}
| [`{{ command.name }}`]({{ command.url | relative_url }}) | {{ command.summary }} |
{% endfor %}
{% endfor %}
---

## Make targets

These are plain `make` targets. They run on the host, before you are inside the CLI container. See [Manage](/cli/manage) for when to use each one.

| Target | What it does |
|--------|--------------|
{% for target in site.data.command_index.make_targets -%}
| [`{{ target.name }}`]({{ target.url | relative_url }}) | {{ target.summary }} |
{% endfor %}
