# Mobile standard: phone apps (level 2)

For every hosted app that people use mostly on a phone: **Budgeting**, **Kitchen**, and new household or choir apps.
Level 2 under `how-i-build.md` next to this file (values, workflow, keyboard, privacy, teaching): follow that first. Desktop work
tools follow `docs/STANDARD.md` in `tusov-home/engineeringtools` instead. The `phone-apps` account skill only points here.

**Behaviour and structure are shared; looks are free.** Everything in this file is the same in every phone app, so
they all work the same way in the hand. Colours, font, materials, icons, motion style and tone of voice belong to each
app and live in its `docs/STYLE.md` (section 13).

**A rule counts when a test checks it.** Each rule says how it is checked: **[auto]** a Playwright or unit test,
**[look]** screenshots looked at, **[phone]** only a real phone can tell. "Please check on your phone" lists the
[phone] ones after a change. Measured targets are WCAG 2.2 AA and Chrome's Core Web Vitals.

Written 05/12/2026 after reading Budgeting and Kitchen; reviewed critically 06/12/2026. Both apps run the shared
phone checks (§14). **Each app keeps its own status against this file in `docs/STATUS.md`** (level 3): fix a gap when
touching that area and tick it there.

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

## 1. Reach and layout

- **Thumb zone.** Everything tapped often sits in the bottom half of the screen. The top is for reading: title, the
  day, status. (Kitchen: the recipes page puts its rows and search at the bottom; Budgeting: the tab bar.) [look]
- **One bar at the bottom of every page** holds the page's main actions (Kitchen `.page-dock`, Budgeting `.tabs`).
  At most 5 items in a bottom navigation bar. [look]
- **Swipe between pages** in the bar's order, and the same pages are reachable by tap. A swipe is a shortcut, never
  the only way. [auto]
- **No sideways-scrolling strips for navigation** (section tabs, filters): wrap them onto a second row so every
  choice is visible. A swipe that starts inside something that scrolls sideways by itself (a wide table) scrolls
  that, never the page (Budgeting `inSidewaysScroller` in `js/ui/swipe.js`). [auto]
- **One content width** for pages, sheets and bars, so edges line up (Kitchen `--content-w` and `--gutter`).
  On a laptop the app stays a centred column; it does not stretch to 1366 px. [look]
- **Safe areas.** The viewport tag has `viewport-fit=cover`, and bars use `env(safe-area-inset-bottom)` (and `-top`
  where something sits at the top edge). Without `viewport-fit=cover` the insets are 0 and bars can sit under the
  notch or the gesture line. [auto: tag present; phone: notch]
