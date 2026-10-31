---
layout: default
title: Product Runtime
parent: SPLENT CLI
has_children: true
permalink: /cli/product/runtime
nav_order: 9
---

# Product Runtime

These commands work on a running product. They start and stop its containers, run its entrypoint, restart Flask, follow its logs, open a shell, and show its containers and port.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`product:up`](/cli/product/up) | Start product and features with Docker Compose |
| [`product:down`](/cli/product/down) | Stop all services |
| [`product:run`](/cli/product/run) | Execute the entrypoint inside the main container |
| [`product:restart`](/cli/product/restart) | Restart Flask app without recreating containers |
| [`product:shell`](/cli/product/shell) | Open a shell inside the main container |
| [`product:console`](/cli/product/console) | Interactive Python shell with app, db, and models loaded |
| [`product:logs`](/cli/product/logs) | Stream logs from Docker Compose services |
| [`product:port`](/cli/product/port) | Show the product URL and port |
| [`product:containers`](/cli/product/containers) | Show Docker container status |
