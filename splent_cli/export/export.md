---
layout: default
title: Export
parent: SPLENT CLI
has_children: true
permalink: /cli/export
nav_order: 20
---

# Export
{: .no_toc }

## Introduction

The export commands turn your product into artifacts you can share, such as diagrams. They need a selected product, and write to `<product>/exports/<format>/` unless you give another path.

```bash
splent export:puml --svg
```

| Command | What it does |
|---------|--------------|
| [`export:puml`](/cli/export/puml) | PlantUML diagrams of the feature model, the database models, the dependencies or the Docker topology |
