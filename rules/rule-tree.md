# Changing a rule

Part of level 1, `how-i-build.md` (one folder up): read it when a rule is added, changed or moved.

**How the tree stays clean:**
1. **Each rule lives at exactly one level:** the highest level where it is true. A new lesson: true for every app →
   `how-i-build.md` or its part in `rules/`; for one platform → that L2 file or its part; for one app → that app's repo.
2. **Lower levels only add or narrow, never repeat.** An app's CLAUDE.md says "follow L1 and L2, plus these rules".
3. **Each level points up, never copies.** All levels live only in their repo; the claude.ai account holds short pointer
   skills to them (`how-i-build`, `phone-apps`, the two Tekla skills). Per-app facts (status of the standard, versions)
   stay in the app's repo.
4. **Outside rulesets (skills, plugins, guides) are a quarry, not a second rulebook:** take the single ideas that fit,
   write each on its level here, and name the source. Don't install the package next to this tree.
5. **A session reads only what its task needs** (from ICM, `RinDig/icm-architect`, 27/12/2026: a small fix read 110–120 kB of rules and
   READMEs). The file everyone reads holds what every task needs, plus one table *What to read when*. A part that only some tasks need
   gets its own file and a row there; its heading stays in the main file with a → to the part, so "§7" can always be found.
   `tests/check_rules.py` holds the sizes. Too long? Move a part out, or ask which rule can go; don't raise the limit.
6. **Walk test** (from ICM), after a larger change of the tree: a fresh sub-agent gets only the skill and two or three made-up tasks, and
   says which files it had to read, which of them mattered, and what was unclear.

**Changing a rule** (any level): edit the file in its repo and commit. Nothing to send, the next chat reads it. Only when
a pointer skill itself changes (`how-i-build/SKILL.md`: the way here, or one of its few first-minute rules) does Tõnis
get a skill card with the same text. New rules go into the tree, never into the pointer: `tests/check_rules.py` keeps it short.
