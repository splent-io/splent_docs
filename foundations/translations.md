---
layout: default
title: Translations
parent: Foundations
permalink: /foundations/translations
nav_order: 11
---

# Translations
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

Your product speaks the language its `.env` names, and every feature ships the catalogue of its own strings. A translation that goes wrong raises no error. The page renders and the label reads in English, so this page shows where that happens.

```bash
BABEL_DEFAULT_LOCALE=es
BABEL_SUPPORTED_LOCALES=es,en
```

---

## Choosing which language a product speaks
{: #which-language-a-product-speaks }

The framework reads both variables, and the order of `BABEL_SUPPORTED_LOCALES` is the order a language switcher shows. Each request gets

1. the reader's choice from the switcher, when it is supported,
2. else your `BABEL_DEFAULT_LOCALE`,
3. else the browser's `Accept-Language`, only with `BABEL_NEGOTIATE_FROM_HEADER=true`.

The product's language comes before the browser's, since a site built for an institution speaks its language. Outside a request, in a mail or a command, the answer is the default.

---

## Writing a translatable string
{: #writing-a-translatable-string }

In templates and request-time code, use `_()`.

```python
from flask_babel import gettext as _

flash(_("Saved %(name)s.", name=page.name), "success")
```

In a form class, use `_l()` and nothing else.

```python
from flask_babel import lazy_gettext as _l

class PageForm(FlaskForm):
    name = StringField(_l("Title"), validators=[DataRequired()])
```

A form class is built once, when it is imported, before any request asks for a language. `gettext` there would freeze the startup language into every label. `lazy_gettext` resolves when the label renders.

{: .note }
> `feature:translate --extract` knows `_`, `gettext`, `ngettext`, `_l`, `lazy_gettext` and `_n`. Strings behind any other alias never reach a catalogue.

---

## Translating a feature
{: #the-workflow }

<figure class="splent-figure">
<svg viewBox="0 0 760 196" role="img" aria-labelledby="tr-fig-title">
  <title id="tr-fig-title">From source strings to a shipped catalogue</title>
  <defs>
    <marker id="tr-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="40" width="130" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="85" y="68" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Source</text>
  <text x="85" y="88" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">_()  _l()</text>

  <text x="185" y="62" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">--extract</text>
  <line x1="152" y1="72" x2="216" y2="72" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#tr-arrow)"/>

  <rect x="220" y="40" width="130" height="64" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="285" y="68" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">messages.pot</text>
  <text x="285" y="88" text-anchor="middle" font-size="12" fill="var(--fg-muted)">every string</text>

  <text x="385" y="62" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">--init es</text>
  <line x1="352" y1="72" x2="416" y2="72" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#tr-arrow)"/>

  <rect x="420" y="40" width="130" height="64" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="485" y="68" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">es/messages.po</text>
  <text x="485" y="88" text-anchor="middle" font-size="12" fill="var(--fg-muted)">you translate</text>

  <text x="585" y="62" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">--compile</text>
  <line x1="552" y1="72" x2="616" y2="72" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#tr-arrow)"/>

  <rect x="620" y="40" width="120" height="64" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="680" y="68" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">messages.mo</text>
  <text x="680" y="88" text-anchor="middle" font-size="12" fill="var(--fg-muted)">what gettext reads</text>

  <path d="M 485 106 v 22" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="3 4"/>
  <text x="485" y="146" text-anchor="middle" font-size="12" fill="var(--fg)">Read every entry marked fuzzy.</text>
  <text x="485" y="164" text-anchor="middle" font-size="12" fill="var(--fg)">A fuzzy entry ships in English.</text>

  <path d="M 680 106 v 22" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="3 4"/>
  <text x="680" y="146" text-anchor="middle" font-size="12" fill="var(--fg)">Committed and</text>
  <text x="680" y="164" text-anchor="middle" font-size="12" fill="var(--fg)">in MANIFEST.in</text>
</svg>
<figcaption>Each step is a <code>splent feature:translate</code> option. The two notes below the catalogue are where a translation silently goes missing.</figcaption>
</figure>

```bash
splent feature:translate notes --extract      # source  -> messages.pot
splent feature:translate notes --init es      # .pot    -> es/messages.po
# edit the .po
splent feature:translate notes --compile      # .po     -> .mo
```

`--init` on a locale that exists merges the new strings and keeps the translated ones.

### Reading every fuzzy entry
{: #read-every-entry-it-marks-fuzzy }

The merge guesses new strings from similar old ones and marks the guesses `#, fuzzy`. A fuzzy entry is left out of the compiled catalogue, so it shows in English. The guesses are rarely close, so read each one before clearing the mark.

| Written | Guessed |
|---|---|
| `Compare` | `Curso` |
| `Body` | `Por` |
| `History of %(name)s` | `Se ha eliminado %(name)s.` |

---

## Translating text the product writes
{: #product-supplied-text }

A string your product writes in its settings cannot be in a feature's catalogue. Write one variant per language in your [`[tool.splent.config]`](/foundations/feature-settings).

```toml
SEARCH_PLACEHOLDER = "es:Buscar en esta wiki|en:Search this wiki"
```

```jinja
placeholder="{% raw %}{{ localized(config.SEARCH_PLACEHOLDER, _('Search this site')) }}{% endraw %}"
```

`localized` tries the exact locale, then the base language (`pt-BR` finds `pt`), then the first variant. A value without language tags serves every language. A value is split only when every piece carries a language tag Babel knows, so a URL or a time of day is left alone.

---

## Shipping the catalogue
{: #shipping-the-catalogue }

gettext reads the compiled `.mo`, so commit it and package it. Without it, every release ships untranslated while development looks fine. [`feature:create`](/cli/feature/create) sets this up. A feature without it needs this line in `MANIFEST.in`, and no `*.mo` line in `.gitignore`.

```
recursive-include src/<org>/<feature>/translations *.mo *.po *.pot
```

{: .warning }
> Every failure on this page renders a good page in the wrong language. The tests pass and the logs are clean, so look at your pages in each language.
