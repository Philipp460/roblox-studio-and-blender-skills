#!/usr/bin/env python3
"""Build and check the repository's portable Agent Skills ZIP packages.

Uses only Python's standard library. This checks basic frontmatter fields,
local references, and ZIP paths/contents; it does not run either skill.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("roblox-studio-worker", "blender-sculpt-worker")
REFERENCE_PATTERN = re.compile(
    r"`((?:references|scripts)/[A-Za-z0-9_./-]+)`|"
    r"\]\(((?:references|scripts)/[A-Za-z0-9_./-]+)(?:#[^)]*)?\)"
)


def fail(message: str) -> None:
    raise ValueError(message)


def read_metadata(skill_dir: Path) -> tuple[str, str]:
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        fail(f"Missing {skill_file.relative_to(ROOT)}")
    text = skill_file.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", text, re.DOTALL)
    if not match:
        fail(f"{skill_file.relative_to(ROOT)} has no YAML frontmatter block")
    fields: dict[str, list[str]] = {"name": [], "description": []}
    for line in match.group(1).splitlines():
        for key in fields:
            value = re.match(rf"^{key}:\s*(.*?)\s*$", line)
            if value:
                fields[key].append(value.group(1).strip().strip("\"'"))
    for key, values in fields.items():
        if len(values) != 1 or not values[0]:
            fail(f"{skill_file.relative_to(ROOT)} must have exactly one non-empty {key!r} field")
    if fields["name"][0] != skill_dir.name:
        fail(f"{skill_file.relative_to(ROOT)} name does not match folder {skill_dir.name!r}")
    return fields["name"][0], fields["description"][0]


def check_references(skill_dir: Path) -> int:
    count = 0
    for markdown in skill_dir.rglob("*.md"):
        text = markdown.read_text(encoding="utf-8")
        for match in REFERENCE_PATTERN.finditer(text):
            reference = next(group for group in match.groups() if group)
            target = skill_dir / reference
            if not target.is_file():
                fail(f"Broken local reference in {markdown.relative_to(ROOT)}: {reference}")
            count += 1
    return count


def skill_files(skill_dir: Path) -> dict[str, Path]:
    return {
        f"{skill_dir.name}/{path.relative_to(skill_dir).as_posix()}": path
        for path in skill_dir.rglob("*")
        if path.is_file()
    }


def build_zip(skill_dir: Path, output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for archive_name, path in sorted(skill_files(skill_dir).items()):
            archive.write(path, archive_name)


def check_zip(skill_dir: Path, archive_path: Path) -> None:
    if not archive_path.is_file():
        fail(f"Missing package {archive_path.relative_to(ROOT)}")
    expected = skill_files(skill_dir)
    with zipfile.ZipFile(archive_path) as archive:
        names = [name for name in archive.namelist() if not name.endswith("/")]
        if len(names) != len(set(names)):
            fail(f"Duplicate paths in {archive_path.relative_to(ROOT)}")
        if set(names) != set(expected):
            missing = sorted(set(expected) - set(names))
            extra = sorted(set(names) - set(expected))
            fail(f"ZIP file list differs for {archive_path.relative_to(ROOT)}; missing={missing}, extra={extra}")
        for name, source in expected.items():
            if archive.read(name) != source.read_bytes():
                fail(f"ZIP content differs for {archive_path.relative_to(ROOT)}: {name}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="rebuild ZIPs before checking them")
    args = parser.parse_args()

    try:
        for name in SKILLS:
            skill_dir = ROOT / "skills" / name
            metadata_name, description = read_metadata(skill_dir)
            references = check_references(skill_dir)
            package = ROOT / "dist" / f"{name}.zip"
            if args.build:
                build_zip(skill_dir, package)
            check_zip(skill_dir, package)
            print(f"PASS {metadata_name}: metadata, {references} local references, ZIP paths and file contents")
        print("PASS all skills (Python standard library only)")
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        print(f"FAIL {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
