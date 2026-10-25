"""Where the SPLENT sources the docs are checked against live.

Several tests read the CLI, the framework or a feature to check what a page
says about them. They looked next to the docs alone, which is where a
workspace keeps them (splent_workspace/splent_docs), and the docs of this
workspace sit one level further in (splent_workspace/_reference/splent_docs),
so every one of those tests was skipped: 60 of the 142 that passed. The
workspace is now the nearest directory above the docs that holds
splent_cli, or the one SPLENT_DOCS_WORKSPACE names (the CI checks the CLI
and the framework out next to the docs). Without one, the tests that need
it are skipped, as before.
"""

from __future__ import annotations

import os
from pathlib import Path

DOCS_ROOT = Path(__file__).resolve().parent.parent

_CLI_ENTRY = Path("splent_cli") / "src" / "splent_cli" / "cli.py"


def find_workspace() -> Path:
    named = os.environ.get("SPLENT_DOCS_WORKSPACE")
    if named:
        return Path(named).resolve()
    for parent in DOCS_ROOT.parents:
        if (parent / _CLI_ENTRY).is_file():
            return parent
    return DOCS_ROOT.parent


WORKSPACE = find_workspace()
