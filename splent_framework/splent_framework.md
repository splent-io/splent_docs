---
layout: default
title: SPLENT Framework
has_children: true
permalink: /framework
nav_order: 5
---

# SPLENT Framework
{: .no_toc }

`splent_framework` is the library every SPLENT product runs on. It wires Flask, SQLAlchemy, Alembic, Flask-Session and a feature loading pipeline into one application factory. The CLI scaffolds the hooks features need and the factory wires everything at startup, so these pages are for contributors and for anyone who wants to know what happens when `create_app()` runs.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 290" role="img" aria-labelledby="fw-fig-title">
  <title id="fw-fig-title">How a product, the framework and its features fit together</title>
  <defs>
    <marker id="fw-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRODUCT</text>
  <rect x="20" y="34" width="170" height="92" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="60" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">create_app()</text>
  <text x="36" y="82" font-size="11" fill="var(--fg-muted)">its only code is a call</text>
  <text x="36" y="100" font-size="11" fill="var(--fg-muted)">to create_splent_app</text>

  <line x1="192" y1="80" x2="226" y2="80" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fw-arrow)"/>

  <text x="230" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FRAMEWORK, ONE PIPELINE</text>
  <rect x="230" y="34" width="240" height="236" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <rect x="246" y="48" width="208" height="30" rx="15" fill="var(--bg-panel)"/>
  <text x="350" y="68" text-anchor="middle" font-size="12" fill="var(--fg)">config, proxies, security</text>
  <rect x="246" y="86" width="208" height="30" rx="15" fill="var(--bg-panel)"/>
  <text x="350" y="106" text-anchor="middle" font-size="12" fill="var(--fg)">database, logging, errors</text>
  <rect x="246" y="124" width="208" height="30" rx="15" fill="var(--bg-panel)"/>
  <text x="350" y="144" text-anchor="middle" font-size="12" fill="var(--fg)">locale, Jinja, CSRF</text>
  <rect x="246" y="162" width="208" height="30" rx="15" fill="var(--brand)"/>
  <text x="350" y="182" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="#ffffff">FeatureManager</text>
  <rect x="246" y="200" width="208" height="30" rx="15" fill="var(--bg-panel)"/>
  <text x="350" y="220" text-anchor="middle" font-size="12" fill="var(--fg)">sessions, .env wins, CSRF</text>
  <text x="350" y="256" text-anchor="middle" font-size="11" fill="var(--fg-muted)">21 steps, fixed order</text>

  <path d="M 456 177 H 478 V 80 H 496" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fw-arrow)"/>

  <text x="500" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FEATURES</text>
  <rect x="500" y="34" width="240" height="92" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="516" y="58" font-size="12.5" font-weight="600" fill="var(--fg-strong)">Each declared feature</text>
  <text x="516" y="80" font-size="11" fill="var(--fg-muted)">in UVL order, refiners after bases</text>
  <text x="516" y="98" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">inject_config, init_feature</text>
  <text x="516" y="114" font-size="11" fill="var(--fg-muted)">blueprints, models, hooks</text>

  <line x1="620" y1="128" x2="620" y2="154" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fw-arrow)"/>
  <text x="630" y="146" font-size="11" fill="var(--fg-muted)">fill</text>

  <text x="500" y="152" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">REGISTRIES</text>
  <rect x="500" y="158" width="240" height="112" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <g font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">
    <text x="516" y="182">template hooks</text>
    <text x="636" y="182">signals</text>
    <text x="516" y="202">services</text>
    <text x="636" y="202">nav items</text>
    <text x="516" y="222">assets</text>
    <text x="636" y="222">settings</text>
    <text x="516" y="242">search</text>
    <text x="636" y="242">file access</text>
    <text x="516" y="262">admin resources</text>
    <text x="636" y="262">menus</text>
  </g>
</svg>
<figcaption>The product hands its app to the framework's pipeline. One step loads the features, which register what they offer in the framework's registries.</figcaption>
</figure>

---

## Package layout

Each subsystem belongs to one manager class. The pipeline in `create_splent_app()` runs each manager once, as one step, and the managers are not used again at runtime. `FeatureLoader` and `FeatureLoadOrderResolver` are not pipeline steps, `FeatureManager` creates them during the feature step.

