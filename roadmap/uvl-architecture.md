# UVL Architecture: Separating SPL from Product

> Internal design study — March 2026

---

## The problem

Today the UVL file lives inside the product (`sample_splent_app/uvl/sample_splent_app.uvl`). This is conceptually wrong:

- A **UVL** defines a **Software Product Line** — the universe of features and how they can be combined.
- A **product** is a **configuration** — a specific selection of features from that SPL.

Putting the UVL inside the product is like putting the blueprint inside the house. Multiple products should derive from the same SPL. If you change the SPL (add a feature, change a constraint), all products should see it.

---

## Current architecture (what exists)

```
sample_splent_app/
├── pyproject.toml          ← [tool.splent.uvl] points to uvl/sample_splent_app.uvl
├── uvl/
│   └── sample_splent_app.uvl   ← THE UVL LIVES HERE (inside the product)
```

### Who reads the UVL and how

| Consumer | What it does | How it finds the UVL |
|----------|-------------|---------------------|
| `feature_order.py` (framework) | Topological sort for load order | `product_dir/uvl/{file}` from pyproject |
| `feature_manager.py` (framework) | Passes UVL path to order resolver | `_resolve_uvl_path()` reads pyproject |
| `product:validate` | Validates selection is satisfiable | `product_dir/uvl/{file}` |
| `uvl:fix` | Adds missing constraints interactively | `product_dir/uvl/{file}` |
| `uvl:fetch` | Downloads UVL from UVLHub | Writes to `product_dir/uvl/{file}` |
| `uvl:deps`, `product:missing`, `uvl:features` | Read-only queries | `product_dir/uvl/{file}` |
| `check:deps` | Compares code imports vs UVL constraints | `product_dir/uvl/{file}` |
| `db:seed` | Seed features in dependency order | `product_dir/uvl/{file}` |
| `preflight.py` | Pre-flight checks (build, derive) | Via `product:validate` |
| `export:puml` | PlantUML feature model diagram | `product_dir/uvl/{file}` |

**Total touchpoints: 14 files across CLI and framework.**

### What the product stores about the UVL

```toml
[tool.splent.uvl]
mirror = "uvlhub.io"
doi = "10.5281/zenodo.19219696"
file = "sample_splent_app.uvl"
```

---

## Proposed architecture

### The SPL Catalog

A new top-level concept: the **SPL catalog** (`splent_catalog/`). It lives at workspace root alongside products and features:

```
splent_workspace/
├── splent_catalog/                 ← NEW: SPL definitions
│   └── sample_splent_spl/
│       ├── sample_splent_spl.uvl   ← The UVL lives HERE now
│       └── metadata.toml           ← mirror, doi, description
├── splent_framework/
├── splent_cli/
├── sample_splent_app/              ← Product (configuration of an SPL)
│   ├── pyproject.toml              ← [tool.splent.spl] = "sample_splent_spl"
│   └── (no uvl/ directory)
├── enterprise_app/                 ← Another product, SAME SPL
│   └── pyproject.toml              ← [tool.splent.spl] = "sample_splent_spl"
├── splent_feature_auth/
├── splent_feature_profile/
└── ...
```

### What changes in the product

```toml
# sample_splent_app/pyproject.toml

[tool.splent]
spl = "sample_splent_spl"    # ← points to catalog entry (replaces [tool.splent.uvl])
features = [
    "splent-io/splent_feature_auth@v1.2.9",
    ...
]
```

No more `[tool.splent.uvl]`. No more `uvl/` directory inside the product. The product just says "I am an instance of this SPL".

### What the catalog entry looks like

```toml
# splent_catalog/sample_splent_spl/metadata.toml

[spl]
name = "sample_splent_spl"
description = "Sample SPL with auth, profile, mail, and more"

[spl.uvl]
mirror = "uvlhub.io"
doi = "10.5281/zenodo.19219696"
file = "sample_splent_spl.uvl"
```

---

## How every consumer adapts

The key change is **UVL path resolution**. Today it's:

```python
# Old: product_dir/uvl/{file}
uvl_path = os.path.join(product_dir, "uvl", uvl_file)
```

New resolution:

```python
# New: workspace/splent_catalog/{spl_name}/{uvl_file}
spl_name = pyproject_reader.splent_config.get("spl")
catalog_dir = os.path.join(workspace, "splent_catalog", spl_name)
uvl_path = os.path.join(catalog_dir, uvl_file)
```

This is a **single function change** in `feature_manager.py._resolve_uvl_path()` and `uvl_utils.py`. Every consumer calls those functions, so the change propagates automatically.

### Migration path (backwards compatible)

1. If `[tool.splent.spl]` exists → resolve from catalog
2. Else if `[tool.splent.uvl]` exists → resolve from product (legacy, with deprecation warning)
3. Else → no UVL available

This means existing products keep working without changes. New products use the catalog.

---

## Command changes

### New commands

