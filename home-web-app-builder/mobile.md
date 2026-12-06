# Mobile standard: phone apps

For every hosted app that people use mostly on a phone: **Budgeting**, **Kitchen**, and new household or choir apps.
Desktop work tools follow `docs/STANDARD.md` in `tusov-home/engineeringtools` instead. General rules for every app
(guiding the user, keyboard shortcuts, privacy, modules, teaching) are in `SKILL.md` next to this file.

**Behaviour and structure are shared; looks are free.** Everything in this file is the same in every phone app, so
they all work the same way in the hand. Colours, font, materials, icons, motion style and tone of voice belong to each
app and live in its `docs/STYLE.md` (section 10).

Written 05/12/2026 after reading Budgeting (2026-12-05 b) and Kitchen (aa869d9). Most rules describe what both apps
already do; the gaps found are in the status table at the end.

## 1. Reach and layout

- **Thumb zone.** Everything tapped often sits in the bottom half of the screen. The top is for reading: title, the
  day, status. (Kitchen: the recipes page puts its rows and search at the bottom; Budgeting: the tab bar.)
- **One bar at the bottom of every page** holds the page's main actions (Kitchen `.page-dock`, Budgeting `.tabs`).
  At most 5 items in a bottom navigation bar.
- **Swipe between pages** in the bar's order, and the same pages are reachable by tap. A swipe is a shortcut, never
  the only way.
- **No sideways-scrolling strips for navigation** (section tabs, filters): wrap them onto a second row so every
  choice is visible. A swipe that starts inside something that scrolls sideways by itself (a wide table) scrolls
  that, never the page (Budgeting `inSidewaysScroller` in `js/ui/swipe.js`; lesson from My money, 2026-12-06).
- **One content width** for pages, sheets and bars, so edges line up (Kitchen `--content-w` and `--gutter`).
  On a laptop the app stays a centred column; it does not stretch to 1366 px.
- **Safe areas.** The viewport tag has `viewport-fit=cover`, and bars use `env(safe-area-inset-bottom)` (and `-top`
  where something sits at the top edge). Without `viewport-fit=cover` the insets are 0 and bars can sit under the
  notch or the gesture line.
- **The keyboard lifts the bars.** Keep `interactive-widget=resizes-content` in the viewport tag, so the bottom bar and
  the field being typed in stay above the phone keyboard.
- `theme-color` for light and dark, matching the page background, so Android's status bar blends in.

## 2. Touch

- **Targets:** at least **44 × 44 px** for anything tappable, **48 px** high for main buttons and bottom-bar items.
  A small-looking control is fine if its tap area is big enough (padding or an invisible `::after`).
- At least **8 px** between neighbouring targets, so a thumb does not hit the wrong one.
- **No hover-only information.** Tooltips are a laptop extra; on the phone the same information is visible or one
  tap away.
- **Gestures always have a visible twin:** swipe to delete also has a Delete button; pull down to close also has tap
  above the sheet and Back. While dragging, say what letting go will do (Kitchen `#swipe-hint`).
- **Long-press** only for extras, never for the only way to do something. Turn off text selection and the callout on
  interactive areas (`user-select: none`, `-webkit-touch-callout: none`).
- **Haptics:** short (10–30 ms), only for a real event (saved, timer done, swipe committed), and off when the user
  turned them off. One module, `js/ui/haptics.js`.
- **The screen stays on** only while it is needed (a recipe open, a timer running), through the Wake Lock API, and is
  released when the page is hidden.

## 3. Typing and quick entry

- **The most frequent action takes 2 taps and about 5 seconds** from opening the app: e.g. add an expense, add an item
  to the shopping list. Measure it in the Playwright test (count the taps) when the feature is built.
- **Amounts:** `inputmode="decimal"`, accept both `12,30` and `12.30`, show the unit or currency next to the field,
  `autocomplete="off"`. No `type="number"` for money (it rejects the comma on some phones and changes with the scroll
  wheel).
- **Inputs are at least 16 px**, or iPhone Safari zooms the page when a field gets focus.
- `enterkeyhint` on single fields ("add", "search", "done"), and Enter does that action.
- **No keyboard pop-up on open:** a dialog or form gives focus to its heading (`tabindex="-1"`), not to a text box,
  unless typing is the only thing the screen is for (search, quick add).
- Pick lists, chips and steppers before free text, wherever the choices are known.
- Remember the last choice (payer, category, shop) as the default for the next entry.

