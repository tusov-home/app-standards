# App standards

The shared rules for every app Tõnis builds, in one place. This repo holds the **master copy** of the
`home-web-app-builder` skill.

```
home-web-app-builder/SKILL.md   good practice for every app (layer 1) and where to find the rest
home-web-app-builder/mobile.md  the phone app standard (layer 2): Budgeting, Kitchen, household and choir apps
```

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
