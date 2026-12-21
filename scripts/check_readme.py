#!/usr/bin/env python3
"""Check README.md against the list's format rules (see CONTRIBUTING.md).

Usage:
    python scripts/check_readme.py [path/to/README.md]

Prints one line per problem and exits with status 1 if anything is wrong.
Needs Python 3.8+ and no third-party packages.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

DEFAULT_README = Path(__file__).resolve().parent.parent / "README.md"

# "## " sections that are not groups of entries.
NON_ENTRY_SECTIONS = {"Contents", "Related lists", "Contributing", "License", "Support"}

# Names allowed in the "Formats" field. Add a new format here only when a
# real one comes up, and keep the spelling used below.
ALLOWED_FORMATS = {
    "API", "CSV", "DXF", "ESRI Grid", "Excel", "File Geodatabase",
    "FlatGeobuf", "GeoJSON", "GeoPackage", "GeoParquet", "GeoTIFF", "GML",
    "GPX", "HDF", "JPEG", "JSON", "KML", "KMZ", "LAS/LAZ", "MapInfo",
    "MBTiles", "MCP", "NetCDF", "OSM PBF", "Parquet", "PDF", "PNG", "RDS",
    "SAFE", "Shapefile", "SVG", "TSV", "Various", "WCS", "WFS", "WMS",
    "WMTS", "Zarr",
}

# Links allowed to use plain HTTP because the site offers no HTTPS.
HTTP_ALLOWED = {
    "http://thematicmapping.org/downloads/world_borders.php",
}

MAX_DESCRIPTION_LENGTH = 300

ENTRY_RE = re.compile(
    r"- \*\*\[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\)\*\*"
    r"(?: \(\[[^\]]+\]\((?P<extra_url>[^)\s]+)\)\))?"
    r"(?P<flags>(?: (?:🔑|💲))*)"
    r" - (?P<description>.+)\\"
)
META_RE = re.compile(
    r"  \*\*Coverage:\*\* (?P<coverage>[^·]+) · "
    r"\*\*License:\*\* (?P<license>[^·]+) · "
    r"\*\*Formats:\*\* (?P<formats>[^·]+)"
)
TOC_RE = re.compile(r"- \[(?P<title>[^\]]+)\]\(#(?P<anchor>[^)]+)\)")

ENTRY_TEMPLATE = "- **[Name](https://...)** - Description.\\"
META_TEMPLATE = "  **Coverage:** ... · **License:** ... · **Formats:** ..."


def github_anchor(title: str) -> str:
    """Return the anchor GitHub generates for a heading."""
    anchor = re.sub(r"[^\w\- ]", "", title.strip().lower())
    return anchor.replace(" ", "-")


def url_key(url: str) -> str:
    """Normalize a URL so trivial variants count as duplicates."""
    return re.sub(r"^https?://(www\.)?", "", url.lower()).rstrip("/")


class Checker:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.lines = path.read_text(encoding="utf-8").splitlines()
        self.problems: list[tuple[int, str]] = []
        self.entry_count = 0
        self.group_count = 0
        self.unknown_licenses = 0
        self.seen_urls: dict[str, int] = {}
        self.seen_names: dict[str, int] = {}

    def problem(self, line_no: int, message: str) -> None:
        self.problems.append((line_no, message))

    def run(self) -> None:
        self.check_whole_file()
        sections = self.split_sections()
        self.check_contents(sections)
        for title, heading_no, body in sections:
            if title not in NON_ENTRY_SECTIONS:
                self.check_group(title, heading_no, body)

    def check_whole_file(self) -> None:
        h1_lines = [n for n, line in enumerate(self.lines, 1) if line.startswith("# ")]
        if len(h1_lines) != 1:
            self.problem(h1_lines[1] if len(h1_lines) > 1 else 1,
                         "The file needs exactly one top-level '# ' heading.")
        for n, line in enumerate(self.lines, 1):
            if line != line.rstrip():
                self.problem(n, "Trailing whitespace. End the first line of an "
                                "entry with a backslash instead of spaces.")

    def split_sections(self) -> list[tuple[str, int, list[tuple[int, str]]]]:
        sections: list[tuple[str, int, list[tuple[int, str]]]] = []
        for n, line in enumerate(self.lines, 1):
            if line.startswith("## "):
                sections.append((line[3:].strip(), n, []))
            elif line.startswith("###"):
                self.problem(n, "Use only '## ' group headings; sub-headings are not used.")
            elif sections:
                sections[-1][2].append((n, line))
        return sections

    def check_contents(self, sections) -> None:
        titles = [title for title, _, _ in sections]
        if "Contents" not in titles:
            self.problem(1, "Missing the '## Contents' section.")
            return
        _, heading_no, body = sections[titles.index("Contents")]
        found = []
        for n, line in body:
            if not line.strip():
                continue
            match = TOC_RE.fullmatch(line)
            if not match:
                self.problem(n, "Contents lines must look like '- [Group](#anchor)'.")
                continue
            found.append(match["title"])
            expected_anchor = github_anchor(match["title"])
            if match["anchor"] != expected_anchor:
                self.problem(n, f"The anchor for '{match['title']}' should be '#{expected_anchor}'.")
        expected = [t for t in titles if t != "Contents"]
        if found != expected:
            self.problem(heading_no, "Contents doesn't match the section headings. "
                                     "Expected, in order: " + ", ".join(expected))

    def check_group(self, title: str, heading_no: int, body: list[tuple[int, str]]) -> None:
        self.group_count += 1
        names: list[tuple[int, str]] = []
        i = 0
        need_blank = False
        while i < len(body):
            n, line = body[i]
            if not line.strip():
                need_blank = False
                i += 1
                continue
            if need_blank:
                self.problem(n, "Separate entries with one blank line.")
            need_blank = True
            if not line.startswith("- "):
                self.problem(n, "Only entries belong in a group section (see CONTRIBUTING.md).")
                i += 1
                continue

            entry = ENTRY_RE.fullmatch(line)
            if entry:
                self.check_entry(n, entry)
                names.append((n, entry["name"]))
            else:
                self.problem(n, f"The first line of an entry must look like: {ENTRY_TEMPLATE}")

            next_line = body[i + 1] if i + 1 < len(body) else (n + 1, "")
            meta = META_RE.fullmatch(next_line[1])
            if meta:
                self.check_meta(next_line[0], meta)
                i += 2
            else:
                self.problem(next_line[0], f"The second line of an entry must look like: {META_TEMPLATE}")
                i += 2 if next_line[1].startswith("  ") else 1

        if not names:
            self.problem(heading_no, f"The group '{title}' has no entries.")
        for (_, previous), (n, name) in zip(names, names[1:]):
            if name.casefold() < previous.casefold():
                self.problem(n, f"'{name}' should come before '{previous}' "
                                "(entries are sorted alphabetically, ignoring case).")

    def check_entry(self, n: int, entry: re.Match) -> None:
        self.entry_count += 1
        name, description = entry["name"], entry["description"]

        for url in filter(None, (entry["url"], entry["extra_url"])):
            if not url.startswith("https://") and url not in HTTP_ALLOWED:
                self.problem(n, f"Use an HTTPS link: {url}")

        key = url_key(entry["url"])
        if key in self.seen_urls:
            self.problem(n, f"Duplicate link; already listed on line {self.seen_urls[key]}.")
        else:
            self.seen_urls[key] = n
        if name.casefold() in self.seen_names:
            self.problem(n, f"Duplicate name; already listed on line {self.seen_names[name.casefold()]}.")
        else:
            self.seen_names[name.casefold()] = n

        if not (description[0].isupper() or description[0].isdigit()):
            self.problem(n, "Start the description with a capital letter or a number.")
        if not description.endswith("."):
            self.problem(n, "End the description with a period.")
        if len(description) > MAX_DESCRIPTION_LENGTH:
            self.problem(n, f"The description is {len(description)} characters; "
                            f"keep it to {MAX_DESCRIPTION_LENGTH}.")
        if "http" in description or "](" in description:
            self.problem(n, "Put links after the name, not in the description.")

    def check_meta(self, n: int, meta: re.Match) -> None:
        for field in ("coverage", "license"):
            if not meta[field].strip():
                self.problem(n, f"The {field.capitalize()} field is empty.")
        if meta["license"].strip() == "Unknown":
            self.unknown_licenses += 1
        formats = [f.strip() for f in meta["formats"].split(",")]
        for fmt in formats:
            if fmt not in ALLOWED_FORMATS:
                self.problem(n, f"Unknown format '{fmt}'. Use a name from the list in "
                                "CONTRIBUTING.md, or add a new format to ALLOWED_FORMATS "
                                "in scripts/check_readme.py.")
        if len(set(formats)) != len(formats):
            self.problem(n, "A format is listed twice.")


def display_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return str(path)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_README
    if not path.is_file():
        print(f"{path}: file not found")
        return 1

    checker = Checker(path)
    checker.run()

    shown = display_path(path)
    in_actions = os.environ.get("GITHUB_ACTIONS") == "true"
    for n, message in sorted(checker.problems):
        if in_actions:
            message = message.replace("%", "%25")
            print(f"::error file={shown},line={n}::{message}")
        else:
            print(f"{shown}:{n}: {message}")

    print(f"Checked {checker.entry_count} entries in {checker.group_count} groups: "
          f"{len(checker.problems)} problem(s).")
    if checker.unknown_licenses:
        print(f"Note: {checker.unknown_licenses} entries have 'License: Unknown'.")
    return 1 if checker.problems else 0


if __name__ == "__main__":
    sys.exit(main())
