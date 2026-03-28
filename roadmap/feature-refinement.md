# Feature Refinement: Inheritance, Override, and Extension

> Internal design study — March 2026

---

## The problem

Today, if a developer needs to change anything inside a feature (a route, a template, a service, a model field), the only option is to **fork the entire feature** or create a new one that duplicates functionality. This kills reusability — which is the whole point of SPL.

Concrete examples that require a fork today:

| I want to... | Why I can't |
|---|---|
| Add a `phone` field to the `User` model | `User` belongs to `splent_feature_auth`. No extension mechanism. |
| Change the login template design | `auth/login_form.html` is inside auth's `templates/`. No override. |
| Add 2FA to the authentication service | `AuthenticationService` is hardcoded in auth's `services.py`. No replacement. |
| Add `/login/sso` to auth's blueprint | `auth_bp` is owned by auth. Can't add routes to another feature's blueprint. |
| Change the sidebar hook content | `register_template_hook` is additive only. Can't replace. |

---

## Current architecture (what exists)

### Feature registration pipeline

```
FeatureManager.register_features()
  → Read pyproject.toml [tool.splent.features]
  → Resolve load order via UVL (topological sort)
  → For each feature:
      1. Parse entry → FeatureRef
      2. Resolve directory (symlinks or pip)
      3. Validate structure (src/org/name/)
      4. Import package + submodules (routes, models, hooks)
      5. Integrate into Flask:
         a. inject_config(app) from config.py
         b. init_feature(app) from __init__.py
         c. Auto-discover and register all Blueprint instances
```

### Feature contract (declarative, in pyproject.toml)

```toml
[tool.splent.contract]
description = "Authentication feature"

[tool.splent.contract.provides]
routes     = ["/login", "/logout", "/signup/"]
blueprints = ["auth_bp"]
models     = ["User"]
services   = ["AuthenticationService"]
hooks      = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]
docker     = []

[tool.splent.contract.requires]
features   = []
env_vars   = []
```

### Extension mechanisms available today

