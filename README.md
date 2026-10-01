# SPLENT Docs

Official documentation for the SPLENT ecosystem (framework, CLI, and feature system).

Published at **[docs.splent.io](https://docs.splent.io)**

## Local development

This site lives in the same workspace as `splent_cli` and `splent_framework`.

```
splent_workspace/
├── splent_framework/   # Core library
├── splent_cli/         # CLI tool
└── splent_docs/        # This site (Jekyll + Just the Docs)
```

All three repositories live under the `splent-io` organisation on
[git.splent.io](https://git.splent.io/splent-io).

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
├── tutorials/                  # Step-by-step tutorials
├── foundations/                # Core concepts (lifecycle, sources of truth)
├── splent_framework/           # Framework documentation
├── splent_cache/               # The .splent_cache directory
├── marketplace/                # The SPLENT marketplace
├── claude-code/                # The Claude Code plugin
├── contributing/               # Testing the CLI and the framework
├── roadmap/                    # What comes next
└── splent_cli/                 # CLI reference, one page per command
    ├── feature/                #   feature:* commands
    ├── product/                #   product:* commands
    ├── spl/                    #   spl:* commands
    ├── database/               #   db:* commands
    ├── cache/                  #   cache:* commands
    ├── check/                  #   check:* commands
    ├── release/                #   release:* commands
    ├── marketplace/            #   login, logout, whoami, marketplace:index
    ├── export/                 #   export:* commands
    ├── env/                    #   env:* commands
    ├── clear/                  #   clear:* commands
    ├── manage/                 #   make targets of the workspace
    ├── misc/                   #   command:create
    └── testing/                #   lint, coverage, locust, selenium
```

## License

Creative Commons CC BY 4.0 - SPLENT - Diverso Lab
