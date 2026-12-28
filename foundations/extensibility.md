---
layout: default
title: Extensibility
parent: Foundations
has_children: true
permalink: /foundations/extensibility
nav_order: 3
---

# Extensibility

A feature can add to or replace the services, templates, models, hooks and routes of another without forking it. Start with [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose), which tells you which way to use.

| You want to | Use | Example |
|-------------|-----|---------|
| Add UI to a page of another feature, or to the layout | [Template hook](/foundations/extensibility/template-hooks), with `register_template_hook` | shop fills `home.section` on the homepage of a `home` feature |
| Replace what a base puts in a slot | [Template hook](/foundations/extensibility/template-hooks#hook-replacement), with `replace_template_hook` | `shop_coupons` replaces `layout.navbar.authenticated` |
| Swap business logic | [Service locator](/foundations/extensibility/service-locator) | `notes_tags` overrides `NotesService` |
| Replace a page template | [Refinement](/foundations/extensibility/refinement) | `shop_coupons` overrides `shop/checkout_form.html` |
| Add columns or methods to a model | [Refinement](/foundations/extensibility/refinement#extend-model) | collections adds `collection_id` to `Item` |
| Add endpoints to a base's blueprint | [Refinement](/foundations/extensibility/refinement) | `shop_coupons` adds `/checkout/coupon` |
| React to what another feature does | [Signal](/foundations/feature-lifecycle/signals), with `connect_signal` | reports listens to `note-created` |
| Offer several features that do the same job | [Service interface](/foundations/extensibility/service-interfaces) | `pdf_export` is an `ExportProvider` of `reports` |
| Describe a model to the admin panel | [Admin resource](/foundations/extensibility/admin-resources) | shop registers `Item` |

[Extension points](/foundations/extensibility/extension-points) are what a feature declares safe to override. [Validation](/foundations/extensibility/validation) stops invalid or colliding refinements, at startup and before it.