```
splent_framework/
├── app_factory.py                 create_splent_app, _PIPELINE
├── db.py                          SQLAlchemy singleton (db)
├── optional.py                    optional_module, optional_attr
├── managers/
│   ├── config_manager.py          ConfigManager, resolve_config_name
│   ├── migration_manager.py       MigrationManager
│   ├── feature_manager.py         FeatureManager
│   ├── feature_loader.py          FeatureLoader + collaborators
│   ├── feature_order.py           FeatureLoadOrderResolver
│   ├── namespace_manager.py       NamespaceManager
│   ├── session_manager.py         SessionManager
│   ├── jinja_manager.py           JinjaManager
│   ├── error_handler_manager.py   ErrorHandlerManager
│   ├── locale_manager.py          LocaleManager
│   ├── logging_manager.py         LoggingManager
│   ├── proxy_manager.py           ProxyManager
│   ├── security_headers_manager.py SecurityHeadersManager, csp_nonce
│   ├── cookie_security_manager.py CookieSecurityManager
│   ├── static_cache_manager.py    StaticCacheManager
│   ├── task_manager.py            TaskManager (checks TASKS_MODE at start)
│   ├── health_manager.py          HealthManager, the /healthz and /readyz probes
│   ├── csrf_manager.py            CSRFManager
│   └── db_manager.py              MigrateManager, an alias of MigrationManager
├── blueprints/
│   └── base_blueprint.py          create_blueprint, BaseBlueprint
├── repositories/
│   └── BaseRepository.py          BaseRepository[T]
├── services/
│   ├── BaseService.py             BaseService
│   ├── service_locator.py         register_service, get_service_class, service_proxy
│   └── file_access.py             register_file_access_resolver, resolve_file_access, send_protected_file
├── seeders/
│   └── BaseSeeder.py              BaseSeeder, SeederError
├── hooks/
│   └── template_hooks.py          Template hook registry
├── signals/
│   ├── registry.py                Signal registry (register_signal, get_registry)
│   └── signal_utils.py            define_signal, connect_signal
├── refinement/
│   ├── parser.py                  parse_extensible, parse_refinement
│   ├── validator.py               validate_refinements
│   ├── conflicts.py               find_conflicts, RefinerFacts, BaseFacts, Conflict
│   ├── facts.py                   collect_runtime_facts (boot conflict check)
│   ├── templates.py               loader for declared template overrides
│   ├── registry.py                RefinementRegistry, RefinementEntry
│   └── model_extender.py          apply_model_mixin
├── admin/
│   └── registry.py                register_admin_resource, AdminResource
├── audit/
│   └── __init__.py                record_event, register_audit_recorder
├── observability/
│   └── __init__.py                report_degraded, register_degradation_reporter, request_id
├── health/
│   └── __init__.py                register_readiness_check, register_readiness_listener
├── tasks/
│   ├── registry.py                task, TaskSpec
│   ├── dispatch.py                enqueue, get_run, wait, TaskSettings
│   ├── runs.py                    TaskRun, its statuses, report_progress, reporting
│   ├── backends.py                the sync, thread and rq executors
│   └── worker.py                  python -m splent_framework.tasks.worker
├── storage/
│   └── __init__.py                feature_storage, register_storage_move, /files/<feature>/...
├── cache/
│   └── __init__.py                feature_cache
├── fetch/
│   └── __init__.py                fetch, Fetched, FetchError
├── api/
│   └── __init__.py                Problem, paginate, page_answer, conditional, accepted, deprecate
├── ratelimit/
│   └── __init__.py                SharedThrottle, rate_limited, use_table, client_ip
├── guard/
│   └── __init__.py                form_guard, Refused
├── keys/
│   └── __init__.py                purpose_key, serializer, KeyRing (SPLENT_DERIVED_KEYS)
├── params/
│   ├── schema.py                  [tool.splent.config_schema]: parse_schema, Param, breaking_changes
│   └── runtime.py                 param, the parameters of the loaded features
├── settings/
│   └── settings_schema.py         register_settings, get_config, setting_value
├── nav/
│   ├── nav_registry.py            register_nav_item, get_nav_items
│   └── menu_registry.py           register_menu_item, register_user_menu_item, menu_sections
├── layout/
│   └── shells.py                  shell (the layout a page extends, by shell)
├── search/
│   ├── search_registry.py         register_search_source, register_search_field, resolve_search_hits
│   └── schema.py                  text, keyword, nested..., register_search_facet, register_search_sort
├── ui/
│   ├── __init__.py                the page script in layout.scripts
│   └── static/splent-ui.js        data-confirm, data-copy, data-reveal, data-busy, SPLENT.fetch/json/notify
├── site/
│   └── __init__.py                site_name, site_timezone, local_now, local_today
├── urls/
│   └── __init__.py                site_root, external_url_for, has_endpoint, safe_next_url
├── roles/
│   └── __init__.py                PANEL_ROLES, ADMIN_ROLES
├── content/
│   └── __init__.py                unique_slug, public_or_preview
├── pages/
│   └── __init__.py                page_of, pager
├── sitemap/
│   └── __init__.py                register_sitemap, /sitemap.xml
├── assets/
│   └── asset_registry.py          register_asset, get_assets (per shell)
├── i18n/
│   └── text.py                    localized, parse_localized
├── context/
│   └── context_manager.py         Jinja context builder
├── decorators/
│   └── decorators.py              role_required, has_role, register_access_policy
├── markdown/
│   └── render.py                  render_markdown
├── rich_text/
│   └── sanitize.py                sanitize_html (the rich_text filter)
├── migrations/
│   └── feature_env.py             run_feature_migrations (called from every feature's env.py)
├── utils/
│   ├── path_utils.py              PathUtils, protected_uploads_dir
│   ├── pyproject_reader.py        PyprojectReader
│   ├── feature_utils.py           get_features_from_pyproject
│   ├── form_helpers.py            form_success, form_error, form_int
│   ├── app_loader.py              get_create_app_in_testing_mode
│   ├── text.py                    slugify, summary (the summary filter)
│   └── uvl_resolver.py            resolve_product_uvl (finds the SPL model on disk)
├── translations/                  the framework's own catalog (es), for the pages it draws
├── configuration/
│   ├── default_config.py          Config / DevelopmentConfig / ..., operator_settings
│   ├── layers.py                  the trace product:config shows, key by key
│   └── configuration.py           uploads_folder_name, get_app_version, is_production
├── environment/
│   └── host.py                    get_host_for_testing and friends
├── fixtures/
│   └── fixtures.py                pytest fixtures
├── helpers/
│   └── test_helpers_auth.py       login, logout test helpers
├── bootstraps/
│   └── locustfile_bootstrap.py    discover_locustfiles, load_locustfiles
├── locust/
│   └── common.py                  get_csrf_token
└── selenium/
    └── common.py                  initialize_driver, close_driver
```

