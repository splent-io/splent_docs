---
layout: default
title: Home
nav_order: 1
description: "{% include splent.html %} is a modular ecosystem for Software Product Line development, deployment, and automation in Python."
permalink: /
---

# Welcome to SPLENT docs!
{: .fs-9 }

Welcome to the official documentation for {% include splent.html %} (Software Product Line Engineering Toolkit), an integrated ecosystem designed to support the complete lifecycle of feature-based software products. {% include splent.html %} enables organizations and developers to structure, compose, distribute, and evolve Software Product Lines (SPLs) in Python through a modular and reproducible architecture.

[Get started now](getting-started){: .btn .btn-primary .fs-5 .mb-4 .mb-md-0 .mr-2 }
[View it on GitHub][splent repo]{: .btn .fs-5 .mb-4 .mb-md-0 }

## The SPLENT core

{% include splent.html %} is built around three core ideas: modularity, feature lifecycle management, and traceable automation. Each feature behaves as an independent module with its own code, templates, configuration, migrations, documentation, and assets. These features can be versioned, tested, distributed, reused, updated, or deprecated, following a clear lifecycle aligned with modern software engineering practices.

## Decentralized features

Features in {% include splent.html %} are distributed through both GitHub and PyPI, allowing teams to publish stable releases, manage experimental branches, fork and adapt existing features, and integrate them into products with full transparency. This makes it possible to maintain large families of related applications with minimal duplication, while ensuring centralized evolution and decentralized extension.

## SPLENT components

{% include splent.html %} includes multiple components, each addressing a specific part of the SPL workflow:

- {% include splent_framework.html %} – the core framework that defines how features are structured, discovered, composed, and orchestrated at runtime. It provides the conventions for feature modules, configuration layering, template overrides, dependency management, and the execution model for feature-specific code such as migrations or background tasks.
- {% include splent_cli.html %} – the command-line interface that automates product creation, feature composition, dependency resolution, environment setup, container orchestration, and continuous integration tasks. The CLI manages build pipelines, generates product scaffolding, validates configurations, and ensures derivations are reproducible.
- {% include splent_cache.html %} - The ecosystem also provides a unified caching layer that stores all versions of all features organized by namespaces. This streamlines feature derivation, cloning, and editing, ensuring consistent and reproducible product builds across all environments.

## Vision for the future

By combining versioned feature modules, formal composition rules, and automated product generation, {% include splent.html %} offers a unified approach for developing, deploying, and evolving software ecosystems. The toolkit is being developed by DiversoLab (University of Seville) to promote modular architectures, reduce long-term maintenance costs, and support reproducible digital services across different domains.


---

### Changelog

Detailed updates for each release are documented in the [release notes].

[^1]: The [source file for this page] demonstrates the use of Jekyll front matter, Markdown, and Liquid includes.

[^2]: [Changes may take up to 10 minutes to publish after pushing to GitHub Pages](https://docs.github.com/en/pages/setting-up-a-github-pages-site-with-jekyll/creating-a-github-pages-site-with-jekyll#creating-your-site).

[Jekyll]: https://jekyllrb.com  
[Markdown]: https://daringfireball.net/projects/markdown/  
[Liquid]: https://github.com/Shopify/liquid/wiki  
[Front matter]: https://jekyllrb.com/front-matter/  
[Jekyll configuration]: https://jekyllrb.com/configuration/  
[source file for this page]: https://github.com/just-the-docs/just-the-docs/blob/main/index.md  
[Just the Docs Template]: https://just-the-docs.github.io/just-the-docs-template/  
[Just the Docs]: https://just-the-docs.com  
[splent repo]: https://github.com/diverso-lab/splent  
[Just the Docs README]: https://github.com/just-the-docs/just-the-docs/blob/main/README.md  
[GitHub Pages]: https://pages.github.com/  
[Template README]: https://github.com/just-the-docs/just-the-docs-template/blob/main/README.md  
[GitHub Pages / Actions workflow]: https://github.blog/changelog/2022-07-27-github-pages-custom-github-actions-workflows-beta/  

[use the template]: https://github.com/just-the-docs/just-the-docs-template/generate  

[getting-started]: {% link getting-started.md %}  

[release notes]: https://github.com/diverso-lab/splent/releases