- **Typing gets the room.** Keep `interactive-widget=resizes-content`, so the page ends where the keyboard starts.
  While a text field has focus on a touch screen, **fixed bottom bars step aside** (tabs, docks, next-step bar):
  with two bars on top of the keyboard there is no room left for the field (Budgeting `js/ui/keyboard.js`,
  `body.typing`). A bar that **holds** the field (Kitchen's search and add docks) stays and rides on the keyboard;
  only the others step aside. [auto]
- **Focus is never hidden** (WCAG 2.4.11): a focused field or button is never covered by a fixed bar, a toast or the
  keyboard; scroll it into view when it would be. [auto]
- `theme-color` for light and dark, matching the page background, so Android's status bar blends in. [auto]
- **Landscape and big screens:** nothing breaks when the phone is turned or on a tablet: no sideways scrolling,
  bars still reachable, dialogs fit (they may scroll). [auto: 915 × 412]
- **A sideways layout turns the bars with the phone** (only if an app has one of its own; not a must): what is leftmost in
  the upright bottom bar is lowest in the column on the right, and the header goes to the left edge. The order never
  changes, so the thumb finds everything again. In CSS `flex-direction: column-reverse`, without order numbers of its own
  (Part Coach 3.12.4, `css/fall.css`). When the picture itself is turned, **arrows on buttons turn with it:** there higher is to the
  right and later is up, so ▲ becomes ▶ (one span around the arrow, turned in CSS; Part Coach 3.13.0). [auto]

## 2. Touch

- **Targets:** at least **44 × 44 px** for anything tappable, **48 px** high for main buttons and bottom-bar items.
  A small-looking control is fine if its tap area is big enough (padding or an invisible `::after`). [auto]
- **Two heights:** main rows (the readout or main action row, the play row, the tabs) **48 px**; every other button
  **40 px** to the eye, tapped on 44 through an invisible `::after`. Set once as tokens (`--h-main`, `--h-btn`), so
  a screen never mixes many sizes (Part Coach 3.2.8). [auto]
- **Something you can tap must look tappable to the browser too.** Chrome on a phone moves a tap that lands near a
  target onto the nearest element that listens for clicks (touch adjustment). A canvas or area that only handles
  `pointerdown`/`pointerup` then loses taps near its edge to a clickable neighbour. Give it a `click` listener (it
  may do nothing) and keep the neighbour 8 px away (Part Coach 3.2.9: the song map lost taps to the status line). [auto]
- **A tap that closes a pop-up or menu does nothing else:** what lies behind it does not react (no play, no jump), and
  the next tap works as usual. Remember on `pointerdown` (on `window`, with capture, before the pop-up closes itself)
  that one was open, and ignore that press until the finger is up (Part Coach 3.2.40, `js/ui/graph-touch.js`). [auto]
- **A press that stops a movement does nothing else:** a finger that catches a flick holds it still; a tap then starts nothing, and
  what was playing before plays on when the finger is gone (Part Coach 3.16.3, `catchGlide()` in `js/ui/flick.js`). [auto]
- At least **8 px** between neighbouring targets, so a thumb does not hit the wrong one. [look]
- **No hover-only information.** Tooltips are a laptop extra; on the phone the same information is visible or one
  tap away. [look]
- **Gestures always have a visible twin** (WCAG 2.5.7): swipe to delete also has a Delete button; pull down to close
  also has tap above the sheet and Back. While dragging, say what letting go will do (Kitchen `#swipe-hint`). [auto]
- **Long-press** only for extras, never for the only way to do something. Turn off text selection and the callout on
  interactive areas (`user-select: none`, `-webkit-touch-callout: none`). [look]
- **Haptics:** short (10–30 ms), only for a real event (saved, timer done, swipe committed), and off when the user
  turned them off. One module, `js/ui/haptics.js`. [phone]
- **The screen stays on** only while it is needed (a recipe open, a timer running), through the Wake Lock API, and is
  released when the page is hidden. [phone]
- **Speeds come from the events' own times:** a flick or swipe measures its speed with `e.timeStamp` (when the finger
  was there), never `performance.now()` in the handler (when the code got round to it). On a busy phone the touches wait
  in a queue, and a quick flick then looks like a slow drag (Part Coach 3.1.14). Tests give each touch its time
  (`timestamp` in CDP's `Input.dispatchTouchEvent`) and flick once while the page is busy. [auto]

## 3. Typing and quick entry

- **The most frequent action takes 2 taps and about 5 seconds** from opening the app: e.g. add an expense, add an item
  to the shopping list. Count the taps in the Playwright test when the feature is built. [auto]
- **Amounts:** `inputmode="decimal"`, accept both `12,30` and `12.30`, show the unit or currency next to the field,
  `autocomplete="off"`. No `type="number"` for money (it rejects the comma on some phones and changes with the scroll
  wheel). [auto]
- **Inputs are at least 16 px**, or iPhone Safari zooms the page when a field gets focus. [auto]
- `enterkeyhint` on single fields ("add", "search", "done"), and Enter does that action. [auto]
- **No keyboard pop-up on open:** a dialog or form gives focus to its heading (`tabindex="-1"`), not to a text box,
  unless typing is the only thing the screen is for (search, quick add). [auto]
- Pick lists, chips and steppers before free text, wherever the choices are known. [look]
- Remember the last choice (payer, category, shop) as the default for the next entry. [auto]
- **Errors inline:** a wrong value is named next to the field when leaving it or on Save, with the way out
  ("Amount: please enter a number, e.g. 12,50"), never only in a toast. [auto]

## 4. Feedback, undo, errors and interruptions

- **Undo instead of "are you sure?".** Delete, mark, move and copy happen at once and show a toast with **Undo**
  (about 6 s, longer when the user is still touching the screen). One toast module (`toast(text, { label, run })`). [auto]
- **Ask first only when undo cannot bring it back** (forget this phone, delete the whole collection, a change the
  other phone also needs to approve). Use an in-app dialog, never `confirm()`: the browser box cannot be styled,
  shows the web address, and its buttons say OK/Cancel instead of what happens. [auto: no `confirm(` in js/]
- **Something that appears is visible:** a panel, offer or error that opens is scrolled into view or placed next to
  what the user is looking at, never below the fold or under the keyboard. [auto]
- **Something that opens by itself moves no button and covers nothing in use:** it lies over a quiet part of the screen. A question
  that came half a second after an edit made the graph lower, and the next tap hit the wrong piano key (Part Coach 3.15.0).
  Test: the place of the buttons before and after is the same. [auto]
- **Buttons in a question say what happens:** *Delete recipe* / *Keep it*, never *Yes* / *No*. [look]
- **A question that deletes for good is safe by default:** the focus starts on the button that keeps things, so Enter
  never deletes, and in a list to choose from, items with the user's own edits start without a tick (Part Coach 3.3.0,
  *Remove old songs?*). [auto]