---

## Initialization sequence

`create_app()` runs the same 21 steps in every product, from making the declared features importable to wrapping the app in its health probes, with `FeatureManager` in the middle. [Application initialization](/framework/application-initialization) has the order, why each step sits where it does, and what every step does.

---

## What features must provide

`FeatureManager` calls these in order.

| Hook | Where | Required | Purpose |
|------|-------|----------|---------|
| `inject_config(app)` | `config.py`, at the feature root | No | Modify `app.config` before any blueprint is registered |
| `init_feature(app)` | `__init__.py` | No | One-time setup (register services, hooks, extensions) |
| `<name>_bp = create_blueprint(__name__)` | `__init__.py` | Expected | The blueprint registered with Flask. Without one the feature loads with a warning, with `strict=True` it is an error |
| `inject_context_vars(app)` | `__init__.py` | No | A dict merged into every template's context |

---

## Manager reference

| Manager | File | Responsibility |
|---------|------|---------------|
| `ConfigManager` | `managers/config_manager.py` | Load the product's or the default config into `app.config` |
| `MigrationManager` | `managers/migration_manager.py` | SQLAlchemy, Flask-Migrate and the `splent_migrations` table |
| `FeatureManager` | `managers/feature_manager.py` | Orchestrates feature registration |
| `FeatureLoader` | `managers/feature_loader.py` | Loads one feature (resolve, validate, import, integrate) |
| `FeatureLoadOrderResolver` | `managers/feature_order.py` | Kahn topological sort on UVL constraints and refinements |
| `NamespaceManager` | `managers/namespace_manager.py` | Puts the active product's declared features on `sys.path` and imports their org namespaces |
| `SessionManager` | `managers/session_manager.py` | Flask-Session, backend chosen by a session feature |
| `ProxyManager` | `managers/proxy_manager.py` | Werkzeug `ProxyFix` for `SPLENT_TRUSTED_PROXIES` (prefix and port only with `SPLENT_TRUSTED_PROXY_HEADERS`) |
| `CSRFManager` | `managers/csrf_manager.py` | Flask-WTF `CSRFProtect` for every form, off when `WTF_CSRF_ENABLED` is false |
| `LoggingManager` | `managers/logging_manager.py` | Log handlers, with a product `logging.py` override |
| `JinjaManager` | `managers/jinja_manager.py` | Context processor, Jinja globals (template hooks among them) and the `rich_text` filter |
| `SecurityHeadersManager` | `managers/security_headers_manager.py` | nosniff, frame, referrer and permissions policies, `no-store` for signed-in users, HSTS over HTTPS, opt-in CSP, the request's nonce (`csp_nonce`) |
| `CookieSecurityManager` | `managers/cookie_security_manager.py` | Marks every cookie `Secure` when the request arrived over HTTPS (`SPLENT_COOKIE_SECURE` unset), the session cookie included |
| `StaticCacheManager` | `managers/static_cache_manager.py` | `?v=<mtime>` on every asset URL, a year of caching for a matching version |
| `TaskManager` | `managers/task_manager.py` | Reads `TASKS_MODE` once the config is final, stops the app on a mode that cannot work, and adds the `tasks` readiness check in `rq` mode |
| `HealthManager` | `managers/health_manager.py` | The WSGI middleware of `/healthz` and `/readyz`, around every other one |
| `ErrorHandlerManager` | `managers/error_handler_manager.py` | 400, 401, 403, 404, 413 and 500 handlers with product override, the 403 page inside the product's shell |
| `LocaleManager` | `managers/locale_manager.py` | Flask-Babel, the framework's own catalog, per-feature translation directories |

