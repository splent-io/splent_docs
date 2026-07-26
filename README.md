# SPLENT Docs

Official documentation for the SPLENT ecosystem (framework, CLI, and feature system).

Published at **[docs.splent.io](https://docs.splent.io)**

## Local development

This site lives in the same workspace as `splent_cli` and `splent_framework`.

```
splent_workspace/
├── splent_framework/   # Core library
├── splent_cli/         # CLI tool
├── splent_docs/        # This site (Jekyll + Just the Docs)
└── sample_splent_app/  # Reference product
```

### Run locally with Docker

```bash
cd splent_docs
docker compose up -d --build
```

Open [localhost:4001](http://localhost:4001)

### Run locally with Jekyll

```bash
cd splent_docs
bundle install
bundle exec jekyll serve --port 4001
```

## Structure

```
splent_docs/
├── index.md                    # Landing page
├── getting-started.md          # Quick start guide
├── foundations/                # Core concepts (lifecycle, sources of truth)
├── splent_framework/           # Framework documentation
└── splent_cli/                 # CLI command reference
    ├── feature/                #   feature:* commands
    ├── product/                #   product:* commands
    ├── database/               #   db:* commands
    ├── cache/                  #   cache:* commands
    ├── uvl/                    #   uvl:* commands
    ├── export/                 #   export:* commands
    ├── release/                #   release commands
    ├── check/                  #   check:* commands
    ├── env/                    #   env commands
    ├── clear/                  #   clear:* commands
    └── testing/                #   test/coverage/locust
```

## License

Creative Commons CC BY 4.0 - SPLENT - Diverso Lab
