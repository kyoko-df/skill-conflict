#!/usr/bin/env python3
import os
import json
import re
from pathlib import Path

HOME = os.path.expanduser("~")

SKILL_DIRECTORIES = [
    {"source": "claude", "path": Path(HOME) / ".claude" / "skills"},
    {"source": "codex", "path": Path(HOME) / ".codex" / "skills"}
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

def scan_skills():
    skills = []
    
    for directory in SKILL_DIRECTORIES:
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
                except Exception as e:
                    # Ignore files that can't be read
                    pass
                    
    return skills

if __name__ == "__main__":
    try:
        found_skills = scan_skills()
        print(json.dumps(found_skills, indent=2, ensure_ascii=False))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        exit(1)
