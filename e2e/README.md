# Docs end-to-end test

`e2e/run.py` walks Getting Started and Tutorials 1–8 the way a new reader
does. It uses a brand-new workspace, takes its commands from the pages and
compares what they print with what the pages show. Run it before every
release of `splent_cli` or `splent_framework`: it catches what unit tests
miss, such as a changed message, a new prompt, a step that no longer works
or docs that drifted from the code.

## Running it

```
python3 e2e/run.py                              # GS → T7 on the forge's main
python3 e2e/run.py --cli ../splent_cli          # test your local CLI clone (its HEAD)
python3 e2e/run.py --framework v1.15.1          # any forge ref works too
python3 e2e/run.py --with-claude                # also T8 (calls Claude, costs tokens)
python3 e2e/run.py --keep                       # leave everything up at the end
python3 e2e/run.py --root DIR --from T5 --keep  # resume a kept run at a section
python3 e2e/run.py --root DIR --from T5 --from-step t5-down-prod --keep  # ...or at a step
```

It needs Python 3, git, Docker and, for T8 only, the `claude` CLI. Getting
Started's own requirements apply too, `~/.gitconfig` being a file among them.

- **Workspace.** Each run gets a new directory, by default
  `~/Escritorio/splent_e2e_<date>_<time>/`, with the workspace inside as
  `splent_workspace/`, exactly as Getting Started creates it.
- **Code under test.** The clones are what Getting Started clones, `main` of
  the forge. `--cli` and `--framework` move them to a local clone's HEAD
  (committed work only) or to a forge ref. The CLI image installs both
  editable, so that is what every step runs.
- **Report.** Each section passes, fails or is skipped, and the summary lists
  them all. Any failure makes the run exit with 1, and a run that cannot
  start exits with 2. `logs/<section>.log` holds every command with its full
  output, written while it runs (`tail -f` it). The run stops at the first
  failing section; `--keep-going` carries on.
- **Duration.** About 12 minutes for GS→T7 when the Docker images are
  cached. On a cold cache the image builds of Getting Started, T1 and T5
  add several minutes each. T8 adds about 5 minutes.
- **Clean-up.** At the end the runner removes the containers and volumes the
  tutorials create, unless `--keep`. Images are kept as cache. Some files
  in the workspace are root-owned (written by containers), so deleting an old
  run directory may need `sudo`.

### On the forge

`.forgejo/workflows/e2e.yml` runs it from the repository's Actions tab, with
the CLI and framework refs to test as inputs. A failure opens an issue on
this repository, and the logs are an artifact of the run.

The tutorials start containers that mount the workspace, so the job cannot
run inside a container. It needs a runner registered with the label `e2e`
in host mode, on a machine with Docker, git, Python 3 and a `~/.gitconfig`
for the user the runner runs as.

```
forgejo-runner register --no-interactive --instance https://git.splent.io \
  --token <runner token> --name e2e --labels e2e:host
forgejo-runner daemon
```

Take the token from the organisation's Actions settings. Use a machine that
runs no other SPLENT workspace, because the tutorials' names are fixed. To
run it every night, add a `schedule` to the workflow once the runner is
there.

### Other workspaces

The tutorials use fixed names (`splent_cli_container`, `my_first_app*`
containers and volumes), so only one workspace can use them at a time, and a
new run must not reuse an old database. If those names exist and belong to a
kept e2e run, the runner removes them. If they belong to anything else, it
lists them and stops. `--clean-conflicts` then removes those containers, but
never a volume that is not an e2e run's: the workspace's own `my_first_app`
uses the same names, so such a volume may hold its database. The run stops,
names the volume and leaves its removal to you, because Compose would
otherwise reuse it and the tutorials would write into that database. The
runner never touches other containers, volumes or images.

### What it never does

It never runs the optional "publish for real" box of Tutorial 5. It never
pushes to the forge, never uploads to PyPI and never writes to UVLHub. T8
loads the plugin with `claude --plugin-dir`, so Claude Code's settings
stay as they are. The plugin is a clone of `main` from the forge, or
`--claude-plugin PATH`. Claude may only use the file tools and
`docker exec` into the CLI container.

