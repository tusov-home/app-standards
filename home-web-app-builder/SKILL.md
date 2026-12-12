---
name: "home-web-app-builder"
description: "Use when building or changing a web app or offline work tool with Tõnis (household, choir, engineering tools): modular, privacy-first, keyboard-friendly, tested, explained so he learns."
---

# Building web apps with Tõnis

Tõnis builds small but serious web apps for himself, his household and his choir (Part Coach was the first: ~13,000 lines in one file), and offline engineering/work tools for his job (STM solver, Year Planner, Gantt, Snip & sketch, rebar calculator, in the repo `tusov-home/engineeringtools`). He wants each new app to be **modular from day one** and wants to **improve his own developer skills** while we build. Follow this workflow.

**Three layers of rules.** (1) This file: good practice for every app. (2) The platform standard: a **phone app**
(Budgeting, Kitchen, household and choir apps) → read **`mobile.md` next to this file** before touching its layout,
touch, input or navigation; a **desktop work tool** → read `docs/STANDARD.md` in `tusov-home/engineeringtools`.
(3) The app's own `docs/STYLE.md` (colours, font, mood, its own feature rules). Behaviour and structure are shared;
looks are free. Master copy of this skill and `mobile.md`: the repo `tusov-home/app-standards` (change it there first,
then send the same change as a skill card).

## 1. Before building: ask, keep it simple
- For anything bigger than a small, clear change, ask 1–4 short clarifying questions first (use the question tool, recommended option first). He does not want things overcomplicated.
- Small, unambiguous changes: just build them.
- Propose a lean first version (the smallest thing that is actually useful) and a list of "later" ideas, instead of building everything at once.
- Settle early: who uses it (one person or shared), where the data lives, what is sensitive.

## 1b. Who does the work: Opus plans and reviews, Sonnet builds (chosen Dec 2026)
Opus plans and reviews; a Sonnet sub-agent implements when that is worth it. Decide per task:
- **Opus does it directly:** changes in one or two files; debugging where finding the cause is the real work;
  engineering calculation logic that must be exactly right (solver, code checks, rebar rules).
- **Hand to Sonnet:** a new feature or module across several files once the plan is clear; volume work (many tests,
  repetitive UI parts, repo-wide refactors, docs); long routine tasks that would fill the chat.
