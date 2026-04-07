---
name: skill-conflict-checker
description: Scan local AI assistant skills (Claude, Codex) and analyze them for conflicts, overlaps, and duplicates.
---

# Skill Conflict Checker

When the user asks to check, detect, or analyze skill conflicts, you must act as the Conflict Analyzer. 

## Step 1: Scan Skills
Run the scanner script located in this skill's directory to gather all locally installed skills:
```bash
python3 scan.py
```
*(Note: use the absolute path to `scan.py` if you are not in the skill directory)*
This will output a JSON array containing all installed skills, including their `name`, `source`, `path`, and `description`.

## Step 2: Analyze Conflicts
Using your own LLM reasoning capabilities, read the JSON output. Do NOT write any more code to analyze the conflicts, instead analyze them directly in your reasoning:
- Look for skills from different sources (e.g., `.claude` vs `.codex`) that share the same name or serve the exact same purpose.
- Look for skills with highly overlapping descriptions.

## Step 3: Score and Recommend
For each conflicting group (2 or more skills), determine:
1. **Conflict Score**: 0 to 100 (100 is an exact duplicate). Only report groups with a score >= 60.
2. **Reason**: A brief explanation of why they conflict.
3. **Recommendation**: Which one to keep. Prefer the skill with the more comprehensive description or better integration. Explain why.

## Step 4: Report to User
Present the findings to the user in a clear, structured markdown format.
- Mention how many total skills were found.
- List each conflict with its score, reason, and recommendation.
- If no conflicts are found, report that everything looks good!
