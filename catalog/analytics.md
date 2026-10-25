---
layout: default
title: analytics
parent: Feature catalog
permalink: /catalog/analytics
feature: splent_feature_analytics
---

# analytics
{: .no_toc }

Visit counts without cookies, so without a consent banner: [Plausible](https://plausible.io) or [Matomo](https://matomo.org), in the cloud or self-hosted. Off until the deployment gives the script and the site, so nothing is loaded by default.

- **Package** [`splent-io/splent_feature_analytics`](https://git.splent.io/splent-io/splent_feature_analytics)
- **Requires** no feature
- **Works with** legal, whose privacy notice lists the provider as a third party
- **In the OpenHubs line** optional, in `plataforma`

## What a page gets

The tag goes at the end of every page of both shells, in the `layout.scripts` slot, with the request's [CSP nonce](/framework/menus-and-shells#the-csp-nonce), so no inline script is needed. Plausible gets its script with the site's domain. Matomo gets this feature's `matomo.js`, which tells Matomo to set no cookie and to record the page and the referrer without their query strings.

## What is never counted

- **The excluded paths** of `ANALYTICS_EXCLUDED_PATHS` and everything under them, segment by segment, so `/api` excludes `/api/v1/datasets` and not `/apidocs`. By default the administration, the account pages, the sign-in, sign-up and sign-out, the reset and confirmation links, the developer pages, the API and the providers' returns.
- **The pages of a signed-in account**, unless `ANALYTICS_SIGNED_IN`.
- **Every page that holds a token**, whatever its path. Those go through auth's `keep_token_private`, which sends no Referer, and a response that sends no Referer has the tag taken out before it leaves.

A product that sends a Content-Security-Policy names the provider's host in `script-src` and `connect-src`, or uses the nonce with `'strict-dynamic'`, and the feature says at start when the policy would block the script. At start it also refuses a Matomo site that is not a number, and in production a script over plain http, or a script without a site.

```
ANALYTICS_SCRIPT_URL=https://plausible.io/js/script.js
ANALYTICS_SITE_ID=uvlhub.io
```

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `ANALYTICS_PROVIDER` | enum | `"plausible"` | derivation | Who counts the visits. One of `plausible`, `matomo`. |
| `ANALYTICS_SCRIPT_URL` | url | `""` | deploy | The provider's script. Empty loads nothing. |
| `ANALYTICS_SITE_ID` | str | `""` | deploy | The site's domain in Plausible, or its id in Matomo. Matches `[A-Za-z0-9.:_-]{1,253}`. |
| `ANALYTICS_EXCLUDED_PATHS` | list | `["/admin", "/account", "/login", "/logout", "/signup", "/reset", "/confirmemail", "/confirm_email_change", "/confirm_user", "/developer", "/api", "/orcid", "/github", "/legal/accept"]` | derivation | The paths, and everything under them, never counted. Matches `/.*`. |
| `ANALYTICS_SIGNED_IN` | bool | `false` | derivation | Whether the pages of a signed-in account are counted. |
