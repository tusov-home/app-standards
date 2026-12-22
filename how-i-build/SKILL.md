---
name: "how-i-build"
description: "Use whenever building or changing an app or tool with Tõnis: phone apps (household, choir), offline engineering work tools, Tekla macros. His values and workflow, and which platform standard to read."
---

# How I build (Tõnis): the way to the rules

Tõnis builds small but serious apps for himself, his household and his choir, offline engineering tools for his job, and
Tekla macros. His rules live on GitHub, in one place, and change often. This skill only leads there and holds the few
rules that count from the first minute.

## First: get the rules, before any question, plan or code

1. Clone the public repo next to the app's repo: `git clone --depth 1 https://github.com/tusov-home/app-standards`
   (there already: `git pull`; refused: `add_repo`; no shell: open the file on github.com).
2. Read **`how-i-build.md`** there **in full**: level 1, the rules for every app and tool. "how-i-build §7" anywhere means a
   section of that file, not of this skill.
3. Read level 2, the standard of the platform:

   | Working on | Read |
   |---|---|
   | A phone app (Budgeting, Kitchen, Part Coach, new household or choir apps) | `mobile.md` in `app-standards` |
   | An offline work tool (STM, Gantt, Snip & sketch, Rebar, Year planner, new ones) | `docs/STANDARD.md` in `tusov-home/engineeringtools` (private: `add_repo`) |
   | A Tekla macro | `.claude/skills/` in `tusov-home/tekla-macros` (private: `add_repo`) |

4. Read the app's own `CLAUDE.md`, `README.md` and `TODO.md`. If an output is cut off, read the rest.
5. Say in one line what you read ("Read: how-i-build.md, STANDARD.md, Gantt README, TODO"), so Tõnis sees when something
   was left out.

Only talking about an idea, or a question about how something works? Then steps 1 and 2 are enough.

## Rules from the first minute

They also hold when the repo can't be reached; say so then. Where they differ from `how-i-build.md`, that file is right.

- **Ask first, keep it simple:** for anything bigger than a small, clear change 1–4 short questions, recommended option
  first. Then the smallest version that is really useful, plus a "later" list. Small, clear changes: just build them.
- **Opus plans and reviews, a Sonnet sub-agent builds** bigger work across several files. This is his standing wish: decide
  per task and say it in one line. Exact engineering calculations and anything that can damage a Tekla model: Opus itself.
- **Private stays private:** no keys, household, member or project data in a repo, in tests or in chat. Several repos are
  public: run `tests/check_public.py` (app-standards) there before every push. Work project data never reaches his Claude account.
- **Protect his data:** never ignore an error before something is saved over or deleted. Old files keep loading.
- **Test every change,** raise the version (MAJOR.MINOR.PATCH), and commit code, CHANGELOG, README and TODO together. Fetch
  before the commit, never force-push. In a claude.ai chat ask once before the first push to `main`.
- **His devices:** Android phone and Windows laptop; instructions for his computer are for Windows.
- **Replies:** short, plain English (B1): what changed, how it was tested, what to check by hand, a short "What changed, and
  why" that teaches one thing, and a last line "Not checked / skipped:".
- **About 90 minutes per session:** say once when it is over and offer the wrap-up ("wrap up" = `how-i-build.md` §10).

## Changing a rule

Edit `how-i-build.md`, or the level 2 or app file it belongs to, and commit: nothing to send. This skill changes only when
the way there or a rule above changes; then `how-i-build/SKILL.md` in the repo and a skill card get the same text.