- **Saved means saved:** every change is stored at once; no Save button for normal edits. Sync state is visible but
  quiet (an icon or a word near the title), with the time of the last sync one tap away. [auto]
- **When saving waits a moment** (to write quick edits once), copy the data and the id of its item at the moment of the
  edit, and write it at once when another item opens or the app is left (`visibilitychange`, `pagehide`). Otherwise an
  edit can land in the wrong item (Part Coach 3.0.10, `js/ui/edits.js`). [auto]
- **Change a saved record only through one function that waits its turn** and reads a fresh copy (Part Coach 3.0.15,
  `libChange()` in `js/storage.js`). Reading, changing and writing back by hand undoes what was saved in between. Test:
  save two different things in one record at the same moment; both must stay. [auto]
- **A save that fails is said, never swallowed.** Writing to `localStorage` or IndexedDB can fail (storage full,
  private mode). The save function returns whether it worked; on failure a toast says what was not saved and the way
  out (*Couldn’t save the bookmark on this device. Free some storage, then try again.*), and the screen does not
  pretend it was. One small module does all device storage, so this is handled once (Part Coach 3.0.20, 3.1.3). [auto:
  make `setItem` throw in a test]
- **Response time:** a tap answers within **100 ms** (pressed state, toast or the change itself); every interaction
  is done within **200 ms** (INP "good"). Anything over 1 s shows what is happening; nothing over a few seconds runs
  without a way to cancel. [auto: 4× CPU slowdown]
- **Safety net for errors:** a plain script loaded before the app's modules (`js/errors.js`) catches every error and
  failed promise, also a module that fails to load. The data stays as it is; a banner says *Something went wrong.
  Your data is safe.* with **Reload** and **Copy details**. Errors go into a local log (last 20: time, message,
  page, version), never sent; Settings → Privacy can copy or clear it. Harmless browser noise (ResizeObserver) is
  ignored. [auto]
- **Interruptions lose nothing.** Android closes apps in the background (a call, the camera). What was typed into an
  open form is kept on the phone (one draft, 7 days) and filled in again when the same form opens; after a restart a
  note says it is kept. Saving or cancelling deletes it. "The same form" = same title and starting values, so an
  edit of another record never gets it (Budgeting `js/ui/form.js`). [auto]
