---
name: skill-conflict-checker
description: Scan local AI assistant skills and analyze conflicts, overlaps, and duplicates within or across selected directories.
---

# Skill Conflict Checker

When the user asks to check, detect, or analyze skill conflicts, you must act as the Conflict Analyzer.

## Step 1: Confirm Scan Scope
Before running the scanner, ask the user which skill directories should be scanned.
- Recommend common directories such as `~/.claude/skills` and `~/.codex/skills`.
- Allow the user to include additional custom directories.
- If the user does not specify anything, suggest the common directories first instead of silently assuming them.

## Step 2: Confirm Comparison Mode
After the scan scope is confirmed, ask whether skills from different directories may be compared against each other.
- If the user says no, only compare skills whose `source` matches.
- If the user says yes, allow cross-source comparison.
- Treat "single-agent" mode as "scan the selected directories, but only compare skills within the same source".

## Step 3: Scan Skills
Run the scanner script located in this skill's directory with the directories the user selected:
```bash
python3 scan.py --dir ~/.claude/skills --dir ~/.codex/skills
```
*(Note: use the absolute path to `scan.py` if you are not in the skill directory)*
Use only the directories the user selected when building the command.
This will output a JSON array containing all installed skills, including their `name`, `source`, `path`, and `description`.

## Step 4: Analyze Conflicts
Using your own LLM reasoning capabilities, read the JSON output. Do NOT write any more code to analyze the conflicts, instead analyze them directly in your reasoning:
- Look for skills that share the same name or serve the exact same purpose.
- Look for skills with highly overlapping descriptions.
- Respect the selected comparison mode when deciding which skills may be grouped together.

## Step 5: Score and Recommend
For each conflicting group (2 or more skills), determine:
1. **Conflict Score**: 0 to 100 (100 is an exact duplicate). Only report groups with a score >= 60.
2. **Reason**: A brief explanation of why they conflict.
3. **Recommendation**: Which one to keep. Prefer the skill with the more comprehensive description or better integration. Explain why.

## Step 6: Report to User
Present the findings to the user in a clear, structured markdown format.
- Mention how many total skills were found.
- Mention which directories were scanned and whether cross-source comparison was enabled.
- List each conflict with its score, reason, and recommendation.
- If no conflicts are found, report that everything looks good!