- **The brief carries everything:** the sub-agent starts from zero and sees no chat, so give it the goal, files,
  steps, rules to follow (this skill, `docs/STANDARD.md`, the app's CLAUDE.md) and the checks that prove it works.
- **Review before delivery:** read the diff, run the tests again, fix or send back. Opus owns the result.
- Say it in one line when handing over ("Handing the build to Sonnet"). Tõnis can override either way.
- In Claude Code the same split works with `/model sonnet` plus `/advisor opus`, or `opusplan` with plan mode.

## 2. His devices
- **Phone: Android** (Chrome). **Laptop: Windows** (Chrome or Edge). For longer development and editing sessions he works on the laptop and uses keyboard shortcuts a lot.
- Design and test for both: Android phone first for everyday use, Windows laptop with keyboard for heavier work. Other users (choir members, family) may have iPhones, so keep the iPhone notes below in mind.
- When giving him instructions for his own computer, assume Windows (File Explorer, PowerShell, `Ctrl` keys, Windows paths).

## 3. Keyboard shortcuts in every app
Every app gets keyboard shortcuts for its frequent actions, wherever it makes sense.
- **Conventions he already knows:** `Ctrl+Z` / `Ctrl+Y` (or `Ctrl+Shift+Z`) undo/redo, `Ctrl+S` save/export where meaningful, `Enter` confirm, `Esc` close a dialog or cancel, `Delete` remove the selected item, arrow keys to move or step, `Space` play/pause in media apps, `/` or `Ctrl+K` to search, `N` for new item, `?` to show the shortcut list.
- Use `Ctrl` on Windows and also accept `Cmd` (`metaKey`) so a Mac would work too.
- **Never fire shortcuts while the user is typing** in an input, textarea, select or contenteditable (except `Esc`, and `Enter` to submit forms).
- Don't take over browser-reserved combinations (`Ctrl+W`, `Ctrl+T`, `Ctrl+N`, `Ctrl+Tab`, `Ctrl+L`, `F5`).
- Make them discoverable: show the shortcut in button tooltips (`title="Undo (Ctrl+Z)"`) and provide a `?` overlay listing all shortcuts. Keep the full list in the README.
- Put all shortcut handling in one module (`js/ui/shortcuts.js`) with a single table of key → action, so it is easy to read and extend.
- Everything reachable by keyboard: visible focus outlines, sensible tab order, dialogs that trap focus and close with `Esc`.
- Test shortcuts in Playwright with `page.keyboard`.

## 3b. Guiding the user (every app)
A good app points to the next logical action; the user should never wonder "what now?" or "why can't I?" (Norman: signifiers, feedback, constraints; Nielsen's heuristics).
1. **Highlight, don't jump.** Point to the next step without moving or opening anything by itself; the user decides. An automatic step is fine only when the user chose it (kept as a setting).
2. **One primary action per state.** At most one button carries the primary style, and it is the likely next step (e.g. Generate → Assess; Save while there are unsaved changes). A small pure `nextAction(state)` in `lib/` decides it and is unit tested.
3. **Status hint with its key** when there is a clear next step: "3 failing · Shift+F to step through". Muted, no pop-up.
4. **Empty states say what to do:** one line and one button, never a blank area ("Paste a snip (Ctrl+V)", "Add your first song (N)").
5. **Disabled means explained:** the tooltip says why and what unlocks it, or keep it enabled and answer with a toast naming the missing step.
6. **Every refusal or error names the way out** in one sentence; never only "Error" or "Invalid".
7. **Show where you are** in multi-step work (a quiet step strip: done ✓, current in accent); lock nothing that could work.
8. **Recognise, don't recall:** recent files, units next to numbers, current mode visible, shortcuts in tooltips and menus.
9. **Prevent before warning:** limits, pick lists, snapping; ask "are you sure?" only where undo cannot help.
Before building a screen, list its states (empty, editing, done, error, unsaved, read-only) with the primary action, hint and empty text for each; keep the list in the README under *States and next actions*.

## 3c. Symbols and clickable sketches (every app, learned 11/12/2026)
- **Greek letters and maths symbols never sit inside `text-transform: uppercase`**: it turns η into H, α into Α, σ into Σ.
  Wrap them in a span with `text-transform: none` (and a test that the heading text still contains them).
- **Clickable SVG sketches:** only transparent hit areas take clicks (`svg * { pointer-events: none }`, `.hit { pointer-events: all }`),
  otherwise a drawn line or label on top swallows the click. Each clickable part is `role="button" tabindex="0"` with a
  `<title>` saying what a click does; Enter and Space choose; hover (dashed outline) must look different from the chosen
  state (tint). Use one listener per sketch (event delegation), since the sketch is redrawn on every change.

## 4. Architecture: modular, no build step
Two flavours: **(A) hosted apps** (GitHub Pages, phone use) follow this section; **(B) offline work tools** (opened from disk on the work PC) follow section 4b.

For (A), use native browser ES modules so GitHub Pages can serve the files as-is (no Node, no bundler, upload and done).

```
index.html          page structure only; loads <script type="module" src="js/main.js">
css/style.css       the look (colour tokens on :root, light + dark)
js/main.js          starts the app, wires modules together; little logic of its own
js/state.js         the app's data model and the only place that changes it
js/storage.js       IndexedDB / localStorage, import/export, backups
js/ui/*.js          one file per screen or component (render + event handlers)
js/ui/shortcuts.js  all keyboard shortcuts in one table
js/lib/*.js         pure helpers with no DOM access (calculations, parsing, formatting)
vendor/             third-party libraries, self-hosted, with their LICENSE files
fonts/              self-hosted fonts + fonts.css + licences
tests/              Playwright scripts and test data (made-up data only)
README.md, CHANGELOG.md
```

Rules:
- **One job per module.** If a file grows past ~400–600 lines or does two different things, split it.
- **Clear boundaries:** modules talk through exported functions, not shared globals. UI modules never write to storage directly; they go through `state.js`.
- **Pure logic in `js/lib/`** (e.g. budget calculations, CSV parsing) so it can be tested without a browser page.
- Readable code: normal formatting, one statement per line, short comments explaining *why*. Prefer clarity over cleverness: Tõnis should be able to read it.
- Only reach for a bundler (e.g. Vite) if the app truly needs npm packages or gets very large; discuss first.

## 4b. Offline work tools (one HTML file, built from modules)
Context: company Windows PC, Chrome/Edge, no install rights, AutoHotkey and unsigned .exe tools blocked, project data must stay on the PC and never reach his Claude account. UI in **English** (international team).

**Why a build step here:** Chrome refuses ES `import` from a page opened as a local file (file://). So the source stays modular, but each file is a plain script that adds one part to a namespace (`window.STM`, `window.YP`), and a small `build.py` joins them in a fixed order into one HTML file.

Layout:
- `src/lib/*.js` pure logic, no DOM (`model.js` = file format, defaults, `normalize`, migrations; calc/solver/checks files)
- `src/state.js` the data and the only place that changes it; undo/redo
- `src/storage.js` browser working copy + .json file (File System Access API, download fallback)
- `src/example.js` made-up example data
- `src/ui/dom.js` (escaping, number parsing with decimal comma, toast), `src/ui/dialogs.js` (native `<dialog>`), `src/ui/shortcuts.js` (one key table), one file per screen
- `src/main.js` start-up, header, `APP_VERSION`; `src/style.css` (light/dark); `src/template.html` with `/*CSS*/` and `/*JS*/` placeholders
- `build.py`, `tests/unit.js` (Node), `tests/ui_test.py` (Playwright), `README.md`, `CHANGELOG.md`, `TODO.md`

`build.py` does, in order: run unit tests (no build if they fail); join files; **offline check** that fails on `fetch(`, `XMLHttpRequest`, `WebSocket`, `sendBeacon`, `EventSource`, `http://`, `https://`; refuse `</script` inside the JS; `node --check` the joined script; write `dist/<tool>-<version>.html` and print its size.

**House standard for look, saving and guiding the user:** every offline work tool, new or old, follows `docs/STANDARD.md` in `tusov-home/engineeringtools` (Gantt is the reference; shared code in `shared/`). **Read it there before touching a tool's look or saving. The details live only in that file and are deliberately not repeated here, so they cannot drift.** New tools start with all of it; when touching an older tool, add a missing part and update the status table in STANDARD.md. For a work tool outside that repo, copy the repo's `shared/` files and follow the same document.

Rules:
- Edit `src/`, never the built HTML.
- The page carries a Content-Security-Policy that blocks all connections; no external fonts or libraries.
- Saving: `Ctrl+S` picks a .json file the first time, then writes to the same file (autosave, silent reconnect or one-click Reopen); `Ctrl+Shift+S` save as, `Ctrl+O` open. A working copy also stays in the browser. Details in `docs/STANDARD.md`.
- Data file: `{ app, version, appVersion, savedAt, settings, ... }`. One `normalize` loader for every file; on a format change bump `DATA_VERSION` and add a migration. Never break old files.
- No real project data in chat, docs or repo: use built-in example data (Settings > Load example data).
- Engineering conventions: SI units in labels (m, kN, mm); accept decimal comma; `Enter` moves down in tables; national parameters editable, defaulting to EN recommended values; cite clauses and equation numbers in UI and README; list honestly what is "Not checked (yet)"; practice rules labelled as practice, not code.
- Unit tests use hand-checked numbers; add one for every logic change or bug fix.
- Shortcuts for these tools: single letters for tools (V select, N, M, T template, S, F fit, L labels), plain number keys 1-n for tabs or modes, `Esc` steps back (stop drawing > select tool > deselect).
- UI test pattern: laptop 1366x768 driven by keyboard and mouse, read state with `page.evaluate` on the namespace, no page errors, reload restores the working copy; phones 340/360/412 px with no horizontal overflow (`scrollWidth`) on every tab; screenshots to `tests/shots/` and look at them.
- README sections: Using it, What it calculates / Rules, Keyboard shortcuts, Rules for every change, Files table, Data file format, Privacy, Later ideas.

## 5. Privacy and safety defaults
- **No secrets and no personal data in the repository.** The GitHub Pages repo is public. Keys live in Apps Script or on the device.
- **Sensitive data (money, health…) stays on the device by default.** If it must sync (e.g. two people sharing a budget), discuss the options (Google Sheet via Apps Script, a Dropbox file, a small database service) and their privacy trade-offs before building.
- **Self-host fonts and libraries** (no Google Fonts or CDN calls for normal users), with licence files and a short credits line.
- **Any analytics or usage counting is opt-in** (ask Yes/No first; nothing sent before Yes) and anonymous.
- Add a short **Privacy** section in the app's settings: what stays local, what is sent where, how long it is kept, how to delete.
- Old server-side data gets **automatic cleanup** (state the retention).
- Use made-up test data, never real household or member data.

## 6. Phone apps: `mobile.md`
Every phone app follows **`mobile.md`** (next to this file): thumb zone and bottom bar, touch targets, quick entry and
number keyboards, undo instead of questions, Back closing sheets, offline/install/update, type and contrast, two-phone
sync, public-repo data rules, and the phone test set. The details live only there (they include the Part Coach
lessons: `storage.persist()`, iPhone's 7-day storage limit, backup file, long-press, update banner). When an app closes
a gap, update the status table at the end of `mobile.md`.

## 7. Versioning, testing, delivery
- Version scheme for all tools (chosen Nov 2026): `APP_VERSION` as **MAJOR.MINOR.PATCH**, digits only, no dates, each tool counting its own. Bump it with every delivered change and log it in CHANGELOG.md. (Older tools used date + letter; move them over on their next change.)
- Keep a **TODO.md** per tool with sections Next / To check / Ideas / Done. He sends ideas and fixes mid-work while testing: queue them there so nothing is lost between sessions.
- Test every change with Playwright (Chromium is pre-installed): an Android phone profile and a laptop viewport with keyboard use. Check the behaviour, take screenshots of layout changes and look at them, and check for page errors. Pure logic in `js/lib` gets small unit tests.
- Things only a real device can confirm (audio, microphone, lock screen, real Safari behaviour) are named honestly as "please check on your phone".
- Deliver only the changed files, and say exactly **which files changed and where they go** in the repository (e.g. "upload js/ui/month.js and index.html"). If new folders appear, zip them.
- Keep the README current: what the app is, how to use it, keyboard shortcuts, files and folders, privacy, credits.
- For tools in a repo, keep updates quick with a minimum of clicks: work in the repo, commit the changed source plus the new `dist/` file, and tell him which file to open.

## 7b. Code hygiene (global rule, every app)
Regularly check for **dead code, duplicate logic, unused components and unnecessary complexity**, and suggest cleanup.
- **When:** at the end of every larger change, whenever a file passes ~400 lines, and before each MINOR/MAJOR version bump.
- **What to look for:** functions, CSS classes, DOM ids and files nothing uses any more; the same logic in two places (move it to `lib/` or `shared/`); leftover flags, commented-out blocks and old migration paths that are no longer reachable; abstractions with one caller; settings nobody can change.
- **How:** search for each export and selector before calling it unused (`grep -rn`); for work tools, let `build.py` print a short list of unreferenced functions as a warning, never a build failure.
- **Suggest, don't silently delete:** list the findings in a short "Cleanup suggestions" block (file, what, why it is safe, estimated lines saved), then do the ones he agrees to. Pure removals with no behaviour change can go in the same delivery if tests stay green.
- Every cleanup keeps old data files loading, runs the full unit and UI tests, and is logged in CHANGELOG.md as "Cleanup".
- Ideas that are bigger than a quick tidy go into TODO.md under *Ideas*.

## 7c. Debugging and optimising: a feedback loop, not guesses (global rule, chosen 12/12/2026)
Learned on the Tekla macros, where nothing can run before Tõnis runs it. He gives as much feedback as needed; ask for
exactly what helps, then get sharp code out fast.
- **The code reports what it saw:** inputs, intermediate values, decisions taken, and how long each step took
  (`performance.now()`, a timestamp per step). Write it where Claude can read it: a log file in a connected folder,
  the feedback notes (`Ctrl+Alt+F`), a copyable diagnostics block, or the console in Playwright.
- **Read the results yourself** where a folder is connected; otherwise ask for exactly one thing: a run, a log, a
  screenshot, a recording or a sample file (made-up data where possible).
- **Measure before optimising:** time the steps, then speed up the slow one. Guesses about the slow part are often
  wrong (the Tekla drawing check took 28 s, estimated "a few seconds").
- **A failed fix gets more logging, not another guess:** add the values that would explain it and ask for one more run.
- **Reproduce first:** turn the report into a failing test or Playwright check where possible, then fix until it passes.
- **Close the loop:** record what the run confirmed (README *Tested on*, TODO *To check by hand*, the skill when it
  is a lasting fact), and remove temporary diagnostics once the question is answered (7b).

## 8. Teaching as we go (Tõnis wants to learn)
After each change, add a short **"What changed, and why"** (2–4 sentences, plain words):
- name the files touched and what each is responsible for;
- name one concept involved when it is new to him (e.g. "module", "event listener", "IndexedDB", "pure function", "CSS grid", "keydown event"), explained in one or two sentences;
- now and then, when a change is small and safe, offer him the chance to make it himself: point to the exact file and lines, explain what to change, and review his result.

Keep the main answer short and practical; the teaching note is a small addition, not a lecture.

## 9. Communication
- Use his terms (e.g. "moderator" in Part Coach). Be brief: what changed, how it was tested, what to check on his phone or laptop.
- Be honest about limits and legal grey areas (not legal or financial advice), and suggest the simpler option when two would work.