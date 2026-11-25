---
layout: default
title: Scheduled jobs
parent: SPLENT CLI
has_children: true
permalink: /cli/schedule
nav_order: 22
---

# Scheduled jobs

These commands read the [scheduled jobs](/framework/schedule) of the selected product: the jobs its features declare, as the product decides them.

| Command | What it does |
|---------|--------------|
| [`schedule:list`](/cli/schedule/list) | Lists the jobs, with their next and last runs and the leading process |
| [`schedule:run`](/cli/schedule/run) | Runs one job now, as the scheduler would |

Both build the product's app. In production, run them in the product's web container, which holds the state the scheduler keeps when there is no Redis:

```bash
docker exec -u splent <product>_web_deploy splent schedule:list
```
