---
layout: default
title: SPLENT Framework
has_children: true
permalink: /framework
nav_order: 5
---

# SPLENT Framework
{: .no_toc }

`splent_framework` is the core library that every SPLENT product runs on. It wires together Flask, SQLAlchemy, Alembic, Flask-Session, and a feature loading pipeline into a single coherent application factory.
{: .fs-4 .fw-300 }

Developers building features or products almost never call framework internals directly. The CLI scaffolds the right hooks, and the factory wires everything at startup. This section documents the internals for contributors, advanced users, and anyone who wants to understand exactly what happens when `create_app()` runs.
{: .fs-4 .fw-300 }

---

## Architecture

The framework is organised around a **manager pattern**. Each subsystem is owned by a single manager class. The pipeline in `create_app()` runs each manager once, as one step, and the managers are not used again at runtime. `FeatureLoader` and `FeatureLoadOrderResolver` are not pipeline steps. `FeatureManager` creates them as helpers during the feature step.

```
splent_framework/
├── app_factory.py                 create_splent_app, _PIPELINE
├── db.py                          SQLAlchemy singleton (db)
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
│   ├── security_headers_manager.py SecurityHeadersManager
│   ├── cookie_security_manager.py CookieSecurityManager
│   ├── static_cache_manager.py    StaticCacheManager
│   └── csrf_manager.py            CSRFManager
├── blueprints/
│   └── base_blueprint.py          create_blueprint, BaseBlueprint
├── repositories/
│   └── BaseRepository.py          BaseRepository[T]
├── services/
│   ├── BaseService.py             BaseService
│   ├── service_locator.py         register_service, get_service_class, service_proxy
│   └── file_access.py             register_file_access_resolver, send_protected_file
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
├── settings/
│   └── settings_schema.py         register_settings, get_config, setting_value
├── nav/
│   └── nav_registry.py            register_nav_item, get_nav_items
├── search/
│   └── search_registry.py         register_search_source, get_search_sources
├── assets/
│   └── asset_registry.py          register_asset, get_assets
├── i18n/
│   └── text.py                    localized, parse_localized
├── context/
│   └── context_manager.py         Jinja context builder
├── decorators/
│   └── decorators.py              role_required, pass_or_abort
├── markdown/
│   └── render.py                  render_markdown
├── migrations/
│   └── feature_env.py             run_feature_migrations (called from every feature's env.py)
├── utils/
│   ├── path_utils.py              PathUtils
│   ├── pyproject_reader.py        PyprojectReader
│   ├── feature_utils.py           get_features_from_pyproject
│   ├── form_helpers.py            form_success, form_error
│   ├── app_loader.py              get_create_app_in_testing_mode
│   ├── text.py                    slugify
│   └── uvl_resolver.py            resolve_product_uvl (finds the SPL model on disk)
├── translations/                  the framework's own catalog (es), for the pages it draws
├── configuration/
│   ├── default_config.py          Config / DevelopmentConfig / ..., operator_settings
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

`create_app()` in every SPLENT product runs the same pipeline, in this order.

```
create_app(config_name)
  │
  ├── NamespaceManager.init_app()        make declared features importable
  ├── ConfigManager.init_app()           load product or default config
  ├── ProxyManager.init_app()            ProxyFix when SPLENT_TRUSTED_PROXIES > 0
  ├── SecurityHeadersManager.init_app()  security headers on every response
  ├── CookieSecurityManager.init_app()   every cookie Secure when the request came over HTTPS
  ├── StaticCacheManager.init_app()      ?v=<mtime> on asset URLs, long caching
  ├── MigrationManager(app)              init SQLAlchemy + Alembic
  ├── LoggingManager(app)                configure logging
  ├── ErrorHandlerManager(app)           register HTTP error handlers
  ├── LocaleManager(app)                 init Flask-Babel, locale selector
  ├── JinjaManager(app, context)         context processors + template hooks
  ├── CSRFManager.prepare(app)           unbound CSRFProtect, features may exempt views
  ├── FeatureManager(app).register_features()
  │     │
  │     ├── read pyproject.toml feature list
  │     ├── resolve topological load order via UVL (uvl_resolver) and refines
  │     ├── validate refinements, fill RefinementRegistry
  │     ├── find_conflicts between refiners (FeatureError on any)
  │     └── for each feature (in order):
  │           ├── locate symlink in features/
  │           ├── validate src/ structure
  │           ├── add to sys.path + import
  │           ├── call feature.config.inject_config(app)
  │           ├── apply model extensions from refiners
  │           ├── call feature.init_feature(app)
  │           ├── register Blueprint instances
  │           └── register translations/ directory with LocaleManager
  ├── SessionManager(app)                init Flask-Session (SESSION_TYPE comes from a feature)
  ├── CookieSecurityManager.follow_the_request(app)  the session cookie follows the request too
  ├── apply_operator_settings(app)       the .env wins for MAX_CONTENT_LENGTH, SPLENT_COOKIE_SECURE
  └── CSRFManager(app)                   bind CSRFProtect for the whole product