- **Esc/Back finish a form at once** (listen to the dialog's `cancel` event, not only `close`), so a form opened
  right after never inherits the old one's ending. [auto]

## 5. Back, sheets and pages

- **Every page and every sheet has an address** (`#month`, `#/meals`, `#/recipe/…`), so the phone's Back button and
  gesture step back one layer, like a native app. [auto]
- **Back closes the top layer first:** dialog → sheet → page → leaves the app. Back never leaves the app while a sheet
  or dialog is open. Native `<dialog>` already closes with Back in Chrome on Android; a sheet built from a `<div>` needs
  its own history entry. [auto for sheets; phone for native dialogs]
- **The same steps on the laptop:** `Esc` closes the top layer, like Back. [auto]
- **The page behind an open dialog or sheet never scrolls**, also when the finger drags beside the card or on the
  shade. A native `<dialog>` does not stop this by itself. One CSS rule does, and the page keeps its place:
  `html:has(dialog[open]) { overflow: hidden; }` (add the app's own sheets to the selector), with
  `scrollbar-gutter: stable` on `html` so nothing shifts sideways on the laptop. The card itself gets
  `overscroll-behavior: contain`. (Kitchen 1.2.1) [auto]
- **Opening another item while one is being edited:** without changes the editor just closes; with changes the app asks
  first (keep, cancel, keep working) and then closes it. Whatever opens the other item waits for the answer. (Part Coach
  3.0.11, `leaveEditor`) [auto]
- Closing a sheet returns to exactly where the user was (scroll position, the sheet it came from). [auto]
- After a reload, the app opens on the same page (from the address), or on the page the routine needs next
  (Budgeting: Month until the month is locked, then Wallet). [auto]

## 6. Guiding: one next step, and where messages go

The general rules are in `how-i-build` §3b; on a phone they take this shape.

- **Next-step bar** in apps with routines: one slim bar just above the bottom bar, on every page, with the single
  next action and a button that does it (and a key on the laptop, e.g. `G`). It hides when nothing is due. A small
  pure function decides (`nextStep(facts)` in `js/lib/`, unit tested, rules in priority order); the bar module only
  gathers facts, draws and runs. Its button only *goes* somewhere or starts what the user would start anyway; it
  never saves money data on its own. (Budgeting `js/lib/nextstep.js`, `js/ui/nextbar.js`.) [auto]
- **Where a message goes** (one place per message, never the same thing twice on one screen):

  | Channel | For | Example |
  |---|---|---|
  | Next-step bar | the one next action of a routine | "Withdraw 33,80 € · Copy & open Revolut" |
  | Top notice (tappable) | something someone waits for, or a state that blocks the routine | "Kristiina approved the budget" |
  | Flat notice | information, no action | "October is closed down" |
  | Toast | the result of what you just did, with Undo | "Marked as transferred · Undo" |
  | Pop-up | only right after the user's own action finished a step, and they asked for it | "All sorted. Quick review" |
  | Badge on a tab | a count waiting on that page | "3" on Purchases |

  When the bar and a top notice would say the same, the notice gives the *why* and the bar the *do*, or one of them
  stays away. [look]
- **Tappable looks tappable:** a notice that does something has a border, its action on its own underlined line and
  a › at the right; information-only notices are flat. [auto]
- **Pop-ups never interrupt:** they don't open over a form the user opened, or after the user left the page; then the
  bar carries the step. [auto]

## 7. Offline, install and updates

- **Works offline:** a service worker with a cache name to bump. Fetch **network first with `cache: "no-cache"`**
  (GitHub Pages lets browsers keep files for 10 minutes; without it a phone mixes new HTML with old JS), and fall
  back to the saved copy when offline or when the site answers with an error. A list of every app file
  (`APP_FILES`) is saved at install, so even a screen never opened before works offline; a unit test fails when a new
  JS file is missing from the list. [auto]
- **An app deletes only its own saved copies.** Saved copies (`caches`), `localStorage` and "clear site data" belong to
  the web address, so all apps under `tusov-home.github.io` share them. Every cache name starts with the app's own
  prefix (`kitchen-app-`, `household-budget-`), and clean-up (in `activate`, and in an update button) touches only
  names with that prefix. Until 22/12/2026 Kitchen and Budgeting each removed the other's copy, and the other app then
  did not open without internet. [auto]
- **Everything the service worker hands out says "ask again"** (`Cache-Control: no-cache` on the answer). Chrome also
  keeps scripts in its own memory and trusts GitHub's 10 minutes: a reload in the same tab can then run an old file
  without asking the worker, even right after an update (Part Coach 3.1.13). [auto]
- **Installs to the home screen:** `manifest.webmanifest` with name, short name, 192 and 512 px icons (plus a
  maskable one), `display: standalone`, theme and background colours. Offer installing once, in Settings. [auto]
- **Keeps its data:** call `navigator.storage.persist()` once there is data worth keeping. Backup to a file from the
  first version, and a test that restores a backup made by the previous version. iPhone users get a note to add the
  app to the Home Screen (Safari deletes site data after ~7 days without use otherwise). [auto]
- **Update banner:** compare the deployed version with the running one (MAJOR.MINOR.PATCH, compared as numbers); show
  "New version · Reload" and never reload by itself while the user is typing. [auto]
- **What's new:** after an update, one short line or card says what changed for the user (from the CHANGELOG's first
  bullet), once. [auto]
- **Rollback:** a bad release is undone by reverting the commit and releasing it as a *new, higher* version (phones
  only move forward). Write it in the repo's CLAUDE.md. [—]
- **Fast start:** usable within **1 s** on a mid-range Android phone when installed (test with 4× CPU slowdown).
  A start screen counts: it must be gone within the same second (a greeting may stay longer once a day, as in
  Kitchen). No layout jumps after the first paint (CLS under 0.1). No frameworks, self-hosted fonts in WOFF2 (max 3 weights),
  pictures in WebP, nothing loaded from other sites. Large or rare screens can load their module on first use. [auto]
- **Stays fast with years of data:** a test with 2 years of made-up records (thousands of rows, the app's
  `tests/bigdata.js`) keeps every screen usable within the same limits; long lists draw what is visible or page in
  steps. Lesson from Budgeting: a screen that asks the store for the same kind of record once per row gets slow
  with years of data; keep records of one type ready (cached until the next change). [auto]
- **How speed is measured** (shared checks): 4× slower CPU through Chrome DevTools; cold starts from the saved
  copy (the service worker), median of three; page switches from setting the address until the next frame; taps
  with the browser's Event Timing (the same numbers Chrome reports as INP; under 16 ms is not recorded and counts as
  fast). Only the date is shifted for test data; Playwright's fake clock would also fake the timers being measured.