---

## Base classes reference

| Class | File | What it gives you |
|-------|------|------------------|
| `BaseBlueprint` | `blueprints/base_blueprint.py` | Blueprint with automatic template folder and asset routes |
| `BaseRepository[T]` | `repositories/BaseRepository.py` | Generic CRUD over a SQLAlchemy model |
| `BaseService` | `services/BaseService.py` | Service layer wrapping a repository |
| `BaseSeeder` | `seeders/BaseSeeder.py` | Database seeding with error handling |

---

## Docs in this section

| Page | What it covers |
|------|---------------|
| [Application initialization](/framework/application-initialization) | `create_app()` factory, manager wiring, initialization order |
| [Configuration](/framework/configuration) | Config layers (framework defaults, product, features, operator) |
| [Feature loading](/framework/feature-loading) | `FeatureManager`, `FeatureLoader`, `FeatureLoadOrderResolver`, `FeatureRef` |
| [Architecture layers](/framework/architecture-layers) | `BaseBlueprint`, `BaseRepository`, `BaseService`, `BaseSeeder` |
| [Database](/framework/database) | `db` singleton, `MigrationManager`, `splent_migrations` table |
| [Template system](/framework/template-system) | `JinjaManager`, template hooks, `inject_context_vars`, the page script (`data-confirm`, `SPLENT.json`, `SPLENT.notify`) |
| [Signals](/framework/signals) | `define_signal`, `connect_signal`, the signal registry, `product:signals` |
| [Internationalization (i18n)](/framework/i18n) | `LocaleManager`, per-feature translations, Flask-Babel integration |
| [Access control](/framework/access-control) | `role_required`, `has_role`, `register_access_policy`, the panel role conventions, file access resolvers |
| [Menus and shells](/framework/menus-and-shells) | `register_menu_item`, the menus a shell draws, `shell()`, assets per shell, `csp_nonce()` |
| [Audit and reports](/framework/audit-and-reports) | `record_event`, `report_degraded`, `request_id`, readiness listeners |
| [Background tasks](/framework/tasks) | `@task`, `enqueue`, `TASKS_MODE`, the rq worker, `report_progress` |
| [Storage](/framework/storage) | `feature_storage`, public and private files, scratch folders, locks, `storage:migrate` |
| [HTTP APIs](/framework/http-apis) | problem+json errors, `paginate`, `conditional`, `accepted`, `deprecate` |
| [Rate limits and forms](/framework/rate-limits-and-forms) | `SharedThrottle`, `rate_limited`, `form_guard` |
| [The site](/framework/site) | `site_name`, `local_now`, `external_url_for`, `safe_next_url`, `optional_module`, the role groups |
| [Content helpers](/framework/content) | `unique_slug`, `public_or_preview`, `page_of` and `pager`, the sitemap, `summary`, `form_int` |
| [Cache](/framework/cache) | `feature_cache`, Redis or memory |
| [Fetching URLs](/framework/fetch) | `fetch`, reading an address someone typed without reaching the server's network |
| [Search](/framework/search) | `register_search_source`, fields, facets and sorts |
| [Theme system](/framework/theme-system) | The public and admin shells, the order of stylesheets, design tokens, skins |
| [Testing](/contributing/testing-the-framework) | pytest fixtures, test client, DB isolation |
