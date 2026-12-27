#!/usr/bin/env python3
"""Keeps the rule tree usable:  python3 tests/check_rules.py [other repo folders, e.g. ../kitchen ../budgeting]

1. The pointer skills stay short. A rule added to a pointer would need a skill card again and exist twice.
2. Every file the pointers and how-i-build.md name in this repo exists, so a chat that follows them finds the rules.
3. The rule files stay short, so a session reads only what its task needs. Every part is named in the table of its main file, and a
   heading "## 7b. … → `rules/hygiene.md`" finds its section there.
4. Every "how-i-build §7b" and "mobile.md §15", here and in the folders given, is a section that exists.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMIT = {"how-i-build/SKILL.md": 65, "phone-apps/SKILL.md": 35}  # lines
SIZE = {"how-i-build.md": 22000, "mobile.md": 8000}  # characters; read in every session
PART = 9000  # characters of one part in rules/ or mobile/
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

for main, folder in (("how-i-build.md", "rules"), ("mobile.md", "mobile")):
    text = (ROOT / main).read_text(encoding="utf-8")
    if len(text) > SIZE[main]:
        bad.append(f"{main} has {len(text)} characters, at most {SIZE[main]}: move a part to {folder}/ (rules/rule-tree.md, 5)")
    named = set(re.findall(rf"`({folder}/[\w-]+\.md)`", text))
    there = {f"{folder}/{p.name}" for p in (ROOT / folder).glob("*.md")}
    bad += [f"{main} names {f}, which is not in this repo" for f in sorted(named - there)]
    table = set(re.findall(rf"^\|.*`({folder}/[\w-]+\.md)`", text, re.M))
    bad += [f"{f} has no row under What to read when in {main}, so nobody reads it" for f in sorted(there - table)]
    for f in sorted(there):
        size = len((ROOT / f).read_text(encoding="utf-8"))
        if size > PART:
            bad.append(f"{f} has {size} characters, at most {PART}: split it")
    for section, f in re.findall(rf"^## (\d+[a-z]?)\. .*→ `({folder}/[\w-]+\.md)`", text, re.M):
        if f in there and not re.search(rf"^## {section}\. ", (ROOT / f).read_text(encoding="utf-8"), re.M):
            bad.append(f"{main} §{section} points to {f}, which has no §{section}")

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