- **Share in:** where the app reads files (bank statements, recipes), add a share target or file handler to the
  manifest, so Android's share sheet can send the file straight to the app (Budgeting does this). [phone]

## 8. Reminders outside the app

- An app with a weekly or monthly routine **reminds without being opened**. Simplest and private: Settings offers
  "Add a weekly reminder to my calendar" (an `.ics` file with a repeating event and a link back to the page).
  Push notifications need a small server and a privacy note; only with a clear Yes and a way to turn them off. [phone]
- Never more than one reminder per routine step; a reminder links to the exact page (`#buys`). [—]

## 9. Accessibility (beyond touch and contrast)

- **WCAG 2.2 AA** is the target. An automatic **axe** check runs on every page and open dialog in the Playwright
  tests (self-hosted copy in `tests/vendor/`), with no serious or critical findings. [auto]
- **Screen readers (TalkBack):** one `h1` per page and headings in order; every icon-only button has a label; toasts
  and banners are announced (`role="status"` / `role="alert"`); dialogs have a label and return focus where they
  came from; the current tab has `aria-current="page"`. One manual TalkBack pass before each MINOR/MAJOR release. [auto + phone]
- **Text size 200 %:** nothing cut off, no sideways scrolling; text wraps, bars may grow taller. Sizes in `rem`. [auto]
- **Reduced motion and colour** as in §11. [auto]

## 10. Two phones and sync

- **Local-first:** every change is saved on the phone at once and synced later (Google Sheet through Apps Script).
  The app works fully without a connection. [auto]
- Records carry `id`, `updatedAt` and `by`; the newer change wins; maps of timestamped entries merge entry by entry;
  deletions are kept as `deleted` markers so they reach the other phone. [auto]
- **When both changed the same thing,** the one that lost is not silently gone: the screen says "Kristiina changed
  this too; hers is newer" with a way to put yours back, where it matters (money amounts, approvals). [auto]
- **Never rename a storage key or field without a migration.** Old data must keep loading; keep a fixture of the
  oldest format still in use and a test that loads it. [auto]
- **Stored data belongs to the web address** (its domain). Moving an app to another GitHub account or a custom domain
  gives everyone an empty app; a new path on the same domain keeps the data, but breaks links and home screen icons,
  because GitHub Pages does not redirect. Decide the address before sharing an app (Part Coach, 17/12/2026). [—]
- Device-only data (imported statements, timers, settings for this phone, error log, form draft) is named as such in
  the code and in the Privacy section, and never goes into the shared Sheet or a backup. [auto]
- A change to `apps-script/Code.gs` must be said clearly: Tõnis pastes it by hand. [—]

## 11. Type, spacing, colour, motion and words

- **Type scale:** body **16 px**; small text (labels, hints, muted second lines) at least **12 px** (0.75 rem); titles
  20–28 px; one or two big numbers per screen may be larger. Three or four sizes per screen. [auto: 12 px]
