---
layout: default
title: Service interfaces
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/service-interfaces
nav_order: 3.5
---

# Service interfaces
{: .no_toc }

When a product picks one of several features that do the same job, a concrete parent feature declares the interface they implement, and each of them registers itself as a provider. The parent owns the wiring, the configuration and the choice. The providers implement an abstract class and do nothing else, so a product swaps one for another without a refinement.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## When to use one

A provider is a feature of an `alternative` or `or` group in the product line's model, whose children are interchangeable ways of doing one thing. Without an interface each child wires itself on its own, the copies drift, and a product that wants a different behaviour ends up with a refinement of one of them. With one, the parent says once what a provider answers, and the model can say which providers a product may pick.

| Group | Parent | Interface | Providers | How many a product installs |
|-------|--------|-----------|-----------|------------------------------|
| `payments` (alternative) | `splent_feature_shop` | `PaymentService` | card_payments, bank_transfer | One |
| `exports` (or) | `splent_feature_reports` | `ExportProvider` | pdf_export, sheet_export | One or more, chosen per report |
| `report_review` (optional) | `splent_feature_reports` | `ReportReviewer` | report_review | None, or one when the sharing policy is `reviewed` |

---

## The parent declares it

The interface is an abstract class in the parent's package, with the methods every provider implements marked `abstractmethod` and the rest given a default. Next to it, a registration function checks a class before it accepts it.

```python
# splent_feature_reports/exports.py
from abc import ABC, abstractmethod


class ExportProvider(ABC):
    name: str = ""        # what a report records, "pdf"
    media_type: str = ""  # what it produces, "application/pdf"

    @abstractmethod
    def render(self, report) -> bytes: ...

    @abstractmethod
    def deliver(self, export_id): ...

    def filename(self, report):  # a default: the report's slug
        return None


def register_export_provider(app, provider):
    accept_provider(app, provider)  # TypeError, RuntimeError
    _registry(app)[provider.name] = provider.__name__
    register_service(app, provider.__name__, provider)
```

`accept_provider` raises `TypeError` for a class that does not subclass the interface, that leaves an abstract method unimplemented, or that names no valid `name`. It raises `RuntimeError` for a second provider where the group allows one (payments), or for a second class under a name already taken (exports). The same class registered again is accepted, because an app built again registers its features again.

The provider is registered in the service locator as well, under its class name for reports and under the generic `PaymentService` for shop, so a refinement can still replace it with `refine_service`.

---

## A provider registers itself

```python
# splent_feature_pdf_export/__init__.py
from splent_io.splent_feature_reports.exports import register_export_provider
from splent_io.splent_feature_pdf_export.provider import PdfExportProvider


def init_feature(app):
    register_export_provider(app, PdfExportProvider)
```

The provider imports its parent, so its contract requires it (`requires.features = ["reports>=0.7.0"]`) and the model says so (`pdf_export => reports`), which also makes it load after the parent. The parent never imports a provider.

{: .important }
> A provider never builds a Flask response and never sees the request. It raises the errors the interface declares, and the parent's routes turn them into statuses and messages. `ExportProvider`'s errors carry `http_status` and `user_message` for that.

---

## The parent chooses

For an alternative, the provider is the one registered. For an or-group, the parent keeps a registry by name and picks with a rule the product configures. reports takes the provider a report is bound to, else the one the request names, else `REPORTS_EXPORT_PROVIDER`, else the only one installed.

---

## An optional provider that a setting needs

Some interfaces have no provider most of the time and need one only for a
value of a parameter. reports shares a report without anybody looking first
unless `REPORTS_SHARE_POLICY` is `reviewed`; then an account the reviewer does
not trust sends its report to review instead, and a reviewer approves it. The
reviewer is the provider of `ReportReviewer`, which report_review implements:

```python
# splent_feature_reports/policy.py
class ReportReviewer(ABC):
    @abstractmethod
    def is_trusted(self, user) -> bool: ...  # shares without review

    @abstractmethod
    def may_review(self, user) -> bool: ...  # reads what waits for review


# splent_feature_report_review/__init__.py
def init_feature(app):
    register_report_reviewer(app, BoardReviewer)
```

A setting that cannot work without its provider stops the start with a
message that says what to install, rather than letting the product run and
fail on the first request. Here every report would wait for a review
nobody makes. The provider loads after the parent, which it requires, so the
parent cannot ask for it while it loads itself; it reads what the product
declares instead (`get_features_from_pyproject`). And it still refuses at a
request if no provider registered, rather than act as if there were one.

The model says the same, so `product:validate` catches it before any start:
the values of the parameter are nodes of the model (`uvl = true` in the
schema, see [Feature settings](/foundations/feature-settings#in-the-feature-model)),
and the value that needs the provider requires it.

```
reports_share_policy {param 'REPORTS_SHARE_POLICY'}
    alternative
        share_open {value 'open'}
        share_verified {value 'verified'}
        share_reviewed {value 'reviewed'}

share_reviewed => report_review
```

---

## Testing

The parent's tests register a fake provider of their own and put the app's registry back afterwards, so they run the same with any provider installed, or none. For reports it is `tests/providers.py`, whose exports live in memory and which fails where a test says, and whose `FakeReviewer` trusts and lets review the accounts a test names. They also pin the settings a product may change underneath them: the tests of reports run with open sharing (an autouse fixture) whatever policy the product chose, and the policy's own tests set it themselves.

A provider's tests cannot import the parent's: the `tests` package is left out of a feature's wheel, so the neutral app of a release gate does not have it. report_review brings its own fake provider and mail service.

```python
def test_a_failure_before_the_deliver_step_discards_the_file(report, provider):
    provider.fail["render"] = ProviderUnavailable("the render broke")
    ...
    assert provider.names() == ["render", "discard"]
```

A provider's tests mock the third party one layer below (`requests.request` for one that calls a web service) and check that each answer becomes the right error of the interface.

---

## See also

- [Service locator](/foundations/extensibility/service-locator). Where the providers are registered
- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). A provider composes with its parent