## 4. Feedback, undo and questions

- **Undo instead of "are you sure?".** Delete, mark, move and copy happen at once and show a toast with **Undo**
  (about 6 s, longer when the user is still touching the screen). One toast module (`toast(text, { label, run })`).
- **Ask first only when undo cannot bring it back** (forget this phone, delete the whole collection, a change the
  other phone also needs to approve). Use an in-app dialog, never `confirm()`: the browser box cannot be styled,
  shows the web address, and its buttons say OK/Cancel instead of what happens.
- **Something that appears is visible:** a panel, offer or error that opens is scrolled into view or placed next to
  what the user is looking at, never below the fold or under the keyboard.
- **Buttons in a question say what happens:** *Delete recipe* / *Keep it*, never *Yes* / *No*.
- **Saved means saved:** every change is stored at once; no Save button for normal edits. Sync state is visible but
  quiet (an icon or a word near the title), with the time of the last sync one tap away.
- **Response time:** a tap answers within **0.1 s** (pressed state, toast or the change itself). Anything over 1 s
  shows what is happening; nothing over a few seconds runs without a way to cancel.

## 5. Back, sheets and pages

- **Every page and every sheet has an address** (`#month`, `#/meals`, `#/recipe/…`), so the phone's Back button and
  gesture step back one layer, like a native app.
- **Back closes the top layer first:** dialog → sheet → page → leaves the app. Back never leaves the app while a sheet
  or dialog is open. Native `<dialog>` already closes with Back in Chrome on Android; a sheet built from a `<div>` needs
  its own history entry.
- **The same steps on the laptop:** `Esc` closes the top layer, like Back.
- Closing a sheet returns to exactly where the user was (scroll position, the sheet it came from).
- After a reload, the app opens on the same page (from the address), or on the page the routine needs next
  (Budgeting: Month until the month is locked, then Wallet).

## 6. Offline, install and updates

- **Works offline:** a service worker with a cache name to bump. Fetch **network first with `cache: "no-cache"`**
  (GitHub Pages lets browsers keep files for 10 minutes; without it a phone mixes new HTML with old JS), and fall
  back to the saved copy when offline or when the site answers with an error. Preferred: a list of every app file
  (`APP_FILES`, Kitchen) saved at install, so even a screen never opened before works offline; a new JS file missing
  from the list is a bug, checked in the test. Saving files as they are fetched (Budgeting) also works, but only for
  screens opened once online.
- **Installs to the home screen:** `manifest.webmanifest` with name, short name, 192 and 512 px icons (plus a
  maskable one), `display: standalone`, theme and background colours. Offer installing once, in Settings.
- **Keeps its data:** call `navigator.storage.persist()` once there is data worth keeping. Backup to a file from the
  first version. iPhone users get a note to add the app to the Home Screen (Safari deletes site data after ~7 days
  without use otherwise).
- **Update banner:** compare the deployed version with the running one; show "New version · Reload" and never reload
  by itself while the user is typing.
- **Fast start:** usable within **1 s** on a mid-range Android phone when installed (test with 4× CPU slowdown in
  Playwright/Chrome DevTools). No frameworks, self-hosted fonts in WOFF2 (max 3 weights), pictures in WebP, nothing
  loaded from other sites. Large or rare screens can load their module on first use.
- **Share in:** where the app reads files (bank statements, recipes), add a share target or file handler to the
  manifest, so Android's share sheet can send the file straight to the app (Budgeting does this).

## 7. Type, spacing, colour and motion

- **Type scale:** body **16 px**; small text (labels, hints, muted second lines) at least **12 px** (0.75 rem); titles
  20–28 px; one or two big numbers per screen may be larger. Three or four sizes per screen; weight and colour make the
  rest of the hierarchy.
- **Sizes in `rem`**, so the phone's font-size setting works. Check at 200 % text size: nothing cut off, no sideways
  scrolling; text wraps, bars may grow taller.
- **Spacing** from the scale 4 · 8 · 12 · 16 · 24 · 32 px. Related things sit closer than unrelated ones.
- **Contrast:** text 4.5:1 against its background, large text and icons 3:1, in light **and** dark mode, also on
  frosted glass or pictures (check the worst spot of the background).
- **Never colour alone:** every status also has a word, a symbol or a number (Kitchen pantry: Have / Low / Out labels;
  Budgeting: the pace in %). Pairs that must look different also differ for red-green colour blindness.