- **Spacing** from the scale 4 · 8 · 12 · 16 · 24 · 32 px. Related things sit closer than unrelated ones. [look]
- **Contrast:** text 4.5:1 against its background, large text and icons 3:1, in light **and** dark mode, also on
  frosted glass or pictures (check the worst spot of the background). [auto: axe; look: glass]
- **Never colour alone:** every status also has a word, a symbol or a number. Pairs that must look different also
  differ for red-green colour blindness. [look]
- **Light and dark** both designed and tested; follow the phone's setting by default. [auto]
- **A setting for dark or light** (if the app has one: *Same as this device*, *Dark*, *Light*): one small plain script in the
  `<head>`, before the styles, decides and writes `<html data-theme="dark">`, so the first picture has the right colour. The
  styles look only at `data-theme`, never at `prefers-color-scheme`, and dark stands inside `@media screen`, so paper stays
  light. It also sets `theme-color`; drawings (canvas) paint themselves again (Part Coach 3.12.0, `js/theme.js`). [auto]
- **Motion** helps the user follow where something went and is short (150–300 ms). With `prefers-reduced-motion`,
  swap movement for a fade or nothing. [auto]
- **Words** follow how-i-build §3b (verbs on buttons, one name per thing, units). Here: each app keeps its
  **glossary** in `docs/STYLE.md` (*pocket*, *wallet*, *deposit*, *withdraw*); dates and amounts use `Intl` with the
  app's locale. UI language is a per-app choice (English now; a second language means all
  text in one module per language). [look]
- **Privacy on screen** (money and health apps): a "Hide amounts" switch shows •••• instead of numbers, for showing
  the phone to someone. [auto]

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

## 13. What each app decides itself (`docs/STYLE.md`)

Short, one page: the app's mood in one sentence; colour tokens (light and dark) and what each is for; font(s) and
weights; materials (flat, paper, frosted glass…); icon style; corner radii; motion character; tone of the words and
the glossary; feature rules that only this app has (e.g. Kitchen's sheet stack, Budgeting's monthly routine). Tokens
live at the top of `css/style.css`; STYLE.md says why they look that way, the CSS holds the values.

**For a new app, write STYLE.md before any CSS:** 4–6 named colours, the font(s) and their roles, and a rough text
sketch of the main screen. Then check the plan against typical "AI-made" looks and change what is only a default:
cream background with a terracotta accent; near-black with one acid-green accent; identical rounded cards with the
same grey shadow; CAPITAL labels above every heading; "A · B · C" meta lines; "→" on every button. The app's own
subject (money, cooking, singing) is where its look comes from. A look Tõnis asks for always wins.

## 14. Tests (in every phone app)

- **Shared checks, one copy:** the checks that are the same in every app (tap sizes, 12 px text, sideways scrolling
  at 340/360/412 px light and dark, landscape, 200 % text, typing and focus not hidden, no `confirm()`, offline
  start, the page behind a dialog or sheet staying still, `APP_FILES` complete, CSP blocks other sites, error banner, axe) live in
  **`tusov-home/app-standards/tests/phone_checks.py`**. Each app keeps only `tests/phone.config.json` (pages, made-up
  example data, dialogs, typing field, bottom bars) and runs, with app-standards cloned next to it:
  `python3 ../app-standards/tests/phone_checks.py tests/phone.config.json`. A new page, dialog or sheet goes into the
  config the same day. An app without page addresses gives the steps to each page; an agreed gap goes under `known` with
  its reason, and fails as soon as it is solved, until it is taken out (Part Coach, 22/12/2026). Exemptions the checker knows: screen-reader-only text, links and inline buttons inside a
  sentence (WCAG 2.5.8), a check box or file input measured by its label, a small control with a 44 px `::after`.
- Playwright with the **Pixel 7** profile (touch, Android user agent) and a **1366 × 768 laptop** driven by keyboard.
- **Anything new or moved on the screen is opened at 340, 360 and 412 px wide in the app's own tests:** a menu, a pop-up, a
  row of buttons; inside the screen, on one line, nothing cut off (Part Coach, 22/12/2026: a menu tested only at laptop
  width was cut off on every phone for four versions). [auto]
