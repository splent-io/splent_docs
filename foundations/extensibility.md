---
layout: default
title: Extensibility
parent: Foundations
has_children: true
permalink: /foundations/extensibility
nav_order: 3
---

# Extensibility

Features are self-contained, and products still need to change them. These mechanisms let one feature add to or replace services, templates, models, hooks and routes of another **without forking** it. Start with [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose), which says which one to reach for first.

| Page | What it covers |
|------|----------------|
| [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose) | The decision rule. Compose first, extend when you need the base's data, refine last |
| [Template hooks](/foundations/extensibility/template-hooks) | Named slots in templates that features fill with HTML callbacks |
| [Refinement](/foundations/extensibility/refinement) | A feature that overrides services, templates or hooks of another, extends its models or adds routes |
| [Admin resources](/foundations/extensibility/admin-resources) | A registry where a feature describes how its model appears in the admin panel |
| [Service locator](/foundations/extensibility/service-locator) | Replaceable service classes, resolved at request time |
| [Service interfaces](/foundations/extensibility/service-interfaces) | An interface a concrete parent declares and its providers implement, one of an alternative group or several of an or-group |
| [Extension points](/foundations/extensibility/extension-points) | What a feature declares safe to override |
| [Validation](/foundations/extensibility/validation) | The checks that stop invalid or colliding refinements, at startup and before it |

## Quick reference

| Mechanism | When to use | Example |
|-----------|-------------|---------|
| **Template hook** (`register`) | A feature adds UI to a slot | notes registers `layout.sidebar.authenticated.items` |
| **Template hook** (`replace`) | A refiner replaces what its base puts in a slot. Other features' callbacks stay | `shop_coupons` replacing `layout.navbar.authenticated` in [Refinement](/foundations/extensibility/refinement) |
| **Inter-feature hook** | A feature adds UI to another feature's template | shop fills `home.section` on the homepage of a `home` feature, collections fills the seven slots of the shop pages |
| **Service locator** | A refiner swaps business logic | `notes_tags` overriding `NotesService` in [Refinement](/foundations/extensibility/refinement) |
| **Template override** | A refiner replaces a page template | `shop_coupons` overriding `shop/checkout_form.html` in [Refinement](/foundations/extensibility/refinement) |
| **Model extension** | A refiner adds columns or methods to a model | collections adds `collection_id` to `Item` |
| **Route addition** | A refiner adds endpoints to a base blueprint | `shop_coupons` adding `/checkout/coupon` in [Refinement](/foundations/extensibility/refinement) |
| **Extra form fields** | A base route saves every form field that is a model column | shop maps the form by `Item.__table__.columns`, so the selector collections adds is saved |
| **Signal** | React to domain events across features, with no override | notes emits `note-created`, and a listener uses `connect_signal` |