## Marking the pages

A step is a fenced block followed by a kramdown IAL on the next line:

````
```bash
splent product:derive --dev
```
{: .e2e-cli data-e2e="t1-derive" data-timeout="3600"}

```
  my_first_app (dev) derived successfully.
```
{: .e2e-expect}
````

| Class | Meaning |
|---|---|
| `.e2e-host` | run with bash on the host |
| `.e2e-cli` | run in `splent_cli_container` as the `splent` user, as `make cli` does |
| `.e2e-expect` | output the run block before it must show |
| `.e2e-file` | write the block to `data-path`, relative to the workspace |
| `.e2e-snippet` | part of a file the page asks to edit; a hook applies it |
| `.e2e-claude` | a prompt given to `claude -p` with the SPLENT plugin |

| Attribute | Meaning |
|---|---|
| `data-e2e` | step id, shown in reports and used by hooks |
| `data-exit` | exit code the step must end with (default 0) |
| `data-timeout` | seconds before the step is killed (default 1800) |
| `data-path` | `.e2e-file` only |

Kramdown turns the IAL into a class and data attributes on the rendered
`<pre>`, so the published page looks the same. Blocks inside note and
warning boxes (`> ` quotes) can be marked the same way, with the IAL inside the
quote. `e2e/mark.py PAGE SPEC` adds marks to a page from a list of
(text in the block, IAL) pairs.

Each run block runs as one bash script with `set -e` (unless it expects a
non-zero exit). The working directory carries over from block to block, as
in a terminal.

### When a page changes

- **A command or its output changes.** Edit the page as usual; the test
  follows it. Keep the IAL on the line after the closing fence.
- **A new step needs running.** Mark it.
- **Example output that must not be checked** (it varies or is illustrative).
  Leave it unmarked.

## How output is compared

Every non-empty line of an `.e2e-expect` block must appear in the command's
output, in the same order. Other lines may come in between, and `...` in the
docs stands for anything. Before comparing, both sides lose:

- colour codes and progress-bar redraws;
- runs of spaces, and the length of rules like `────`;
- timestamps, dates and durations (`3.85s`), which become `<time>` and `<dur>`;
- hex ids of 7 or more characters, such as git revisions, migration ids and
  fingerprints, which become `<hex>`.

Version numbers, ports, counts and names are kept, because those are the
drift to catch. A placeholder in the docs such as `<hash>`, `<random>` or
`<timestamp>` matches any text.

**Prompts.** Output is piped, so what the reader types is not echoed. A
docs line ending in `]:` followed by an answer (`Include profile? [y/N]: y`)
is a prompt. The runner types those answers, in order, and compares only the
prompt. Hooks can name other prompt endings (`Select:`).

A failure names the page and line of the docs block, the docs line that was
not found, the docs line found just before it, and the output from there
on.

## Hooks

Some things a page cannot say for the runner. They live in `e2e/hooks.py`,
keyed by step id, each one small and labelled:

- **TTY swap.** `make setup` drops into an interactive shell, so the runner
  uses `make docker-up` and waits for the CLI.
- **Prose answers.** Some answers are only described in prose, such as the
  refine wizard's choices and No to deleting migrations.
- **Snippet placement.** Edits to a file where a page says "put it above X".
- **Browser checks over HTTP.** Log in, open a page, create and delete a
  note, check the tags UI.
- **Generated files.** The migration Tutorial 6 generates for the refiner
  must only add and drop the `tags` column of `notes`.
- **Versions under test.** The `splent version` block is compared against
  the versions of the clones under test. Before a release those are newer
  than the ones Getting Started shows, so the runner notes the difference
  instead of failing.

## Files

| File | Role |
|---|---|
| `run.py` | command line, sections, the report |
| `extract.py` | reads the marked blocks of a page |
| `match.py` | normalising and comparing output |
| `shell.py` | runs blocks on the host and in the CLI container |
| `docker.py` | conflict check and teardown, by name |
| `hooks.py` | what the pages cannot express |
| `web.py` | the browser checks, over HTTP |
| `mark.py` | maintainer helper to add IALs |
