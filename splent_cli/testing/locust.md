---
layout: default
title: locust
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/locust
nav_order: 4
---

# locust
{: .no_toc }

Launch Locust for load testing.

---

## Usage

```
splent locust [MODULE]
splent locust:stop
```

### Examples

Start Locust with all feature locust files:

```
splent locust
```

Start with a specific feature:

```
splent locust splent_feature_auth
```

Stop the running Locust instance:

```
splent locust:stop
```

---

## Description

Discovers `locustfile.py` files from installed features and launches Locust. The execution mode (Docker or local) is determined automatically based on the environment.

Once running, open the Locust web UI at `http://localhost:8089`.

### locust:stop

Stops the Locust container or process if currently running.