| Mechanism | Type | Can override? |
|-----------|------|--------------|
| `init_feature(app)` | Free-form code execution | Can do anything (no contract) |
| Blueprints / routes | Registration | No — first registered wins |
| Models (`db.Model`) | Declaration | No — column set is fixed |
| Services (`BaseService`) | Instantiation | No — class is hardcoded |
| Templates | Directory-based resolution | No formal override (Flask loader order is implicit) |
| Signals (Blinker) | Pub/sub | Additive only (react, can't intercept) |
| Template hooks | Slot injection | Additive only (append, can't replace) |
| Contract | Declarative metadata | Read by `feature:diff`, not enforced at runtime |

---

## Proposed design: three pillars

### Pillar 1 — Formal Feature Manifest (what a feature exposes and what's extensible)

Today the engagement contract is implicit: `init_feature(app)` does whatever it wants, blueprints are auto-discovered, imports happen at module level. The manifest formalizes this.

#### In each feature's `__init__.py`:

```python
from splent_framework.feature import FeatureManifest

class Manifest(FeatureManifest):
    name = "auth"

    # What this feature provides
    provides_blueprints = ["auth_bp"]
    provides_models = ["User"]
    provides_services = {"authentication": AuthenticationService}
    provides_signals = ["user_registered"]
    provides_hooks = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]

    # What can be overridden or extended by other features
    extensible_services = ["authentication"]
    extensible_templates = [
        "auth/login_form.html",
        "auth/signup_form.html",
    ]
    extensible_models = {
        "User": {
            "allow_new_columns": True,
            "allow_override_methods": ["check_password", "set_password"],
        }
    }
    extensible_hooks = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]
```

#### What the manifest enables:

- **Runtime validation**: The framework can verify at startup that only declared extension points are being overridden.
- **Tooling**: `feature:xray` can show exactly what's extensible without reading source code.
- **Documentation**: The manifest IS the documentation of the feature's public API.
- **Backwards compatibility**: Features without a manifest work exactly as today (no `extensible_*` = nothing can be overridden).

---

### Pillar 2 — Refinement system (inheritance + override)

A feature can declare that it **refines** another feature. The framework loads the base feature first, then applies the refinement.

#### Declaration in pyproject.toml:

```toml
# splent_feature_auth_2fa/pyproject.toml
[tool.splent]
refines = "splent_feature_auth"

[tool.splent.refinement]
overrides_services = ["authentication"]
extends_models = ["User"]
overrides_templates = ["auth/login_form.html"]
adds_routes = ["/login/2fa", "/login/2fa/verify"]
```

#### How it works at framework level:

**Service override:**

```python
# splent_feature_auth_2fa/services.py
from splent_io.splent_feature_auth.services import AuthenticationService

class AuthenticationService2FA(AuthenticationService):
    """Extends base auth with TOTP 2FA."""

    def login(self, email, password, remember=True):
        # Base authentication
        user = self.repository.get_by_email(email)
        if user is None or not user.check_password(password):
            return False

        # 2FA check
        if user.totp_secret:
            # Don't login yet — redirect to 2FA form
            return "2fa_required"

        login_user(user, remember=remember)
        return True
```

The `FeatureIntegrator` would detect the refinement and replace the service in the app registry:

```python
# Framework pseudo-code for service override
if feature.refines and "authentication" in feature.refinement.overrides_services:
    # Validate the base feature declared this service as extensible
    base_manifest = get_manifest(feature.refines)
    if "authentication" not in base_manifest.extensible_services:
        raise FeatureError(
            f"Service 'authentication' is not declared as extensible by {feature.refines}"
        )
    # Replace in app registry
    app.authentication_service = feature.services["authentication"]
```

**Model extension:**

```python
# splent_feature_auth_2fa/models.py
from splent_io.splent_feature_auth.models import User

# Mixin that adds columns to User
class UserTOTPMixin:
    totp_secret = db.Column(db.String(32), nullable=True)
    totp_enabled = db.Column(db.Boolean, default=False)
```

The framework would apply the mixin to the base model at startup, before SQLAlchemy metadata is finalized:

```python
# Framework pseudo-code for model extension
if feature.refines and "User" in feature.refinement.extends_models:
    base_model = get_model("User")
    mixin = feature.model_mixins["User"]
    # Dynamically add columns from mixin to base model
    for col_name, col in mixin.__dict__.items():
        if isinstance(col, db.Column):
            base_model.__table__.append_column(col.copy())
```

**Migration handling**: The refinement feature owns its own `migrations/` directory. `db:migrate` generates migrations for the new columns under the refinement feature's Alembic branch, not the base feature's.

**Template override:**

```
splent_feature_auth_2fa/
└── templates/
    └── auth/                    # Same directory structure as base
        └── login_form.html      # Overrides auth's login_form.html
```

The framework would configure Flask's Jinja loader to check refinement templates BEFORE base templates:

```python
# Framework pseudo-code for template override
if feature.refines:
    # Insert refinement template dir before base feature's template dir
    app.jinja_loader.searchpath.insert(
        base_feature_index,
        feature.template_path
    )
```

**Route addition:**

```python
# splent_feature_auth_2fa/routes.py
from splent_io.splent_feature_auth import auth_bp

@auth_bp.route("/login/2fa", methods=["GET", "POST"])
def two_factor():
    # 2FA verification form
    ...

@auth_bp.route("/login/2fa/verify", methods=["POST"])
def verify_2fa():
    # Verify TOTP code
    ...
```

The refinement feature can add routes to the base feature's blueprint because it imports it directly. The framework validates that only declared routes (`adds_routes`) are registered.

---

### Pillar 3 — X-Ray CLI (visibility into what's extended and overridden)

Without tooling, refinement becomes chaos. The developer needs to see at a glance what's happening.

#### Commands:

```bash
splent feature:xray                        # Full product x-ray
splent feature:xray auth                   # Single feature
splent feature:xray --services             # Only services
splent feature:xray --templates            # Only templates
splent feature:xray --models               # Only models
splent feature:xray --routes               # Only routes
```

#### Output:

```
  Feature X-Ray — sample_splent_app

  splent_feature_auth
    services:
      AuthenticationService     ← overridden by: splent_feature_auth_2fa
    templates:
      auth/login_form.html      ← overridden by: splent_feature_auth_2fa
      auth/signup_form.html     (original)
    models:
      User                      ← extended by: splent_feature_auth_2fa (+totp_secret, +totp_enabled)
    routes:
      /login                    (original)
      /login/2fa                ← added by: splent_feature_auth_2fa
      /login/2fa/verify         ← added by: splent_feature_auth_2fa
      /logout                   (original)
      /signup/                  (original)
    hooks:
      layout.anonymous_sidebar  (original)
      layout.authenticated_sidebar  (original)
    signals:
      user_registered           → connected by: splent_feature_profile

  splent_feature_profile
    (no refinements applied)
    services:
      UserProfileService        (original)
    models:
      UserProfile               (original)
    routes:
      /profile/edit             (original)
```

#### Validation mode:

```bash
splent feature:xray --validate
```

```
  Validation — sample_splent_app

  ✅ splent_feature_auth_2fa overrides auth/AuthenticationService — allowed (extensible_services)
  ✅ splent_feature_auth_2fa overrides auth/login_form.html — allowed (extensible_templates)
  ✅ splent_feature_auth_2fa extends auth/User — allowed (extensible_models)
  ❌ splent_feature_custom_login overrides auth/logout route — NOT allowed (not in extensible)

  1 violation found.
```

---

## UVL integration

Refinement features would declare a `refines` constraint in UVL:

```uvl
features
    sample_splent_app
        mandatory
            auth {org 'splent-io', package 'splent_feature_auth'}
        optional
            auth_2fa {org 'splent-io', package 'splent_feature_auth_2fa'}
        optional
            profile {org 'splent-io', package 'splent_feature_profile'}

constraints
    auth_2fa => auth          # 2FA refines auth (loads after)
    profile => auth           # Profile depends on auth
```

The `refines` relationship is a stronger form of `depends`: it means "loads after AND can modify".

---

## Load order with refinements

```
1. splent_feature_redis         (no dependencies)
2. splent_feature_public        (no dependencies)
3. splent_feature_auth          (base feature)
4. splent_feature_auth_2fa      (refines auth — loaded immediately after)
5. splent_feature_profile       (depends on auth — sees the refined version)
6. splent_feature_mail          (no dependencies)
```

Key: refinements load **immediately after** their base feature, before any other dependents. This ensures that when `profile` loads and connects to auth's signals, it sees the refined `AuthenticationService`.

---

## Contract evolution

The current `[tool.splent.contract]` becomes richer:

```toml
# Base feature (auth)
[tool.splent.contract]
description = "Authentication: registration, login, logout, session management"

[tool.splent.contract.provides]
routes     = ["/login", "/logout", "/signup/"]
blueprints = ["auth_bp"]
models     = ["User"]
services   = ["AuthenticationService"]
hooks      = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]
docker     = []

[tool.splent.contract.requires]
features   = []
env_vars   = []

[tool.splent.contract.extensible]
services   = ["AuthenticationService"]
templates  = ["auth/login_form.html", "auth/signup_form.html"]
models     = ["User"]
hooks      = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]
```

```toml
# Refinement feature (auth_2fa)
[tool.splent]
refines = "splent_feature_auth"

[tool.splent.contract]
description = "Two-factor authentication (TOTP) for the auth feature"

[tool.splent.contract.provides]
routes     = ["/login/2fa", "/login/2fa/verify"]
blueprints = []
models     = []
services   = ["AuthenticationService2FA"]
hooks      = []
docker     = []

[tool.splent.contract.requires]
features   = ["auth"]
env_vars   = ["TOTP_ISSUER_NAME"]

[tool.splent.refinement]
overrides_services  = ["AuthenticationService"]
extends_models      = ["User"]
overrides_templates = ["auth/login_form.html"]
adds_routes         = ["/login/2fa", "/login/2fa/verify"]
```

---

## Implementation phases

### Phase 1 — Feature Manifest + extensible declaration

**Framework changes:**
- New `FeatureManifest` base class in `splent_framework`
- `FeatureIntegrator` reads manifest if present (backwards compatible — no manifest = current behavior)
- Add `[tool.splent.contract.extensible]` to contract schema
- `feature:contract --write` auto-infers extensible points

**CLI changes:**
- `feature:contract` shows extensible section
- `feature:diff` validates refinements against extensible declarations

**Estimated scope:** ~400 lines framework, ~200 lines CLI

### Phase 2 — Refinement loading (service override, template override, route addition)

**Framework changes:**
- `FeatureLoader` detects `refines` in pyproject.toml
- `FeatureIntegrator` applies overrides in order: services → templates → routes
- Service registry: `app._splent_services["authentication"]` instead of `app.authentication_service`
- Template loader priority: refinement → base → product
- Route validation: only `adds_routes` from refinement contract allowed

**CLI changes:**
- `feature:create` with `--refines` flag scaffolds refinement structure
- `product:derive` pre-flight validates refinement compatibility

**Estimated scope:** ~600 lines framework, ~300 lines CLI

### Phase 3 — Model extension (mixin-based column injection)

**Framework changes:**
- Model extension via mixins applied before `db.create_all()`
- Separate Alembic branch for refinement migrations
- `MigrationManager` orders: base feature migrations → refinement migrations

**CLI changes:**
- `db:migrate` handles refinement features correctly
- `feature:xray --models` shows extended columns

**Estimated scope:** ~400 lines framework, ~200 lines CLI

### Phase 4 — X-Ray CLI

**CLI changes:**
- New `feature:xray` command with filtering flags
- `--validate` mode checks all refinements against extensible declarations
- Integration with `splent doctor`

**Estimated scope:** ~500 lines CLI

---

## Open questions to resolve

1. **Can a refinement feature be refined?** (Chained refinement: auth → auth_2fa → auth_2fa_backup_codes)
2. **Can two refinements refine the same feature?** (Parallel refinement: auth → auth_2fa AND auth → auth_sso). If yes, what's the override priority?
3. **Model extension: mixins vs inheritance?** Mixins are simpler but can't override methods. Inheritance allows method override but requires careful MRO.
4. **Should hook replacement be additive or exclusive?** Replace = remove base + add refinement? Or prepend/append?
5. **How to handle signal override?** Can a refinement intercept a signal before other listeners see it?
6. **Testing: how does `feature:test auth` behave when auth is refined?** Does it run base tests + refinement tests? Does the refinement feature need its own test suite?
7. **Versioning: is auth_2fa versioned independently of auth?** If auth bumps to v2.0 and changes `AuthenticationService`, does auth_2fa break? How to declare version compatibility?

---

## Research angle

This is publishable: "Feature Refinement in Software Product Lines: Bridging Variability Models and Runtime Composition". The novelty:

- Existing SPL refinement (AHEAD, FeatureHouse, DeltaJ) works at the **source level** — it transforms code before compilation. SPLENT refinement works at the **runtime level** — it composes loaded modules dynamically.
- The formal contract (manifest + extensible points) enables **static analysis** of refinement compatibility before deployment.
- The X-Ray tool provides **observability** into the composed product that no other SPL tool offers at runtime.
