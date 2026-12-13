---
name: "phone-apps"
description: "Use when building or changing one of Tõnis's phone apps (Budgeting, Kitchen, new household or choir apps): layout, touch, input, navigation, offline, sync, phone tests."
---

# Phone apps (pointer)

The phone standard lives in the GitHub repo **`tusov-home/app-standards`**, file `mobile.md`. This skill only points
there, so the rules exist in one place. It is level 2 under the `how-i-build` skill: follow that first.

1. Attach and clone `tusov-home/app-standards` next to the app's repo (add_repo), before changing layout, touch,
   input, navigation, offline or sync. The shared phone checks are there too (`tests/phone_checks.py`).
2. Read `mobile.md`, then the app's own `CLAUDE.md`, `docs/STYLE.md` (looks) and `docs/STATUS.md` (its open gaps).
3. New platform lessons go into `mobile.md`; facts about one app go into that app's repo. Never into this pointer.

If the repo cannot be reached, say so and hold these rules until it can:
- Everything tapped often sits in the bottom half; targets at least 44 px; text at least 12 px; no sideways scrolling
  at 340, 360 and 412 px.
- Undo instead of "are you sure?"; phone Back closes the open sheet or dialog.
- Works offline (service worker, `cache: "no-cache"`, every file in `APP_FILES`); local data first, then sync.
- Public repos: made-up data only in tests, fixtures and screenshots.
