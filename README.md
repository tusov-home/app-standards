# App standards

The root of the rules for every app and tool Tõnis builds, and the phone app standard.

```
how-i-build.md           level 1: values and workflow for everything; only here
rules/                   level 1, the parts read only when they apply (table *What to read when* in how-i-build.md)
mobile.md                level 2: the phone app standard (Budgeting, Kitchen, household and choir apps); only here
mobile/                  level 2, its parts, read only when they apply (table *What to read when* in mobile.md)
how-i-build/SKILL.md     the account pointer skill to how-i-build.md, with the few rules from the first minute
phone-apps/SKILL.md      the account pointer skill to mobile.md (both account copies are identical to these files)
tests/check_rules.py     keeps the pointer skills and the rule files short, every → at a real file and every "how-i-build §7" at a real section
tests/phone_checks.py    the shared phone checks every phone app runs (mobile.md §14)
tests/lint.py            reads the code for mistakes without running it: the level 1 lint rules, in tests/lint/ (see Lint)
tests/slow_draw.py       runs an app's Playwright test with late drawing, to find checks that look too early (mobile.md §14)
tests/check_public.py    finds private data before a push; every public repo runs it (how-i-build §5, mobile.md §12)
.github/workflows/tidy-branches.yml   deletes finished try-… branches; Budgeting and tekla-macros call it weekly
.github/workflows/publish-app.yml   tests and publishes a phone app; one copy for all apps (mobile.md §15)
tests/vendor/axe.min.js  axe-core 4.14.1 (accessibility checker, MPL-2.0, see axe-LICENSE.txt)
```

## Shared phone checks

One copy of the checks that are the same in every phone app. Each app keeps only `tests/phone.config.json`
(its pages, how to load made-up example data, its dialogs, the field to type in, its bottom bars) and runs, from
its own folder, with this repo cloned next to it:

```
python3 ../app-standards/tests/phone_checks.py tests/phone.config.json
```

It prints `ok` / `FAIL` per check and writes `tests/screenshots/phone-checks.json` in the app. What it checks is
listed at the top of `phone_checks.py`. Config keys: `pages` (name → hash), `start`, `setup` (steps: `js`,
`click`, `key`, `fill`, `upload`, `goto`, `reload`, `wait`), `fixed_time`, `block` (URL patterns answered
offline, e.g. the sync service), `dialogs` (name, page, open steps, optional `scope`), `sheets` (name, page, `scope`, optional open steps), `typing` (page, field,
bars), `skip_targets`, `axe_skip_rules` (only with a reason in a comment next to it in the app's CLAUDE.md),
`error_banner`, `offline` (page and a text that must show), `wait_gone` (a start screen to wait for), and
`speed`: `ready` (what must be on screen for the app to count as usable), `start_hash`, `interactions` (name, page,
optional `before`, `steps`, `after`), `big_data` (steps that add two years of made-up data, usually
`{"js_file": "tests/bigdata.js"}` then a reload), optional `cpu_slowdown` (4), `start_budget_ms` (1000),
`switch_budget_ms` and `tap_budget_ms` (200). Run one part with `--only speed`; `--only start` is the quick test before
publishing.

## Lint

One linter for every app: `tests/lint.py` reads the code without running it (ESLint for JavaScript, Ruff for Python scripts). From
the app's folder, with this repo cloned next to it:

```
python3 ../app-standards/tests/lint.py            fails on anything new
python3 ../app-standards/tests/lint.py --list     also shows what is already recorded
python3 ../app-standards/tests/lint.py --record   records today's findings; look at the diff before the commit
```

| Rule | Why |
|---|---|
| Undefined names, syntax errors, code that can never run: **always fail** | the app stops, or a part never works |
| Hidden error: an empty `catch` or `.catch(() => {})` without a comment on that line saying why it is safe | how-i-build §5 |
| Device storage outside the storage files; the page used inside `lib/` | how-i-build §4 |
| Unused names, the same key twice, code behind a `//`, files over 600 lines | how-i-build §7b |
| `alert()`, `confirm()`, `prompt()` | the app's own dialog says what happens |

**Old findings do not block:** `--record` writes how many each file has into the app's `tests/lint.known.json`. One more fails. It
counts, so one solved and one new in the same file and rule cancel out: run `--record` after a cleanup.
**Each app** says in `tests/lint.json` which files it has; the names are at the top of `lint.py`. Only facts about the app go there,
no rules. Files that a build joins into one script (Gantt) go under `joined`: their names are checked together. A rule for one platform goes into a level 2 file next to `lint/level1.mjs` (none yet); Tekla macros have
their own checks with the same baseline idea (`check_macros.py`, `check_compile.py` in that repo), because ESLint cannot read C#.
**An exception in one place:** `// eslint-disable-next-line <rule> -- <reason>`. One that is no longer needed fails.

## The rule tree

```
L1  how-i-build                    this repo, how-i-build.md
 ├─ L2  phone apps                 this repo, mobile.md
 ├─ L2  desktop work tools         tusov-home/engineeringtools, docs/STANDARD.md
 └─ L2  Tekla macros               tusov-home/tekla-macros, .claude/skills/
       └─ L3  one app or tool      its CLAUDE.md, docs/STYLE.md, docs/STATUS.md, TODO.md
```

Each rule lives at one level (the highest where it is true); lower levels only add or narrow; each level points up and
never copies. Behaviour, structure and a clean, light look (how-i-build §3e) are shared; colours, fonts and mood are free.

## Changing a rule

| Level | Edit | Then |
|---|---|---|
| L1 | `how-i-build.md` or its part in `rules/` here | nothing: the `how-i-build` account skill only points here (since 22/12/2026) |
| L2 phone | `mobile.md` or its part in `mobile/` here | nothing: the `phone-apps` account skill only points here |
| L2 work tools, Tekla | the file in that repo | nothing |
| L3 | the app's repo | nothing |

The account copies (`how-i-build`, `phone-apps`) are the only copies anywhere; there are no mirrors in other repos.
Change a pointer skill only when the pointer itself changes (repo name, the few fallback rules in it); then Tõnis gets a
skill card (`propose_skills`) with the same text. `python3 tests/check_rules.py ../kitchen …` checks the section references
in other repos too.

**This repo is public** (since 22/12/2026), so that the public apps can use its checks and its workflow. Nothing private
goes in: no project, employer, household or member data. What the work PC allows is in `engineeringtools` (private).
