# App standards

The shared rules for every app Tõnis builds, in one place. This repo holds the **master copy** of the
`home-web-app-builder` skill.

```
home-web-app-builder/SKILL.md   good practice for every app (layer 1) and where to find the rest
home-web-app-builder/mobile.md  the phone app standard (layer 2): Budgeting, Kitchen, household and choir apps
tests/phone_checks.py           the shared phone checks every phone app runs (mobile.md §14)
tests/vendor/axe.min.js         axe-core 4.14.1 (accessibility checker, MPL-2.0, see axe-LICENSE.txt)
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
offline, e.g. the sync service), `dialogs` (name, page, open steps, optional `scope`), `typing` (page, field,
bars), `skip_targets`, `axe_skip_rules` (only with a reason in a comment next to it in the app's CLAUDE.md),
`error_banner`, `offline` (page and a text that must show), `wait_gone` (a start screen to wait for), and
`speed`: `ready` (what must be on screen for the app to count as usable), `start_hash`, `interactions` (name, page,
optional `before`, `steps`, `after`), `big_data` (steps that add two years of made-up data, usually
`{"js_file": "tests/bigdata.js"}` then a reload), optional `cpu_slowdown` (4), `start_budget_ms` (1000),
`switch_budget_ms` and `tap_budget_ms` (200). Run one part with `--only speed`.

## Three layers

| Layer | What | Where |
|---|---|---|
| 1. Every app | guiding the user, keyboard shortcuts, privacy, modules, tests, teaching notes | `home-web-app-builder/SKILL.md` |
| 2a. Phone apps | thumb zone, touch, quick entry, Back, offline, sync | `home-web-app-builder/mobile.md` |
| 2b. Desktop work tools | look and saving of the offline engineering tools | `docs/STANDARD.md` in `tusov-home/engineeringtools` |
| 3. One app | colours, font, mood, its own feature rules | `docs/STYLE.md` in that app's repo |

Behaviour and structure are shared; looks are free. Each app's `CLAUDE.md` points here and to its own STYLE.md;
nothing is copied, so nothing can drift.

## Changing a rule

1. Change the file here and commit.
2. Send the same change to the claude.ai skill (the copy chats actually load): Claude proposes it as a skill card
   (SKILL.md only) or as a `.skill` package (when `mobile.md` changed too), and Tõnis saves it.
3. `engineeringtools/.claude/skills/home-web-app-builder/SKILL.md` is a mirror for Claude Code on the work PC:
   copy SKILL.md there in the same session (`check_skill.py` in that repo warns when they differ).

Never edit only the claude.ai copy or only a mirror.

This repo is private: the skill mentions the work PC and how the tools are delivered.
