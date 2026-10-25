#!/usr/bin/env python3
"""Print the Parameters and Commands tables of a catalog page.

    python3 bin/catalog_tables.py splent_feature_dataset
    python3 bin/catalog_tables.py dataset --workspace ~/splent_workspace

A page under catalog/ lists its feature's [tool.splent.config_schema] and the
commands of its [tool.splent.contract.provides], and tests/test_catalog_pages.py
fails when they drift apart. This prints both tables from the feature's
pyproject.toml, to paste under the page's "## Parameters" and "## Commands".
The workspace is the docs' parent folder unless --workspace says otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import tomllib
from pathlib import Path

#: The analysis codes some help texts carry, "(PB-7)" or "(D5)", which mean
#: nothing to a reader of the docs.
CODES = re.compile(
    r"\s*\((?:[A-Z]{1,3}\d{0,2}-\d+|D\d+)(?:[,;] ?(?:[A-Z]{1,3}\d{0,2}-\d+|D\d+))*\)"
)


def code(value) -> str:
    if isinstance(value, bool):
        return "`true`" if value else "`false`"
    if isinstance(value, str):
        return f'`"{value}"`'
    if isinstance(value, (list, dict)):
        return "`" + json.dumps(value, ensure_ascii=False) + "`"
    return f"`{value}`"


def cell(text: str) -> str:
    """Pipes and angle brackets outside code spans, for a table cell."""
    parts = text.split("`")
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace("<", "&lt;").replace(">", "&gt;")
    return "`".join(parts).replace("|", "\\|")


def parameters(splent: dict) -> str:
    schema, config = splent.get("config_schema", {}), splent.get("config", {})
    if not schema:
        return ""
    rows = [
        "| Parameter | Type | Default | Bind | What it decides |",
        "|-----------|------|---------|------|-----------------|",
    ]
    for key, entry in schema.items():
        kind = entry.get("type", "")
        if entry.get("items") and kind in ("list", "map"):
            kind += f" of {entry['items']}"
        default = entry.get("default", config.get(key))
        if entry.get("required") or default == "<SET>":
            shown = "required"
        elif default is None:
            shown = "unset"
        else:
            shown = code(default)
        bind = entry.get("bind", "deploy" if entry.get("type") == "secret" else "derivation")
        means = cell(CODES.sub("", entry.get("help") or entry.get("label") or "").strip())
        if means and not means.endswith("."):
            means += "."
        extra = []
        if entry.get("choices"):
            words = ", ".join(f"`{c}`" if c != "" else '`""`' for c in entry["choices"])
            extra.append(("One of " if kind == "enum" else "Items among ") + words)
        if "min" in entry and "max" in entry:
            extra.append(f"From `{entry['min']}` to `{entry['max']}`")
        elif "min" in entry:
            extra.append(f"At least `{entry['min']}`")
        elif "max" in entry:
            extra.append(f"At most `{entry['max']}`")
        if entry.get("pattern"):
            pattern = entry["pattern"].replace("|", "\\|")
            extra.append(f"Matches `` {pattern} ``" if "`" in pattern else f"Matches `{pattern}`")
        if entry.get("uvl"):
            extra.append("A node of the feature model (`uvl`)")
        if extra:
            means = (means + " " if means else "") + ". ".join(extra) + "."
        rows.append(f"| `{key}` | {kind} | {shown} | {bind} | {means} |")
    return "\n".join(rows)


def commands(splent: dict, short: str) -> str:
    provides = splent.get("contract", {}).get("provides", {})
    helps = provides.get("commands_help", {})
    names = [
        name
        for name in provides.get("commands", [])
        if not helps.get(name, {}).get("help", "").startswith("Example command")
    ]
    if not names:
        return ""
    rows = ["| Command | What it does |", "|---------|--------------|"]
    for name in names:
        usage = helps.get(name, {}).get("usage", "")
        shown = f"splent feature:{short} {name}" + (f" {usage}" if usage else "")
        rows.append(f"| `{shown}` | {cell(CODES.sub('', helps.get(name, {}).get('help', '')))} |")
    return "\n".join(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("feature", help="splent_feature_<name>, or <name>")
    parser.add_argument("--workspace", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    short = args.feature.removeprefix("splent_feature_")
    pyproject = args.workspace / f"splent_feature_{short}" / "pyproject.toml"
    splent = tomllib.loads(pyproject.read_text(encoding="utf-8"))["tool"]["splent"]
    print("## Parameters\n")
    print(parameters(splent) or "(no [tool.splent.config_schema])")
    print("\n## Commands\n")
    print(commands(splent, short) or "(no commands)")


if __name__ == "__main__":
    main()