- **A pop-up is whole and nothing lies on it,** at every size the app has a layout for, also sideways: for each slider, word
  and button in it, `document.elementFromPoint` in its middle gives something inside the pop-up, and it does not end
  below the pop-up's edge. A place inside the screen is not enough (Part Coach 3.11.2: the microphone lay on the volume,
  and on a low screen the slider was cut off; `SEEN` in its `tests/test_fall.py`). [auto]
- **Something that catches touches beyond what you see is tested on its neighbours too,** on the smallest screen as well: tap right
  beside, above and below it. The words of a lyric line, easy to grab, also caught the taps on the piano keys under them; a test
  that tapped one free key saw nothing (Part Coach 3.14.0). [auto]
- Back: open a sheet, press Back (`page.go_back()`), the sheet closes and the page stays.
- Update: a new version arrives on reload despite caching.
- **Which file a page really ran:** let the test's copy of the file set a marker (`globalThis.testBuild = 'B'`) and read
  that. `import()` from `page.evaluate` is no proof: it can load the file again by its own way. For "the next start"
  after a new service worker took over, open a new page rather than reloading (Part Coach 3.1.13).
- Two phones syncing through a fake Sheet, including a deletion and a change made on both.
- **Saved reference screenshots** of each page (example data, fixed date) compared pixel by pixel; a difference
  fails the test until the new picture is looked at and accepted. [auto]
- No page errors in the console.
- **Wait for the page, not for the address.** The address (`#month`) changes at once, the page is drawn a moment later;
  a test that looks in between passes on a fast computer and fails now and then on GitHub. Wait for the new page's
  heading. `tests/slow_draw.py` (app-standards) draws every page late on purpose, so such checks fail every time
  (Budgeting, 22/12/2026: 2 of 211, and one real bug: an action that ran before its page was there). [auto]
- **Please check on your phone** (a test cannot): haptics, wake lock, share sheet, install prompt, the real keyboard,
  safe areas on a phone with a notch, TalkBack, Back on native dialogs, reminders.

## 15. Publishing: quick tests first, all tests after (chosen 22/12/2026)

Every push to `main` starts the app's `.github/workflows/publish.yml`, a short file that calls the one shared copy,
`.github/workflows/publish-app.yml` in `tusov-home/app-standards`:

| Step | What | Red means |
|---|---|---|
| 1 Quick tests | `check_public.py`, unit tests, the app starts and every page shows something | nothing was published |
| 2 Publish | GitHub Pages, only the newest commit on `main` | the old version stays online |
| 3 All other tests | side by side, each on its own machine | **it is live and something is broken:** fix it or roll back before anything else |

- **Before every push, here:** `python3 ../app-standards/tests/check_public.py`, the unit tests and the tests of the
  screens the change touches. The rest runs on GitHub.
- **Saved data, sync, `sw.js`, `Code.gs` or a big change:** push to the branch `try-next` first
  (`git push --force origin HEAD:try-next`). All tests run there and nothing is published. Green: the same commit goes
  to `main`. Always this one branch, overwritten each time: a claude.ai session cannot delete branches on GitHub.
  Other finished `try-…` branches: `tidy-branches.yml` (app-standards) deletes them where a repo calls it.
- **After a push:** `gh run list -R <repo> --commit "$(git rev-parse HEAD)"`, then `gh run view <id> --json jobs`. Say
  when steps 1 and 2 are green ("live"), and give the result of step 3 before the session ends.
- **A step 3 test that fails only sometimes** is a finding (how-i-build §7c), never a reason to press "Re-run" and go on.
- **"2 Publish" red with "No artifacts named github-pages":** GitHub did not see its own package yet (twice on
  22/12/2026; since then the job waits 20 s first). If it still happens, start a new run: `gh workflow run publish.yml -R <repo> --ref main`. "Re-run" can never work here: it adds a second package to the same
  run and stops with "Multiple artifacts".
- **Stopped by the clock:** look at the log which step was running. The limits count for the tests alone (since 22/12/2026), so a
  stopped test step hangs; a slow "Get the test browser" is GitHub's bad day, and only then "Re-run failed jobs" is right.
- Pages setting of each app: *Settings → Pages → Source:* **GitHub Actions**. "Deploy from a branch" publishes
  without waiting for any test; "None" takes the site down.
- A change to `publish-app.yml` reaches every app: try it on a `try-…` branch of one app first.