```

See [Application initialization](/framework/application-initialization) for the full breakdown.

---

## What features must provide

A feature loaded by `FeatureManager` must expose certain hooks in its `__init__.py`. The framework calls them in order.

| Hook | Required | Purpose |
|------|----------|---------|
| `<name>_bp = create_blueprint(__name__)` | Expected | Blueprint the framework registers with Flask. Without one the feature loads with a warning; with `strict=True` it is an error |
| `init_feature(app)` | No | One-time setup (register extensions, configure services) |
| `inject_context_vars(app)` | No | Return a dict injected into every Jinja template as globals |

One more hook lives in `config.py` (optional, at the feature root).

| Hook | Required | Purpose |
|------|----------|---------|
| `inject_config(app)` | No | Modify `app.config` before any blueprint is registered |

---

## Manager reference

| Manager | File | Responsibility |
|---------|------|---------------|
| `ConfigManager` | `managers/config_manager.py` | Load product or default config into `app.config` |
| `MigrationManager` | `managers/migration_manager.py` | SQLAlchemy + Flask-Migrate + `splent_migrations` table |
| `FeatureManager` | `managers/feature_manager.py` | High-level feature registration orchestrator |
| `FeatureLoader` | `managers/feature_loader.py` | Full pipeline for a single feature (resolve → validate → import → integrate) |
| `FeatureLoadOrderResolver` | `managers/feature_order.py` | Kahn topological sort using UVL constraints |
| `NamespaceManager` | `managers/namespace_manager.py` | Puts the declared features of the active product on `sys.path` and imports their org namespaces |
| `SessionManager` | `managers/session_manager.py` | Flask-Session (Redis-backed or filesystem) |
| `ProxyManager` | `managers/proxy_manager.py` | Werkzeug `ProxyFix` for `SPLENT_TRUSTED_PROXIES` reverse proxies (prefix and port only with `SPLENT_TRUSTED_PROXY_HEADERS`) |
| `CSRFManager` | `managers/csrf_manager.py` | Flask-WTF `CSRFProtect` for every form, off when `WTF_CSRF_ENABLED` is false |
| `LoggingManager` | `managers/logging_manager.py` | Log handlers, with a product `logging.py` override |
| `JinjaManager` | `managers/jinja_manager.py` | Context processors + template hook globals |
| `SecurityHeadersManager` | `managers/security_headers_manager.py` | nosniff, frame, referrer and permissions policies, `no-store` for signed-in users, HSTS over HTTPS, opt-in CSP |
| `CookieSecurityManager` | `managers/cookie_security_manager.py` | Marks every cookie `Secure` when the request arrived over HTTPS (`SPLENT_COOKIE_SECURE` unset), the session cookie included |
| `StaticCacheManager` | `managers/static_cache_manager.py` | `?v=<mtime>` on every asset URL, a year of caching for a matching version |
| `ErrorHandlerManager` | `managers/error_handler_manager.py` | 400/401/403/404/413/500 error handlers with product override, the 403 page inside the product's shell |
| `LocaleManager` | `managers/locale_manager.py` | Flask-Babel initialization, the framework's own catalog, per-feature translation directory registration |

---

## Base classes reference

| Class | File | What it gives you |
|-------|------|------------------|
| `BaseBlueprint` | `blueprints/base_blueprint.py` | Blueprint with automatic asset routing |
| `BaseRepository[T]` | `repositories/BaseRepository.py` | Generic CRUD over a SQLAlchemy model |
| `BaseService` | `services/BaseService.py` | Service layer wrapping a repository |
| `BaseSeeder` | `seeders/BaseSeeder.py` | Database seeding abstraction with error handling |

---

## Docs in this section

| Page | What it covers |
|------|---------------|
| [Application initialization](/framework/application-initialization) | `create_app()` factory, manager wiring, initialization order |
| [Configuration](/framework/configuration) | Config hierarchy (framework defaults → product → feature) |
| [Feature loading](/framework/feature-loading) | `FeatureManager`, `FeatureLoader`, `FeatureLoadOrderResolver`, `FeatureRef` |
| [Architecture layers](/framework/architecture-layers) | `BaseBlueprint`, `BaseRepository`, `BaseService`, `BaseSeeder` |
| [Database](/framework/database) | `db` singleton, `MigrationManager`, `splent_migrations` table |
| [Template system](/framework/template-system) | `JinjaManager`, template hooks, `inject_context_vars` |
| [Signals](/framework/signals) | `define_signal`, `connect_signal`, the signal registry, `product:signals` |
| [Internationalization (i18n)](/framework/i18n) | `LocaleManager`, per-feature translations, Flask-Babel integration |
| [Theme system](/framework/theme-system) | `splent_feature_theme`, the public and admin shells, design tokens, skins, `SITE_*` config |
| [Testing](/contributing/testing-the-framework) | pytest fixtures, test client, DB isolation |
