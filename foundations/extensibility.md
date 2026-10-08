---
layout: default
title: Extensibility
parent: Foundations
has_children: true
permalink: /foundations/extensibility
nav_order: 3
---

# Extensibility

Features are self-contained, but products often need to customize them. The extensibility system lets you override services, templates, models, hooks, and routes **without forking** the original feature.

| Mechanism | What it does |
|-----------|-------------|
| [Template hooks](/foundations/extensibility/template-hooks) | Named slots in templates; features fill them with HTML callbacks |
| [Refinement](/foundations/extensibility/refinement) | A new feature overrides services, templates, hooks, or adds routes to an existing feature |
| [Service locator](/foundations/extensibility/service-locator) | Features register replaceable service classes; routes resolve them at request time |
| [Extension points](/foundations/extensibility/extension-points) | Features declare which parts are safe to override |
| [Validation](/foundations/extensibility/validation) | Guardrails that prevent invalid overrides at startup and in CI |

### Quick reference

| Mechanism | When to use | Example |
|-----------|-------------|---------|
| **Template hook** (`register`) | Feature adds UI to a slot | auth registers `layout.navbar.anonymous` |
| **Template hook** (`replace`) | Refiner replaces a hook entirely | Illustrative. `auth_2fa` replacing `layout.navbar.authenticated` in [Refinement](/foundations/extensibility/refinement) |
| **Inter-feature hook** | Feature adds UI to another feature's template | events fills `home.section` on the `public` homepage |
| **Service locator** | Refiner swaps business logic | Illustrative. `notes_tags` overriding `NotesService` in [Refinement](/foundations/extensibility/refinement) |
| **Template override** | Refiner replaces a page template | editions overrides `events/list.html` |
| **Model extension** | Refiner adds columns/methods to a model | editions adds `edition_id` to `Event` |
| **Route addition** | Refiner adds new endpoints to a base blueprint | Illustrative. `auth_2fa` adding `/login/2fa` in [Refinement](/foundations/extensibility/refinement) |
| **Extra form fields** | Base route saves every form field that is a model column | events maps the form by `Event.__table__.columns`, so the selector editions adds is saved |
| **Signal** | React to domain events across features (no override) | auth emits `user-registered`; a listener uses `connect_signal` |
