"""Rewrite docs/toolbox.md from the data inside docs/toolbox.html.

    python scripts/toolbox_md.py            # rewrite the markdown
    python scripts/toolbox_md.py --check    # fail if it is out of date

The interactive page holds the only copy of the data: one `const DATA = {...}` object with the
stages, the repositories, every tool and the standards. The markdown is a rendering of it, so that
the two cannot drift and a reader without JavaScript still gets the whole thing.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / "docs" / "toolbox.html"
MD = ROOT / "docs" / "toolbox.md"


def data() -> dict:
    found = re.search(r"const DATA = (\{.*?\});\n", HTML.read_text(), re.S)
    if not found:
        raise SystemExit("no DATA object in docs/toolbox.html")
    out: dict = json.loads(found.group(1))
    return out


def table(rows: list[list[str]]) -> list[str]:
    """A markdown table padded to the widest cell, the way Prettier leaves it."""
    widths = [max(len(row[col]) for row in rows) for col in range(len(rows[0]))]
    out = ["| " + " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(rows[0])) + " |"]
    out.append("| " + " | ".join("-" * widths[i] for i in range(len(widths))) + " |")
    for row in rows[1:]:
        out.append("| " + " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(row)) + " |")
    return out


def render(d: dict) -> str:
    repos = d["repos"]
    names = {repo["id"]: repo["name"] for repo in repos}
    stages = {stage["id"]: stage["en"] for stage in d["stages"]}

    lines = [
        "# Toolbox",
        "",
        "Every tool used across the portfolio repositories, grouped by stage of work.",
        "Visual, interactive version (map, one CI run step by step, repo matrix, RU/EN): "
        "[`docs/toolbox.html`](https://nailkarimov.github.io/api-test-automation/toolbox.html).",
        "",
        "Repositories: " + ", ".join(f"[{r['name']}]({r['url']})" for r in repos) + ".",
        "",
        "## Overview",
        "",
    ]

    header = ["Tool", "Stage", "Kind"] + [r["name"] for r in repos]
    rows = [header]
    for tool in d["tools"]:
        row = [tool["name"], stages[tool["stage"]], tool["kind"]]
        row += ["✓" if r["id"] in tool["repos"] else "" for r in repos]
        rows.append(row)
    lines += table(rows)
    lines.append("")

    for stage in d["stages"]:
        tools = [t for t in d["tools"] if t["stage"] == stage["id"]]
        if not tools:
            continue
        lines += [f"## {stage['en']}", ""]
        for tool in tools:
            lines += [
                f"### {tool['name']}",
                "",
                tool["en"]["what"],
                "",
                f"- **Why here:** {tool['en']['why']}",
                f"- **Where:** `{tool['where']}`",
                f"- **Command:** `{tool['cmd']}`",
                "- **Repositories:** " + ", ".join(names[r] for r in tool["repos"]),
                f"- **Alternatives:** {tool['alt']}",
                f"- **Interview question:** {tool['q']['en']}",
                "",
            ]

    lines += ["## Standards we test against", ""]
    for standard in d["standards"]:
        lines.append(f"- {standard['name']} — {names[standard['repo']]}")
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    text = render(data())
    if "--check" in argv:
        if MD.read_text() != text:
            print("docs/toolbox.md is out of date: run python scripts/toolbox_md.py", file=sys.stderr)
            return 1
        print("docs/toolbox.md is up to date")
        return 0
    MD.write_text(text)
    print(f"{MD.relative_to(ROOT)}: {len(text.splitlines())} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
