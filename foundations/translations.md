---
layout: default
title: Translations
parent: Foundations
permalink: /foundations/translations
nav_order: 11
---

# Translations
{: .no_toc }

A product speaks the language its `.env` names, and every feature ships the catalogue for its own strings. A translation that goes wrong raises no error. The page renders and the label simply reads in English, so this page covers where that happens.

{: .fs-6 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Which language a product speaks

```bash
BABEL_DEFAULT_LOCALE=es
BABEL_SUPPORTED_LOCALES=es,en
```

The framework reads both, so the product does nothing else. The order of `BABEL_SUPPORTED_LOCALES` is the order a language switcher shows. Each request gets, in this order,

1. the reader's choice from the switcher, kept in the session, when it is a supported language,
2. the product's `BABEL_DEFAULT_LOCALE`,
3. the browser's `Accept-Language`, only when the product sets `BABEL_NEGOTIATE_FROM_HEADER=true`.

The product's language comes before the browser's, because a site built for an institution speaks that institution's language. A product with no home country sets `BABEL_NEGOTIATE_FROM_HEADER=true`. Outside a request, in a mail body or a command, the answer is the default.

---

## Writing a translatable string

In templates and in request-time code, use `_()`.

```python
from flask_babel import gettext as _

flash(_("Saved %(name)s.", name=page.name), "success")
```

### In a form class, `_l()` and nothing else

```python
from flask_babel import lazy_gettext as _l

class PageForm(FlaskForm):
    name = StringField(_l("Title"), validators=[DataRequired()])
    body_md = TextAreaField(_l("Body"))
```

A form class is built **once, at import time**, before any request has asked for a language. An eager `gettext` there freezes whichever locale was active at startup into every label. `lazy_gettext` returns a proxy that resolves when the label is rendered.

[`feature:translate --extract`](/cli/feature/translate) passes `-k _l -k lazy_gettext -k _n:1,2` to `pybabel`, which only knows `_`, `gettext` and `ngettext` by itself. If you add another alias, add it there too, or its strings never reach a catalogue. The symptom is a form whose placeholders translate and whose labels do not.

---

## The workflow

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

`--init` on a locale that already exists runs `pybabel update`, which merges the new strings and keeps the translated ones.

### Read every entry it marks fuzzy

`pybabel update` guesses new strings from similar old ones and marks the guesses `#, fuzzy`. A fuzzy entry is **left out of the compiled catalogue**, so it shows in English, and clearing the marker without reading the entry ships the guess. The guesses are rarely close. These come from this workspace.

| Written | Guessed |
|---|---|
| `Compare` | `Curso` |
| `Body` | `Por` |
| `Hidden` | `Cuándo` |
| `History of %(name)s` | `Se ha eliminado %(name)s.` |

---

## Product-supplied text

A string the **product** writes cannot be in any catalogue, because it is chosen after the feature's release and a product cannot add entries to a feature's `.po`. A single string in the product's settings stays in one language whatever the reader picks. Write one variant per language instead, in the product's [`[tool.splent.config]`](/foundations/feature-settings).

```toml
SEARCH_PLACEHOLDER = "es:Buscar en esta wiki|en:Search this wiki"
```

Templates resolve it with `localized`, from `splent_framework.i18n`.

```jinja
placeholder="{% raw %}{{ localized(config.SEARCH_PLACEHOLDER, _('Search this site')) }}{% endraw %}"
```

- It tries the exact locale, then the base language (`pt-BR` finds `pt`), then the first variant written.
- A plain value with no language tags is used for every language, which suits a proper noun and not a sentence.
- A value is split only when **every** piece carries a language tag Babel knows, such as `es`, `en`, `pt-BR` or `pt_BR`, and a single-tag value only when the tag is a language the product serves. So `Lab: software engineering`, `Tel:+34 954 55 00 00`, a URL or a time of day is left alone.

---

## Shipping the catalogue

gettext reads the compiled `.mo`, so it must be committed and packaged. Without it, every release of the feature ships untranslated, while development, which reads the `.mo` on disk, looks fine. [`feature:create`](/cli/feature/create) sets this up. A feature without it needs this line in `MANIFEST.in`, and no `*.mo` line in `.gitignore`.

```
recursive-include src/<org>/<feature>/translations *.mo *.po *.pot
```

---

## Checking a product

```bash
splent product:run              # then read the pages
```

Every failure on this page renders a good page in the wrong language and raises nothing. The tests pass and the logs are clean, so look at the pages in each language.