| Command | Description |
|---------|-------------|
| `spl:create <name>` | Create a new SPL entry in the catalog |
| `spl:list` | List all SPLs in the catalog |
| `spl:fetch <name>` | Download UVL from UVLHub into the catalog |
| `spl:info <name>` | Show SPL metadata |

### Modified commands

| Command | What changes |
|---------|-------------|
| `product:create` | Asks which SPL (or creates one). Sets `[tool.splent.spl]` instead of `[tool.splent.uvl]` |
| `product:validate` | Resolves UVL from catalog via `[tool.splent.spl]` |
| `uvl:fix` | Same — resolves from catalog. The fix applies to the SPL, not the product |
| `uvl:fetch` | Moves to `spl:fetch` (operates on catalog, not product) |
| `feature:order` | Resolves UVL from catalog |
| `check:deps` | Resolves UVL from catalog |
| `db:seed` | Resolves UVL from catalog |
| All other uvl:* | Resolve from catalog |

### Commands that stay the same

- `feature:test`, `feature:compile`, `product:build`, `product:deploy` — don't use UVL directly
- `feature:xray`, `feature:contract` — don't use UVL
- `check:infra`, `check:features` — don't use UVL

---

## Why this matters

### 1. Multiple products from one SPL

```
splent_catalog/
└── ecommerce_spl/
    └── ecommerce_spl.uvl          ← defines auth, catalog, cart, checkout, payment, shipping

products:
├── ecommerce_basic/               ← auth + catalog + cart + checkout
├── ecommerce_premium/             ← auth + catalog + cart + checkout + payment
└── ecommerce_enterprise/          ← all features
```

Each product is a different configuration of the same SPL. Change the UVL once, all products see it.

### 2. SPL evolution is tracked separately

The UVL evolves independently of products. When you add a new feature to the SPL, existing products don't change — only their validation (`product:validate`) might flag new mandatory features.

### 3. product:test-matrix operates on the SPL

The combinatorial testing idea (Option A from next-big-step.md) makes more sense at the SPL level: generate all valid configurations of the SPL and test each as a temporary product.

### 4. Clean separation of concerns

- **SPL** → what features exist and how they can combine (UVL)
- **Product** → which features are selected (pyproject.toml)
- **Features** → the code itself (packages)
- **Catalog** → index of available SPLs

---

## What about uvl:fix?

`uvl:fix` is interesting because it modifies the UVL based on what it finds in feature code. With the catalog model:

- `uvl:fix` operates on the **SPL**, not the product
- It scans ALL features (not just the product's selected ones) for missing constraints
- It writes to `splent_catalog/{spl}/`
- This is actually more correct — constraints are properties of features, not of products

---

## What about the local copy?

The product doesn't need a local copy of the UVL. The catalog is at workspace root, accessible by all commands. The catalog could be:

1. **A directory** at workspace root (simplest, like .splent_cache)
2. **A git repo** (versioned, shareable: `git clone splent_catalog`)
3. **Downloaded from UVLHub** on demand (remote-first)

For now, option 1 is the right starting point. Option 2 is the natural evolution (the catalog becomes a shared repo).

---

## Implementation phases

### Phase 1 — Catalog structure + resolution

- Create `splent_catalog/` directory at workspace root
- Add `spl:create` and `spl:list` commands
- Add `[tool.splent.spl]` to product pyproject.toml
- Change `_resolve_uvl_path()` in framework and `get_uvl_cfg()` in CLI to resolve from catalog
- Backwards compatible: `[tool.splent.uvl]` still works (legacy)

**Scope**: ~200 lines, 4 files modified, 2 new files

### Phase 2 — Migrate existing commands

- Move `uvl:fetch` → `spl:fetch` (fetch into catalog, not product)
- `uvl:fix` → operates on catalog copy
- `product:create` asks for SPL or creates one
- Update all UVL consumers to use new resolution

**Scope**: ~300 lines across 14 files (mostly path changes)

### Phase 3 — Multi-product from one SPL

- `product:create --spl ecommerce_spl` scaffolds a product from an existing SPL
- `spl:products` lists all products derived from an SPL
- `spl:test` runs `product:test` for all products of an SPL

**Scope**: ~400 lines, 3 new commands

### Phase 4 — Catalog as git repo

- `spl:init` initializes the catalog as a git repo
- `spl:push` / `spl:pull` sync with remote
- Products reference SPL by name, catalog resolves locally

**Scope**: ~200 lines, 3 new commands

---

## Open questions

1. **Naming**: `splent_catalog/` vs `splent_spls/` vs `.splent_spls/`?
2. **One catalog per workspace or multiple?** Probably one is enough.
3. **Should the product keep a snapshot of the UVL?** Like a lock file — "this product was last validated against this UVL version". Could be useful for reproducibility.
4. **How does this interact with UVLHub?** The catalog entry has a DOI — `spl:fetch` downloads from UVLHub. But local modifications (via `uvl:fix`) diverge from the published version. Need a reconciliation strategy.
5. **Version control**: Should SPL entries be versioned? An SPL could have v1 (5 features) and v2 (8 features). Products pin to an SPL version.
