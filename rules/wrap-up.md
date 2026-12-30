# Wrap-up

Part of level 1, `how-i-build.md` (one folder up): read it at the end of a session.

## 10. Wrap-up: every lesson on its level
When he says "wrap up" or runs `/wrap-up`, or at the end of a session that passed about 90 minutes. A short check,
not a report: change only what makes the next session better. "Nothing to update" is a fine result, said in one line.
A repo's `.claude/commands/wrap-up.md` adds only its own steps (its checks, its files) to this one.

1. **Unfinished work:** anything built but not committed, pushed or delivered? Finish it or name it.
2. **Open items:** every request, bug, idea and "check by hand" step from the session is in the app's `TODO.md`
   (Next / To check / Ideas; delivered items in Done with their version), not only in the chat. Collect the
   `later:` markers too (`grep -rn "later:"`, skipping `node_modules` and build output) and make sure each has a line
   under *Ideas*.
   **Keep "To check by hand" short** (24/12/2026: Part Coach had almost 80 open checks, so the important ones got lost):
   **at most 10 per app** (his choice, 30/12/2026). A full list: test or drop some before adding one. First to go: used every day
   without a problem, changed since, or now covered by a test. Last to go: what daily use does not show (a restore, a wrong
   number, a wrong scale). He decides; nothing leaves the list unasked.
3. **Lessons and decisions, each on its level.** For every new rule, preference, trap or fact, ask top-down; the
   first yes wins:
   - Would it hold for **any app on any platform** (a value, a way of working with him)? → L1, `how-i-build.md` or its part in `rules/`.
   - For **every app of one platform**? → L2: `mobile.md` or its part in `mobile/`, `STANDARD.md` or a Tekla skill (or its part in `references/`).
   - Only for **this app**? → L3, by kind: how to work on it → `CLAUDE.md`; looks → `docs/STYLE.md`; a gap in the
     platform standard closed → `docs/STATUS.md` (or the status table); a trap that cost time → the repo's traps
     or lessons section; how to use it → `README.md`.
   - Only **this session's work**? → not a rule: `TODO.md`, or nothing.

   Then three checks: **already written** somewhere? Don't repeat it. The **same rule now in two places** on one
   level (two apps, two platforms)? Suggest lifting it one level up and leaving a pointer in both. Something
   **written too high** (true for one app only)? Suggest moving it down.

   And one question the other way (24/12/2026, the files only grew): **which rule can go?** One that is out of date, or
   that a test or hook now checks by itself (then one short line with the reason stays, §7). Suggest it, never delete silently.
4. **Stale lines:** versions, paths, file names, counts, "not built yet", status rows this session made wrong.
5. **Tighten workflow, tests and code** (asked 25/12/2026: every session leaves the next one a little faster). Look at what this
   session really cost, with the repo's own measurements, not guesses (§7c):
   - **Workflow:** what was read but not needed, done twice or waited for? What did he have to correct or repeat?
   - **Tests:** which was the slowest? Did one fail only sometimes? Which fault did they miss, so that he or a reviewer found it?
   - **Code:** slower or bigger than before? Files that passed 400–600 lines, dead code, the same logic or text twice (§7b).

   **At most 3 suggestions, the biggest saving first,** each in one line: what it costs now, what it would save, how much work it
   is. Work that costs more than it saves is not a suggestion. Not chosen → one line under *Ideas*, and not suggested again unless
   the numbers got worse. A chosen one is measured before and after. Never faster by dropping a check that protects data,
   results or privacy (§5).

**Reply** with what was updated, then the lessons as a short table so he sees the reasoning:

| Lesson | Level | File | Why this level |
|---|---|---|---|

Small fixes (1, 2, 4): just do them, in one commit (`docs: wrap-up …`). New rules and their level, rules that can go (3), old hand
checks (2) and what to tighten (5): give a recommendation and let him choose.
No session log or summary file: git history and CHANGELOGs are the log.
