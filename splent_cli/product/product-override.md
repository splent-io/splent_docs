---
layout: default
title: product:override
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/override
nav_order: 11
---

# product:override
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:override` copies a feature's template into the product, where you can change it. The product's templates come first, so the copy replaces the original.

```bash
splent product:override events/detail.html
```

```
✅ src/my_first_app/templates/events/detail.html copied from events. Change it there.
```

{: .important }
> A copy stops receiving what the feature improves in that page. Look for a setting or a [slot](/foundations/extensibility/template-hooks) first.

---

## Knowing when the original changes
{: #when-the-original-changes }

The first line of the copy records the release it came from and a digest of the original. It draws nothing.

{% raw %}
```
{#- splent: copied from splent_feature_events@v0.8.0 3f2a91c07d5e -#}
```
{% endraw %}

When you upgrade the feature and its template is not the one you copied, [`product:validate`](/cli/product/validate#phase-9-templates) says so.

```
  9. Templates
     ⚠️  events/detail.html was copied from splent_feature_events@v0.8.0, and events has changed it since
        Compare them, then splent product:override events/detail.html --feature events --reviewed
```

Bring in what changed, then record that you did.

```bash
splent product:override events/detail.html --reviewed
```

`--reviewed` also gives its first line to a copy made by hand.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `TEMPLATE` | The path under the feature's `templates/` |
| `--feature NAME` | The feature to copy from, when several ship that path |
| `--reviewed` | Keep the product's copy and record the version the product uses now |

It works on the active product, the one [`product:select`](/cli/product/select) chose. It exits 1 when no feature of the product ships the template, when several do and none is named, or when the product already has a copy.

---

## See also

- [Overriding a template](/foundations/extensibility/refinement#override-template) from a feature, for more than one product.
