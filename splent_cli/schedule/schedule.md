---
layout: default
title: Scheduled jobs
parent: SPLENT CLI
has_children: true
permalink: /cli/schedule
nav_order: 26
---

# Scheduled jobs

These commands list and run the [scheduled jobs](/framework/schedule) of the selected product.

| Command | What it does |
|---------|--------------|
| [`schedule:list`](/cli/schedule/list) | Lists the jobs, with their next and last runs and the leading process |
| [`schedule:run`](/cli/schedule/run) | Runs one job now, as the scheduler would |

In production, run them in the product's web container, which holds the state the scheduler keeps when there is no Redis:

```bash
docker exec -u splent <product>_web_deploy splent schedule:list
```
