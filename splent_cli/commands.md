---
layout: default
title: Command index
parent: SPLENT CLI
permalink: /cli/commands
nav_order: -1
---

# Command index
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Every `splent` command in alphabetical order, {{ site.data.command_index.count }} in all. To find the commands for one task, browse the sections in the sidebar.
{: .fs-4 .fw-300 }

{% for group in site.data.command_index.commands %}[{{ group.letter }}](#{{ group.letter | downcase }}){% unless forloop.last %} · {% endunless %}{% endfor %} · [Make targets](#make-targets)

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

These run on the host, outside the CLI container. See [Manage](/cli/manage).

| Target | What it does |
|--------|--------------|
{% for target in site.data.command_index.make_targets -%}
| [`{{ target.name }}`]({{ target.url | relative_url }}) | {{ target.summary }} |
{% endfor %}