- **Light and dark** both designed and tested; follow the phone's setting by default.
- **Motion** helps the user follow where something went (a sheet rising, a card flying off) and is short
  (150–300 ms). With `prefers-reduced-motion`, swap movement for a fade or nothing.

## 8. Two phones and sync

- **Local-first:** every change is saved on the phone at once and synced later (Google Sheet through Apps Script).
  The app works fully without a connection.
- Records carry `id`, `updatedAt` and `by`; the newer change wins; maps of timestamped entries merge entry by entry;
  deletions are kept as `deleted` markers so they reach the other phone.
- **Never rename a storage key or field without a migration.** Old data must keep loading.
- Device-only data (imported statements, timers, settings for this phone) is named as such in the code and in the
  Privacy section, and never goes into the shared Sheet.
- A change to `apps-script/Code.gs` must be said clearly: Tõnis pastes it by hand.

## 9. Public repositories

Budgeting and Kitchen are **public**. Code and rules are fine there; real data is not.
- Tests and fixtures use made-up data only: no real amounts, account numbers, addresses, tenant or family names, and no
  family recipes.
- Sync keys and Sheet addresses live on the phones and in Apps Script properties, never in the repo or in backups.
- Screenshots committed to the repo show the example data only.

## 10. What each app decides itself (`docs/STYLE.md`)

Short, one page: the app's mood in one sentence; colour tokens (light and dark) and what each is for; font(s) and
weights; materials (flat, paper, frosted glass…); icon style; corner radii; motion character; tone of the words;
feature rules that only this app has (e.g. Kitchen's sheet stack, Budgeting's monthly routine). Tokens live at the top
of `css/style.css`; STYLE.md says why they look that way, the CSS holds the values.

## 11. Tests (in every phone app)

- Playwright with the **Pixel 7** profile (touch, Android user agent) and a **1366 × 768 laptop** driven by keyboard.
- Widths **340, 360 and 412 px**, light and dark: no sideways scrolling (`scrollWidth <= clientWidth`) on any page or
  sheet; screenshots to the test folder, and look at them.
- Back: open a sheet, press Back (`page.go_back()`), the sheet closes and the page stays.
- Offline: start the app with the network off; it opens and shows the saved data.
- Update: a new version arrives on reload despite caching (both apps have this test).
- Two phones syncing through a fake Sheet, including a deletion and a change made on both.
- No page errors in the console.
- **Please check on your phone** (a test cannot): haptics, wake lock, share sheet, install prompt, the real keyboard
  covering fields, safe areas on a phone with a notch.

## Status per app (06/12/2026)

| Rule | Budgeting | Kitchen |
|---|---|---|
| Bottom bar, thumb zone, swipe between pages | ✓ | ✓ |
| `viewport-fit=cover` with safe-area insets | ✓ | **missing** in the viewport tag (insets are 0) |
| `interactive-widget=resizes-content` | ✓ | ✓ |
| Targets ≥ 44 px | ✓ (2026-12-06 a; measured on every page by `tests/mobile.spec.py`) | **to check**: small buttons, sort select 36 px, tag buttons 32 px |
| Small text ≥ 12 px | ✓ (measured by `tests/mobile.spec.py`) | **to check**: one label at 0.68 rem (11 px) |
| Undo toast instead of questions | ✓ (no `confirm()` left: Put all back has Undo, Forget this phone uses an in-app dialog) | ✓ |
| Money and amounts: `inputmode="decimal"`, comma | ✓ | n/a (quantities: check) |
| Back closes sheet/dialog, pages have addresses | ✓ (hash pages, native dialog) | ✓ (hash routes) |
| Offline, `no-cache` fetch | ✓ (`APP_FILES`, checked by a unit test) | ✓ (`APP_FILES`) |
| Update banner | ✓ | **none**: a reload gets the new version, the letter by the title shows it |
| `storage.persist()`, backup file | ✓ | ✓ |
| Wake lock | n/a | ✓ |
| Share target | ✓ | n/a |
| Reduced motion | ✓ | ✓ |
| Version MAJOR.MINOR.PATCH | compare ready (2026-12-06 a); switch to 1.0.0 with the next release | date + letter |

"To check" means: found in the CSS, not yet confirmed on screen (some may be decorative, or have a larger tap area).
Fix gaps when the app is next touched, and update this table.
