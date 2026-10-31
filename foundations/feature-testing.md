---
layout: default
title: Feature testing
parent: Foundations
has_children: true
permalink: /foundations/feature-testing
nav_order: 4
---

# Feature testing

Every feature ships its own test suite, in layers. The framework provides the fixtures and helpers, so setting up a test looks the same in every feature.

```bash
splent feature:test notes
```

<figure class="splent-figure">
<svg viewBox="0 0 760 206" role="img" aria-labelledby="ft-fig-title">
  <title id="ft-fig-title">The five test levels of a feature and what each needs</title>

  <rect x="20" y="20" width="136" height="110" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="88" y="46" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Unit</text>
  <text x="88" y="68" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">unit/</text>
  <text x="88" y="92" text-anchor="middle" font-size="11" fill="var(--fg-muted)">mocked, no database</text>
  <text x="88" y="108" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the fastest</text>

  <rect x="166" y="20" width="136" height="110" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="234" y="46" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Integration</text>
  <text x="234" y="68" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">integration/</text>
  <text x="234" y="92" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the test database</text>
  <text x="234" y="108" text-anchor="middle" font-size="11" fill="var(--fg-muted)">real queries</text>

  <rect x="312" y="20" width="136" height="110" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="380" y="46" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Functional</text>
  <text x="380" y="68" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">functional/</text>
  <text x="380" y="92" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the Flask test client</text>
  <text x="380" y="108" text-anchor="middle" font-size="11" fill="var(--fg-muted)">HTTP, full stack</text>

  <rect x="458" y="20" width="136" height="110" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="526" y="46" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">E2E</text>
  <text x="526" y="68" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">e2e/</text>
  <text x="526" y="92" text-anchor="middle" font-size="11" fill="var(--fg-muted)">Selenium, a browser</text>
  <text x="526" y="108" text-anchor="middle" font-size="11" fill="var(--fg-muted)">a running server</text>

  <rect x="604" y="20" width="136" height="110" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="672" y="46" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Load</text>
  <text x="672" y="68" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">load/</text>
  <text x="672" y="92" text-anchor="middle" font-size="11" fill="var(--fg-muted)">Locust</text>
  <text x="672" y="108" text-anchor="middle" font-size="11" fill="var(--fg-muted)">a running server</text>

  <path d="M 20 146 v 8 H 448 v -8" fill="none" stroke="var(--brand)" stroke-width="1.5"/>
  <text x="234" y="178" text-anchor="middle" font-size="13" fill="var(--fg)">feature:test runs these by default</text>
  <path d="M 458 146 v 8 H 740 v -8" fill="none" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="599" y="178" text-anchor="middle" font-size="13" fill="var(--fg)">only with --e2e or --load</text>
</svg>
<figcaption>Every level lives under the feature's <code>tests/</code>, next to a <code>conftest.py</code> that imports the framework's fixtures.</figcaption>
</figure>

- [Test environment](/foundations/feature-testing/environment), how the test database and the app are set up
- [Fixtures](/foundations/feature-testing/fixtures), the framework's fixtures, your own, and scope rules
- [Test levels](/foundations/feature-testing/levels), unit, integration, functional and e2e, with examples
- [Running tests](/foundations/feature-testing/running), commands, flags and keyword filters
