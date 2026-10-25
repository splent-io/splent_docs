---
layout: default
title: captcha
parent: Feature catalog
permalink: /catalog/captcha
feature: splent_feature_captcha
---

# captcha
{: .no_toc }

The captcha every form of a product shares. It decides which forms ask for an answer, draws the widget in them and checks the answer on submit, once, for whichever provider the product installs. A concrete parent: captcha has the code, and each provider only implements its `CaptchaService` interface and registers it.

- **Package** [`splent-io/splent_feature_captcha`](https://git.splent.io/splent-io/splent_feature_captcha)
- **Requires** no feature
- **Works with** the features whose forms it protects: auth, reset, signup, contact, comments, careers
- **In the OpenHubs line** optional, in `identidad`, with its providers as an alternative group and the [parameter nodes](/catalog/openhubs#parameter-nodes) of `CAPTCHA_PROTECTED_FORMS`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The providers

A product installs `captcha` and exactly one provider.

| Provider | What the visitor sees | Keys |
|----------|-----------------------|------|
| `splent_feature_captcha_image` | An image of a few characters the product draws itself, or a few digits read out for whoever cannot see it. No keys and no third party, so it works offline | None. `CAPTCHA_IMAGE_MAX_AGE`, `CAPTCHA_IMAGE_MAX_IMAGES`, `CAPTCHA_IMAGE_WINDOW_SECONDS` and `CAPTCHA_IMAGE_ALTERNATIVE` tune it |
| `splent_feature_recaptcha` | Google reCAPTCHA v2 | `RECAPTCHA_SITE_KEY`, `RECAPTCHA_SECRET_KEY`, or the panel's `/admin/captcha` |
| `splent_feature_cloudflare` | Cloudflare Turnstile | `TURNSTILE_SITE_KEY`, `TURNSTILE_SECRET_KEY`, or the panel's `/admin/captcha` |

The key defaults of recaptcha and cloudflare are the providers' test keys, which always pass, so development works with no setup and a live site sets its own pair. Each provider requires `captcha`, and imports it as it loads, so `captcha` loads first.

## The forms it protects

`CAPTCHA_PROTECTED_FORMS` names them, by the name of their submitting signal. None of the features behind them is required: a form whose feature is not installed never sends its signal, and its check never runs.

| Form | Name | Widget | Check |
|------|------|--------|-------|
| Sign-up | `signup` | captcha fills `signup.form_fields` | `signup-submitting` |
| Login | `login` | captcha fills `auth.login.form_fields` | `login-submitting` |
| Reset link | `reset` | captcha fills `reset.form_fields` | `reset-submitting` |
| Contact, comments, careers | `contact`, `comment`, `careers` | The form calls `captcha_widget()` | `contact-submitting`, `comment-submitting`, `careers-submitting` |

The default is the sign-up alone. A form left out goes through without asking the provider, and its widget is not drawn. On the first request the log names any form the setting names that the product does not have, and says captcha protects nothing when that leaves none. No released auth sends `login-submitting` yet, so naming `login` protects nothing until one does.

## A form of your own

```html
<form method="post">
  {% raw %}{% if captcha_widget is defined %}
    {{ captcha_script() }}
    {{ captcha_widget() }}
  {% endif %}{% endraw %}
  <button type="submit">Send</button>
</form>
```

A route that checks the answer itself goes through the service locator, so it works with every provider.

```python
from splent_framework.services.service_locator import service_proxy

captcha = service_proxy("CaptchaService")
if not captcha.verify(captcha.token_from(request.form), request.remote_addr):
    ...
```

## Writing a provider

```python
from markupsafe import Markup
from splent_io.splent_feature_captcha import CaptchaService, register_captcha_provider


class MyCaptchaService(CaptchaService):
    field_name = "my-captcha"

    def widget(self):
        return Markup('<input name="my-captcha" required>')

    def verify(self, token, remoteip=None):
        return token == "..."


def init_feature(app):
    register_captcha_provider(app, MyCaptchaService)
```

`field_name`, `widget()` and `verify()` are required, `script_tag()` and `enabled()` are not. `register_captcha_provider` refuses a class that does not subclass `CaptchaService` or misses a member, and a second provider. The provider is registered under `CaptchaService` in the service locator, which captcha owns, so a refiner can still replace it. See [Service interfaces](/foundations/extensibility/service-interfaces).

A provider from before captcha (captcha_image 0.1, cloudflare 0.2, recaptcha 0.3) registered `CaptchaService` itself and chose its forms. captcha installed next to one asks it nothing and leaves the forms to it, and the log says to upgrade it. A product upgrades its provider in the same change that adds captcha.

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `CAPTCHA_PROTECTED_FORMS` | list | `["signup"]` | derivation | The forms whose submissions are checked, by the name of their signal. Items among `signup`, `login`, `reset`, `contact`, `comment`, `careers`. A node of the feature model (`uvl`). |
