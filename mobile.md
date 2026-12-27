# Mobile standard: phone apps (level 2)

For every hosted app that people use mostly on a phone: **Budgeting**, **Kitchen**, and new household or choir apps.
Level 2 under `how-i-build.md` next to this file (values, workflow, keyboard, privacy, teaching): follow that first. Desktop work
tools follow `docs/STANDARD.md` in `tusov-home/engineeringtools` instead. The `phone-apps` account skill only points here.

**Behaviour and structure are shared; looks are free** within how-i-build §3e (clean and light). Everything in this standard is the same in
every phone app, so they all work the same way in the hand. Colours, font, materials, icons, motion style and tone of voice belong to each
app and live in its `docs/STYLE.md` (section 13).

**A rule counts when a test checks it.** Each rule says how it is checked: **[auto]** a Playwright or unit test,
**[look]** screenshots looked at, **[phone]** only a real phone can tell. "Please check on your phone" lists the
[phone] ones after a change. Measured targets are WCAG 2.2 AA and Chrome's Core Web Vitals.

Written 05/12/2026 after reading Budgeting and Kitchen; reviewed critically 06/12/2026. Both apps run the shared
phone checks (§14). **Each app keeps its own status against this file in `docs/STATUS.md`** (level 3): fix a gap when
touching that area and tick it there.

**What to read when** (split 27/12/2026, so a session reads only what its task needs). This file always; then every row that fits:

| When | Read |
|---|---|
| Layout, a bar, a button, a gesture, an input field | `mobile/touch.md` (§1, §2, §3) |
| A toast, question, error, save, form, dialog, sheet, page address, notice, next step | `mobile/feedback.md` (§4, §5, §6) |
| Stored data, sync, `sw.js`, install, updates, speed, reminders | `mobile/data.md` (§7, §8, §10) |
| Text size, spacing, colour, motion, words, screen readers, `docs/STYLE.md` | `mobile/look.md` (§9, §11, §13) |
| A test is written or changed; a page, dialog or sheet is added | `mobile/tests.md` (§14) |
| Before the first push of a session | `mobile/publish.md` (§15) |
| A new app, or a check of an app against the whole standard | all of them |

The lines under the headings below are reminders; the rules are in the files.

## 0. Files and modules (no build step)

Native browser ES modules, so GitHub Pages serves the files as they are (no Node, no bundler, upload and done).
The principles behind this layout are in `how-i-build` §4.

```
index.html          page structure only; loads <script type="module" src="js/main.js">
css/style.css       the look (colour tokens on :root, light + dark)
js/main.js          starts the app, wires modules together; little logic of its own
js/version.js       APP_VERSION (MAJOR.MINOR.PATCH), shown next to the title
js/state.js         the app's data model and the only place that changes it
js/storage.js       IndexedDB / localStorage, import/export, backups
js/sync.js          sync with the app's Google Sheet through apps-script/Code.gs (if it syncs)
js/ui/*.js          one file per screen or component (render + event handlers)
js/ui/shortcuts.js  all keyboard shortcuts in one table
js/lib/*.js         pure helpers with no DOM access (calculations, parsing, formatting)
sw.js, manifest.webmanifest   offline and install (§7)
vendor/, fonts/     self-hosted libraries and fonts with their LICENSE files
tests/              unit tests, Playwright, phone.config.json, made-up data only
docs/STYLE.md       looks and the app's own rules; docs/STATUS.md its status against this file
README.md, CHANGELOG.md, TODO.md, CLAUDE.md
```

Delivery: commit and push to `main`; GitHub tests and publishes it (§15).

## 1. Reach and layout → `mobile/touch.md`
Everything tapped often sits in the bottom half; no sideways scrolling at 340, 360 and 412 px.

## 2. Touch → `mobile/touch.md`
Targets at least 44 × 44 px; every gesture has a visible twin.

## 3. Typing and quick entry → `mobile/touch.md`
The most frequent action takes 2 taps; inputs at least 16 px; no keyboard pop-up on open.

## 4. Feedback, undo, errors and interruptions → `mobile/feedback.md`
Undo instead of "are you sure?"; a save that fails is said, never swallowed.

## 5. Back, sheets and pages → `mobile/feedback.md`
Back closes the top layer first: dialog, sheet, page.

## 6. Guiding: one next step, and where messages go → `mobile/feedback.md`
One next step; one place per message.

## 7. Offline, install and updates → `mobile/data.md`
Everything works offline; a new file goes into `APP_FILES`; an app deletes only its own saved copies.

## 8. Reminders outside the app → `mobile/data.md`

## 9. Accessibility (beyond touch and contrast) → `mobile/look.md`
WCAG 2.2 AA, checked with axe.

## 10. Two phones and sync → `mobile/data.md`
Local first, then sync; never rename a storage key or field without a migration.

## 11. Type, spacing, colour, motion and words → `mobile/look.md`
Body text 16 px, never under 12 px; never colour alone; light and dark.

## 12. Security and public repositories

- **Content security policy** in `index.html`: `default-src 'self'`, `script-src 'self'` (no inline scripts),
  `connect-src` only `'self'` and the app's sync service (Google Apps Script: `script.google.com`,
  `script.googleusercontent.com`), `object-src 'none'`, `base-uri 'self'`. A test checks that a request to another
  site is blocked. [auto]
- Everything people type goes into the page through one escape function (`esc()`); no `innerHTML` with unescaped
  data. [look in review]
- Budgeting and Kitchen are **public**. Code and rules are fine there; real data is not: tests and fixtures use
  made-up data only (no real amounts, account numbers, addresses, tenant or family names, family recipes). Sync keys
  and Sheet addresses live on the phones and in Apps Script properties, never in the repo or in backups. Screenshots
  in the repo show example data only. `tests/check_public.py` (in app-standards) finds addresses, accounts, phone
  numbers, e-mail addresses and keys: run it before every push, because after the push it is on GitHub (§15). [auto]

## 13. What each app decides itself (`docs/STYLE.md`) → `mobile/look.md`

## 14. Tests (in every phone app) → `mobile/tests.md`
The shared phone checks run for anything visible.

## 15. Publishing: quick tests first, all tests after (chosen 22/12/2026) → `mobile/publish.md`
`check_public.py`, lint, the unit tests and the tests of the change before every push; then follow the run.
