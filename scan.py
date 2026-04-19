#!/usr/bin/env python3
import argparse
import json
import os
import re
from pathlib import Path

HOME = os.path.expanduser("~")

DEFAULT_SKILL_DIRECTORIES = [
    Path(HOME) / ".claude" / "skills",
    Path(HOME) / ".codex" / "skills",
]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Scan skill directories and emit skill metadata as JSON."
    )
    parser.add_argument(
        "--dir",
        dest="directories",
        action="append",
        default=[],
        help="Skill root directory to scan. Can be passed multiple times.",
    )
    return parser.parse_args()


def infer_source(dir_path):
    parts = set(dir_path.parts)
    if ".claude" in parts:
        return "claude"
    if ".codex" in parts:
        return "codex"
    if dir_path.name == "skills" and dir_path.parent.name:
        return dir_path.parent.name
    return dir_path.name or str(dir_path)


def build_directory_specs(raw_directories):
    directories = raw_directories or [str(path) for path in DEFAULT_SKILL_DIRECTORIES]
    return [
        {"source": infer_source(Path(value).expanduser()), "path": Path(value).expanduser()}
        for value in directories
    ]

def extract_frontmatter(content):
    match = re.search(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return {}
    
    frontmatter = match.group(1)
    name_match = re.search(r'^name:\s*(.+)$', frontmatter, re.MULTILINE)
    desc_match = re.search(r'^description:\s*(.+)$', frontmatter, re.MULTILINE)
    
    return {
        "name": name_match.group(1).strip().strip('"\'') if name_match else None,
        "description": desc_match.group(1).strip().strip('"\'') if desc_match else None
    }


def scan_skills(directory_specs):
    skills = []

    for directory in directory_specs:
        dir_path = directory["path"]
        if not dir_path.exists() or not dir_path.is_dir():
            continue

        for item in dir_path.iterdir():
            if not item.is_dir():
                continue

            skill_file_path = item / "SKILL.md"
            if skill_file_path.exists():
                try:
                    with open(skill_file_path, 'r', encoding='utf-8') as f:
                        content = f.read()

                    metadata = extract_frontmatter(content)

                    skill_name = metadata.get("name") or item.name

                    # Fallback description
                    skill_description = metadata.get("description")
                    if not skill_description:
                        # Take first 500 chars, replace newlines with space
                        skill_description = content[:500].replace('\n', ' ').strip()

                    skills.append({
                        "name": skill_name,
                        "source": directory["source"],
                        "path": str(skill_file_path),
                        "description": skill_description
                    })
                except Exception:
                    # Ignore files that can't be read
                    pass

    return skills

if __name__ == "__main__":
    try:
        args = parse_args()
        directory_specs = build_directory_specs(args.directories)
        found_skills = scan_skills(directory_specs)
        print(json.dumps(found_skills, indent=2, ensure_ascii=False))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        exit(1)
