#!/usr/bin/env python3
"""Keeps the rule tree usable:  python3 tests/check_rules.py [other repo folders, e.g. ../kitchen ../budgeting]

1. The pointer skills stay short. A rule added to a pointer would need a skill card again and exist twice.
2. Every file the pointers and how-i-build.md name in this repo exists, so a chat that follows them finds the rules.
3. Every "how-i-build §7b" and "mobile.md §15", here and in the folders given, is a section that exists.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMIT = {"how-i-build/SKILL.md": 65, "phone-apps/SKILL.md": 35}  # lines
RULES = {"how-i-build": ROOT / "how-i-build.md", "mobile.md": ROOT / "mobile.md"}
bad = []

for name, most in LIMIT.items():
    text = (ROOT / name).read_text(encoding="utf-8")
    lines = len(text.splitlines())
    if lines > most:
        bad.append(f"{name} has {lines} lines, at most {most}: new rules go into how-i-build.md or mobile.md")
    for file in re.findall(r"`((?:tests/)?[\w-]+\.(?:md|py))`", text):
        if file not in ("CLAUDE.md", "README.md", "TODO.md", "SKILL.md") and not (ROOT / file).is_file():
            bad.append(f"{name} names {file}, which is not in this repo")

for file in re.findall(r"`(rules/[\w-]+\.md)`", RULES["how-i-build"].read_text(encoding="utf-8")):
    if not (ROOT / file).is_file():
        bad.append(f"how-i-build.md names {file}, which is not in this repo")

sections = {rule: set(re.findall(r"^## (\d+[a-z]?)\.", path.read_text(encoding="utf-8"), re.M)) for rule, path in RULES.items()}
count = 0
for folder in [ROOT, *map(Path, sys.argv[1:])]:
    for path in folder.rglob("*"):
        if path.suffix not in (".md", ".py", ".js", ".mjs", ".yml", ".css", ".json") or {".git", "node_modules", "dist"} & set(path.parts):
            continue
        for i, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            # "how-i-build §1b, §7c" and "`mobile.md` §7 and §14": every section named in a row
            for m in re.finditer(r"`?(how-i-build|mobile\.md)(?:\.md)?`?((?:(?:,| and)? ?§\d+[a-z]?)+)", line):
                for section in re.findall(r"§(\d+[a-z]?)", m.group(2)):
                    count += 1
                    if section not in sections[m.group(1)]:
                        bad.append(f"{path}:{i}: {m.group(1)} has no §{section}")

print(f"{count} references to sections checked")
print("\n".join(["Rules: FAILED", *("  " + b for b in bad)]) if bad else "Rules: everything in order")
sys.exit(1 if bad else 0)
