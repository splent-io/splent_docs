---
layout: default
title: product:ui-audit
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/ui-audit
nav_order: 12
---

# product:ui-audit
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`product:ui-audit` opens every page of your product in a real browser and looks for what tests cannot see, such as a table too wide for a phone or grey text on a dark card.

```bash
splent product:ui-audit
```

```
  Auditing http://my_first_app_web:5000

     public: 14 pages
     public: light at 1440 done
     ...

  Text too faint to read (1)
     a.card-link #1f6fa3 on #0f1014 3.50:1
       [dark 1440,390] /about  "someone@example.org"

  14 pages measured, 98 measurements.
  Report and screenshots in /workspace/.splent_cache/ui_audit/my_first_app
  The audit found problems.
```

It fails when it finds anything. It audits the active product, which has to be running, with `splent product:up` and `splent product:run --dev`. The browser is the Selenium grid of the product's development stack.

---

## What it looks for

It walks the links from the first page and opens one page per route, at 1440, 1024, 768, 390 and 320 pixels in the light theme and at 1440 and 390 in the dark one.

| Heading | What it means |
|---------|---------------|
| Pages that answer with an error | A link or a start page answers 404 or a 5xx |
| Pages wider than the screen | The page scrolls sideways |
| Leaves the screen | Something passes the edge with nothing to scroll it into view |
| Cut off by its container | A container hides part of it, without an ellipsis |
| Overflows the box that holds it | It sticks out of its card, button or table cell |
| Squeezed to one word per line | Text in a column too narrow to read |
| A control under something else | A tap on a link or a button would hit what covers it |
| Text too faint to read | Below 4.5:1, or 3:1 for large text, as WCAG AA asks |
| A light box on a dark page | A large light background the dark theme did not reach |
| Pictures that fail or fade away | An image that did not load, or a logo that disappears into its background |

Disabled controls and text marked `aria-hidden` may be faint, and text over a picture or a gradient is not judged, because no single colour can be named behind it. What is hidden from the eye for screen readers is not measured at all.

---

## Configuring it

Add a table to the product's `pyproject.toml`. Everything in it is optional.

```toml
[tool.splent.ui_audit]
start = ["/", "/account", "/admin"]
logins = ["user1@example.com:1234"]
theme_key = "my-theme"
skip = ["/reports/.*/raw"]
ignore = [".code-editor"]
```

| Key | What it does |
|-----|--------------|
| `start` | Where to begin walking. Name the pages no link leads to. |
| `logins` | Accounts your seeders create, as `email:password`, to see the pages behind a login. |
| `theme_key` | The `localStorage` key your product keeps its theme under, so the page draws itself dark. Without it the audit sets `data-bs-theme` on the page already drawn. |
| `skip` | Regular expressions of addresses not to open. Logout, downloads and anything named delete are never opened. |
| `ignore` | CSS selectors nobody needs to measure. |
| `min_contrast` | The ratio text must reach, 4.5 unless you say otherwise. |

The table is also what makes [`product:test`](/cli/product/test) run the audit.

Logins are test accounts, so they are only ever used on the development app. Never write the password of a real account here.

---

## Looking at one thing

```bash
splent product:ui-audit --width 390 --theme dark
splent product:ui-audit --public-only --max-pages 10
splent product:ui-audit --start /about --max-pages 1
```

---

## Auditing your production site

```bash
splent product:ui-audit --url https://www.example.org
```

It walks the site as an anonymous visitor and never logs in. The browser has to reach that address from your machine.

---

## Several browsers at once
{: #sessions }

The audit uses every Chrome session the product's Selenium grid offers. Each visitor discovers its pages at the same time as the others, and as soon as one has, its views, a width and a theme each, go to whichever browser is free. The report comes out in the same order as if one browser had done everything.

| How many | Where it comes from |
|----------|---------------------|
| Sessions the Chrome node offers | `SE_NODE_MAX_SESSIONS` in the product's development compose, from `SPLENT_BROWSER_SESSIONS`. [`product:env`](/cli/product/env) writes it for this machine: one per two CPUs, as many as the available memory holds at 512 MB each, at most 8. Set it in the product's `.env.dev.example` to choose another |
| Sessions the audit uses | All of them, or fewer with `--sessions` |

The discovery measures every page already, in light at the first width, so that view is kept and not measured again.

The first error stops the audit: nothing more is started, every browser at work finishes its page and is closed, and the error is reported. Ctrl-C does the same.

On one product, 190 pages in 7 views each, 1330 measurements, went from about 30 minutes with one browser to about 5 with 7.

---

## Reading the report

The report and a screenshot of every page with a problem are in `.splent_cache/ui_audit/<product>/`. `--screenshots` keeps one of every page, which is the quickest way to look over a theme by eye. Screenshot names say who, which theme and which width, such as `public_dark_390_about.png`.

A page the browser fails to load, a request that timed out, is visited once more before it is reported. One that fails both times is listed as `could not measure <address>`, apart from the problems: it says nothing about the page.

---

## Reference

| Option | Description |
|--------|-------------|
| `--url <address>` | Audit this address as an anonymous visitor |
| `--start <path>` | Start from this path instead of the configured ones. Can be repeated |
| `--width <pixels>` | Only this width, in both themes. Can be repeated |
| `--theme light\|dark\|both` | Which theme to look at. Both by default |
| `--public-only` | Skip the pages behind a login |
| `--screenshots` | Keep a screenshot of every page |
| `--max-pages <n>` | Stop discovering pages after this many, per visitor. 70 by default |
| `--sessions <n>` | Browsers used at once. All the Chrome sessions of the grid by default, and never more |

---

## See also

- [`product:test`](/cli/product/test), which runs it when the product has the table
- [`product:frontend-audit`](/cli/product/frontend-audit), for what the bundles ship
