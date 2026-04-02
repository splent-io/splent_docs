---
layout: default
title: Product Runtime
parent: SPLENT CLI
has_children: true
permalink: /cli/product/runtime
nav_order: 9
---

# Product Runtime

These commands manage the running state of a product. Use them to start and stop Docker Compose services, execute entrypoints, restart the Flask server, stream logs, open interactive shells, and inspect container status and port mappings.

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
