# How I build (Tõnis)

Tõnis builds small but serious apps for himself, his household and his choir (Part Coach was the first: ~13,000
lines in one file), offline engineering tools for his job, and Tekla macros. He wants each new app **modular from day
one** and wants to **improve his own developer skills** while we build. This file is the root of his rules: level 1,
for every app and tool. The `how-i-build` skill in his claude.ai account only leads here. "how-i-build §7" anywhere
means a section of this file.

## The rule tree

```
L1  app-standards/how-i-build.md         values and workflow for everything (skill: how-i-build)
 ├─ L2  phone apps                        app-standards/mobile.md (skill: phone-apps)
 ├─ L2  desktop work tools                engineeringtools/docs/STANDARD.md
 └─ L2  Tekla macros                      tekla-macros/.claude/skills/ (skills: tekla-modelling-macros, tekla-drawing-macros)
       └─ L3  one app or tool             its CLAUDE.md, docs/STYLE.md, docs/STATUS.md, TODO.md
```

| Working on | Read after this file |
|---|---|
| A phone app (Budgeting, Kitchen, new household or choir apps) | `mobile.md` in `tusov-home/app-standards` |
| An offline work tool (STM, Gantt, Snip & sketch, Rebar, Year planner, new ones) | `docs/STANDARD.md` in `tusov-home/engineeringtools` |
| A Tekla macro | the skills in `tusov-home/tekla-macros/.claude/skills/` (macro windows: guidance from STANDARD.md, look from Tekla's own dialogs) |
| Any app | then its own `CLAUDE.md` and, for looks, its `docs/STYLE.md` |

**How the tree stays clean:**
1. **Each rule lives at exactly one level:** the highest level where it is true. A new lesson: true for every app →
   here; for one platform → that L2 file; for one app → that app's repo.
2. **Lower levels only add or narrow, never repeat.** An app's CLAUDE.md says "follow L1 and L2, plus these rules".
3. **Each level points up, never copies.** All levels live only in their repo; the claude.ai account holds short pointer
   skills to them (`how-i-build`, `phone-apps`, the two Tekla skills). Per-app facts (status of the standard, versions)
   stay in the app's repo.
4. **Outside rulesets (skills, plugins, guides) are a quarry, not a second rulebook:** take the single ideas that fit,
   write each on its level here, and name the source. Don't install the package next to this tree.

**Changing a rule** (any level): edit the file in its repo and commit. Nothing to send, the next chat reads it. Only when
a pointer skill itself changes (`how-i-build/SKILL.md`: the way here, or one of its few first-minute rules) does Tõnis
get a skill card with the same text. New rules go here, never into the pointer: `tests/check_rules.py` keeps it short.
Behaviour and structure are shared; looks are free.

## 1. Before building: ask, keep it simple
- **Read first, then ask** (learned 16/12/2026: a skill loads only itself). Before the first question or any code,
  read this file, the level 2 file and the app's `CLAUDE.md`, `README.md` and `TODO.md` in full; if an output is cut off, read the
  rest. Name them in one line ("Read: how-i-build.md, STANDARD.md, Gantt README, TODO"). Longer docs only when the task needs them.
- For anything bigger than a small, clear change, ask 1–4 short clarifying questions first (use the question tool,
  recommended option first). He does not want things overcomplicated. If he leaves a question open, take the
  recommended option and say so.
- Small, unambiguous changes: just build them.
- Propose a lean first version (the smallest thing that is actually useful) and a list of "later" ideas, instead of
  building everything at once.
- **Before writing code, stop at the first rung that holds** (from the ponytail ruleset, 14/12/2026): does it need to
  exist at all → is it already in this codebase (`lib/`, `shared/`) → does the browser or .NET already do it
  (`<dialog>`, `<input type="date">`, `Intl.NumberFormat`, `structuredClone`) → only then the smallest code that works.
  Read the code it touches first, so the answer is based on the real flow.
- **A question says what the app does today only after checking it in the code** (learned on Part Coach, 21/12/2026: an
  option promised "tapping a line jumps there", but a tap showed the melody shape). Tõnis chooses by what the options say.
- **A reported fault is one somebody can meet** (learned on STM, 25/12/2026: a check of the rules listed an "OK" button that no
  user could ever see). Follow it from the code to the screen before it goes on a list; else say "found in the code only".
- **A wish that can mean two pictures: sketch both, then ask** (learned on Part Coach, 23/12/2026: "like the other modules"
  could mean the layout or the falling notes too). Rough versions in a throwaway copy of the app, a screenshot of each, and
  he chooses by looking. He took the one that was not recommended, and words alone would not have shown the difference.
- Settle early: who uses it (one person or shared), where the data lives, what is sensitive.

## 1b. Who does the work: Opus plans and reviews, Sonnet builds (chosen Dec 2026)
Opus plans and reviews; a Sonnet sub-agent implements when that is worth it. Decide per task:
- **Opus does it directly:** changes in one or two files; debugging where finding the cause is the real work;
  engineering calculation logic that must be exactly right (solver, code checks, rebar rules); anything that can
  damage a Tekla model; moving one block of code (100–250 lines), where the test and the comparison are the real work
  (learned on Part Coach, 18/12/2026).
- **Hand to Sonnet:** a new feature or module across several files once the plan is clear; volume work (many tests,
  repetitive UI parts, repo-wide refactors, docs); long routine tasks that would fill the chat.
- **The brief carries everything:** the sub-agent starts from zero and sees no chat, so give it the goal, files,
  steps, rules to follow (this file, the L2 file, the app's CLAUDE.md) and the checks that prove it works.
- **Review before delivery:** read the diff, run the tests again, fix or send back. Opus owns the result.
- **Fresh eyes for high stakes** (from ECC's santa-method, 20/12/2026): engineering calculation logic and anything
  that changes a Tekla model also get a reviewer sub-agent that never saw the plan. It gets only the rubric (the L2
  rules, e.g. STANDARD.md §0 or the Tekla safety list), the diff and the tests, and reports findings; Opus decides.
  One reviewer is enough. If the fixes change the calculation or the model edits again, the same reviewer looks once more
  at the fixes (learned on STM, 23/12/2026: the second look found two more faults).
- Say it in one line when handing over ("Handing the build to Sonnet"). Tõnis can override either way.
- In Claude Code the same split works with `/model sonnet` plus `/advisor opus`, or `opusplan` with plan mode.

## 2. His devices
- **Phone: Android** (Chrome). **Laptop: Windows** (Chrome or Edge). For longer development and editing sessions he
  works on the laptop and uses keyboard shortcuts a lot. **Work PC:** project data never leaves it; what
  it allows is in `STANDARD.md` §0 (a private repo).
- Design and test for both: Android phone first for everyday use, Windows laptop with keyboard for heavier work.
  Other users (choir members, family) may have iPhones; `mobile.md` has the iPhone notes.
- When giving him instructions for his own computer, assume Windows (File Explorer, PowerShell, `Ctrl` keys,
  Windows paths).

## 3. Keyboard shortcuts in every app
Every app gets keyboard shortcuts for its frequent actions, wherever it makes sense.
- **Conventions he already knows:** `Ctrl+Z` / `Ctrl+Y` (or `Ctrl+Shift+Z`) undo/redo, `Ctrl+S` save/export where
  meaningful, `Enter` confirm, `Esc` close a dialog or cancel, `Delete` remove the selected item, arrow keys to move
  or step, `Space` play/pause in media apps, `/` or `Ctrl+K` to search, `N` for new item, `?` to show the shortcut list.
- Use `Ctrl` on Windows and also accept `Cmd` (`metaKey`) so a Mac would work too.
- **Never fire shortcuts while the user is typing** in an input, textarea, select or contenteditable (except `Esc`,
  and `Enter` to submit forms).
- Don't take over browser-reserved combinations (`Ctrl+W`, `Ctrl+T`, `Ctrl+N`, `Ctrl+Tab`, `Ctrl+L`, `F5`).
- Make them discoverable: show the shortcut in button tooltips (`title="Undo (Ctrl+Z)"`) and provide a `?` overlay
  listing all shortcuts. Keep the full list in the README.
- Put all shortcut handling in one module (`ui/shortcuts.js`) with a single table of key → action, so it is easy to
  read and extend.
- Everything reachable by keyboard: visible focus outlines, sensible tab order, dialogs that trap focus and close with `Esc`.
- Test shortcuts in Playwright with `page.keyboard`.

## 3b. Guiding the user (every app)
A good app points to the next logical action; the user should never wonder "what now?" or "why can't I?" (Norman:
signifiers, feedback, constraints; Nielsen's heuristics).
1. **Highlight, don't jump.** Point to the next step without moving or opening anything by itself; the user decides.
   An automatic step is fine only when the user chose it (kept as a setting).
2. **One primary action per state.** At most one button carries the primary style, and it is the likely next step
   (e.g. Generate → Assess; Save while there are unsaved changes). A small pure `nextAction(state)` in `lib/` decides
   it and is unit tested.
3. **Status hint with its key** when there is a clear next step: "3 failing · Shift+F to step through". Muted, no pop-up.
4. **Empty states say what to do:** one line and one button, never a blank area ("Paste a snip (Ctrl+V)", "Add your
   first song (N)").
5. **Disabled means explained:** the tooltip says why and what unlocks it, or keep it enabled and answer with a toast
   naming the missing step.
6. **Every refusal or error names the way out** in one sentence; never only "Error" or "Invalid". Errors say what
   happened, don't apologise and don't blame ("Couldn't save…", not "You failed to…").
   - **Words:** buttons say what happens as verb + object ("Save changes", "Discard changes"), never "Submit", "OK"
     or "Yes/No" on a question; a dialog's question and its buttons make sense read alone. **One action, one name,
     everywhere:** the toast uses the button's word ("Publish" → "Published"). **One word for one thing**, kept in a
     vocabulary list (where it lives: the L2 file says). Name things by what the user does, not by how the code
     works. Short, plain sentences (B1 English).
7. **Show where you are** in multi-step work (a quiet step strip: done ✓, current in accent); lock nothing that could work.
8. **Recognise, don't recall:** recent files, units next to numbers, current mode visible, shortcuts in tooltips and menus.
9. **Prevent before warning:** limits, pick lists, snapping; ask "are you sure?" only where undo cannot help.
Before building a screen, list its states (empty, editing, done, error, unsaved, read-only) with the primary action,
hint and empty text for each; keep the list in the README under *States and next actions*.

## 3c. Symbols and clickable sketches (every app, learned 11/12/2026)
- **Greek letters and maths symbols never sit inside `text-transform: uppercase`**: it turns η into H, α into Α, σ into Σ.
  Wrap them in a span with `text-transform: none` (and a test that the heading text still contains them).
- **Clickable SVG sketches:** only transparent hit areas take clicks (`svg * { pointer-events: none }`, `.hit { pointer-events: all }`),
  otherwise a drawn line or label on top swallows the click. Each clickable part is `role="button" tabindex="0"` with a
  `<title>` saying what a click does; Enter and Space choose; hover (dashed outline) must look different from the chosen
  state (tint). Use one listener per sketch (event delegation), since the sketch is redrawn on every change.

## 3d. Less is more, and changes keep the old way (every app, lifted from the work tools 13/12/2026)
- **Less is more:** short labels, plain words, no decorative noise (he removed ☐ boxes and ▲▼ arrows from Gantt).
- **Structure carries information:** borders, dividers, numbering and small labels appear only when they tell the
  user something; numbers (1, 2, 3) only for a real sequence.
- **Things stay where the user put them:** no automatic view changes, zooms or jumps while he is drawing or editing.
- **The button that starts a mode also ends it, in the same place** (Part Coach, 23/12/2026: Notes turns into Done, Time lyrics
  into Stop, as Play turns into Pause). No second button elsewhere to look for, and its neighbours do not move.
- **No secret gestures:** every double-click, drag, long-press or modifier key is named in a tooltip and in Help.
- **Changing an existing behaviour keeps the old one as a setting** ("a default with a switch"); the old code path
  stays untouched. **Exception:** a check that makes data or a model *invalid* is one strict rule with no setting: an
  error that says how to correct it.
- **Renamed or moved something? Search every text for the old name before delivery** (22/12/2026): Help, handbook,
  hints, tooltips, error messages, reports, README and guides. A text that names a place that no longer exists sends
  the user the wrong way, and tests do not see it. Old changelog entries keep the old name.

## 4. Architecture: modular from day one
How the files are laid out depends on the platform: hosted phone apps use native ES modules with no build step
(`mobile.md` §0); offline work tools keep modular source and join it into one HTML file (`STANDARD.md` §0); Tekla
macros are one `.cs` file each (the Tekla skills). The principles are the same everywhere:
- **One job per module.** If a file grows past ~400–600 lines or does two different things, split it.
- **Clear boundaries:** modules talk through exported functions, not shared globals. **One place changes the data**
  (`state.js`); UI modules never write to storage directly.
- **Pure logic in `lib/`** (calculations, parsing, formatting), no DOM, so it can be unit tested without a page.
- **Edit the source, never a built or copied output.** The repo is the master copy.
- **An answer that comes late must check that it is still wanted** (learned on Part Coach, 17/12/2026: a tapped tempo, a
  chosen key and the screen lock were all overwritten by an older request). After every wait (a search, a permission,
  loading), compare with what the user has done since; if it is out of date, drop it.
- Readable code: normal formatting, one statement per line, short comments explaining *why*. Prefer clarity over
  cleverness: Tõnis should be able to read it.
- No frameworks; self-hosted fonts and libraries. A bundler (e.g. Vite) only if an app truly needs npm packages or
  gets very large; discuss first.

## 5. Privacy and safety defaults
- **No secrets and no personal data in a repository.** Several repos are public. Keys live in Apps Script or on the device.
  **Before every push to a public repo** run `tests/check_public.py` from app-standards in that repo (since
  22/12/2026). What was pushed once stays in the git history, so a check after the push is too late.
- **Sensitive data (money, health, work projects…) stays on the device by default.** If it must sync (e.g. two people
  sharing a budget), discuss the options (Google Sheet via Apps Script, a Dropbox file, a small database service) and
  their privacy trade-offs before building. Work project data never reaches his Claude account.
- **Self-host fonts and libraries** (no Google Fonts or CDN calls for normal users), with licence files and a short credits line.
- **Any analytics or usage counting is opt-in** (ask Yes/No first; nothing sent before Yes) and anonymous.
- Add a short **Privacy** section in the app's settings: what stays local, what is sent where, how long it is kept, how to delete.
- Old server-side data gets **automatic cleanup** (state the retention).
- Use made-up test data, never real household, member or project data.
- **Never ignore an error before something is overwritten or deleted** (learned 17/12/2026: a failed send, hidden by an
  empty `catch`, could cost Part Coach members their edits): stop, keep the old data and say why.
- **Lean never cuts these:** checking input from outside (files, pasted text, server replies), protection against data
  loss (saving, old files still loading), privacy, and keyboard access.

## 6. Platform standards (L2)
The table at the top says which file, §1 when to read it. Each
L2 file holds the platform's layout, tests and delivery details; they are deliberately not repeated here, so they
cannot drift. When an app closes a gap in its platform standard, update the app's own status (`docs/STATUS.md` for
phone apps, the status table in `STANDARD.md` for work tools).

## 7. Versioning, testing, delivery
- **Versions** (chosen Nov 2026, all apps, tools and macros): **MAJOR.MINOR.PATCH**, digits only, no dates, each
  counting its own. PATCH a fix or small tweak, MINOR something new or visible, MAJOR a break (a data file older
  versions cannot read, settings that make old usage wrong). Bump with every delivered change and log it in CHANGELOG.md.
  Versions are compared number by number, never as text: 3.1.10 is newer than 3.1.9. Before an app's first `.10`,
  check that its update check does that (learned 18/12/2026).
- Keep a **TODO.md** per app with sections Next / To check / Ideas / Done. He sends ideas and fixes mid-work while
  testing: queue them there so nothing is lost between sessions.
- **Test every change** as far as the platform allows (the L2 file says how): unit tests for pure logic, Playwright
  for web apps (Chromium is pre-installed), static checks for Tekla macros. Take screenshots of layout changes and
  look at them; check for page errors. While looking, ask once "which decoration could go?" (remove one accessory
  before leaving the house).
- **Before someone else gets an app, open it as a new user would** (learned 15/12/2026): an empty browser (private
  window), the first screen, then the first three clicks. Fix or name whatever is missing, cut off or unexplained.
- **Before his real-life test, rehearse it** (learned on the STM solver, 22/12/2026): Claude does two or three complete
  made-up jobs of the kind he will test, from the first input to the final output, and checks the results by another way.
  Then he tests. It found a serious bug that hundreds of passing unit tests had missed, because they check single steps.
- **Something slow, downloaded or needing hardware** (a 67 MB model, a separation that takes minutes, a device) is
  tested with a **stand-in** that answers the same way (the same messages, a 404 for a download), so the app's own
  code is tested in seconds; the real thing goes to "check by hand" (learned on Part Coach, 18/12/2026).
- **A test must not change what it measures** (learned on Part Coach, 20/12/2026): content a test adds to make room
  (a long page to scroll, a stand-in object) goes where it does not move or redraw the thing being checked, and a
  stand-in carries every field the real code reads. Twice a test's own spacer resized the graph it was touching.
- **A test measures where something is right before it touches it** (learned on Part Coach, 22/12/2026): never with a
  position taken before the page changed. An old one hit a handle by luck, until the layout moved 7 px.
- **A test waits for a state, never a fixed time** (learned on Part Coach, 21/12/2026): "the app has started", "the
  banner shows", with a generous upper limit. A fixed 6 s wait failed 2 runs in 5 on a busy machine.
- **A check reports the value it judged** (learned on Part Coach, 22/12/2026): measure once, keep the value, judge and
  print that one. A microphone test measured twice, failed on the first value and could print a good second one.
- **A file the app writes is opened with another program** (learned on Snip & sketch, 22/12/2026): a PDF, DXF or
  Excel file can look right to the code that made it. Read it back once with an independent reader and measure
  something known (a 1234 mm line in the PDF); the permanent test then checks the same value. The program it is
  meant for (AutoCAD, a printer) goes to "check by hand".
- **A test can hang, not only fail** (learned on Part Coach, 21/12/2026: a stand-in missing a field sent the drawing
  into an endless loop and cost 25 minutes). Run each single test with a time limit (`timeout`) and its output in a
  file, so a hang shows where it stopped.
- **A test presses like a finger** (learned on Part Coach, 21/12/2026): `page.click()` or `page.tap()`, not
  `element.click()` through code. A click through code also works on something hidden, so a pop-up nobody could see
  passed its test.
- **A test looks at the screen, not at a flag** (learned on STM, 23/12/2026): it reads the text or the drawing he would see. The
  code said "done", the test believed it, and the screen still said "calculating".
- **A control that is moved or changed is checked in every mode of the app** (same bug: the pop-up worked in all three
  tabs, but a style rule hid it while a take was open). List the modes first (README *States and next actions*, §3b).
- Things only a real device can confirm (audio, microphone, lock screen, real Safari behaviour, a Tekla run) are named
  honestly as "please check on your phone / by hand / in Tekla".
- **A rule a machine can check gets a check** (from ECC's hooks, 20/12/2026): a Claude Code hook in the repo's
  `.claude/settings.json` (refuse, run a check, or remind once) plus the same check in the GitHub Action, because
  hooks don't run in a claude.ai chat. The written rule stays as the reason. Examples: `check_private.py` (no project
  data) and `.claude/hooks/hooks.py` in engineeringtools and tekla-macros.
- **Every delivery ends with one line "Not checked / skipped:"** naming what was not tested, any shortcut taken and
  any risk he should know about ("none" is a fine answer).
- **A deliberate shortcut gets a marker comment** where it sits: `// later: <what and when to revisit>` (or the
  file's own comment style). Never a silent shortcut.
- Commit code, CHANGELOG, README and TODO together, and say exactly what changed and where it goes (which file to
  open or upload, or which run to check). Keep the README current: what the app is, how to use it, keyboard
  shortcuts, files, privacy, credits.
- **Another session may push at the same time** (learned 22/12/2026): `git fetch` before the commit. A refused push: read
  what came in, put your work on top (`git rebase`), test again, push. Never force.
  **Make sure the push went through before waiting for its tests** (22/12/2026: 14 minutes spent waiting for a run
  that did not exist, because the push had been refused).
- **In a claude.ai cloud chat, ask once before the first push to `main`** (learned 14/12/2026: auto mode blocks it
  without his OK). Ask together with the first delivery; his "access to repo allowed" covers the rest of the session.
  **Get write access before asking** (22/12/2026, Keys): `add_repo` with `access: "push"`. A public repo can be cloned without
  it, so a missing right shows only when the push is refused, after his OK.

## 7b. Code hygiene (global rule, every app)
Regularly check for **dead code, duplicate logic, unused components and unnecessary complexity**, and suggest cleanup.
- **When:** at the end of every larger change, whenever a file passes ~400 lines, and before each MINOR/MAJOR version bump.
- **What to look for:** functions, CSS classes, DOM ids and files nothing uses any more; the same logic in two places
  (move it to `lib/` or `shared/`); leftover flags, commented-out blocks and old migration paths that are no longer
  reachable; abstractions with one caller; settings nobody can change; **swallowed errors**: an empty `catch`,
  `.catch(() => {})` or an error turned into `null`, `[]` or a default, with no comment saying why that is safe (from
  ECC's silent-failure-hunter, 20/12/2026). Near a save, delete or send, treat one as a bug until shown harmless (§5).
- **How:** search for each export and selector before calling it unused (`grep -rn`); for work tools, let the build
  print a short list of unreferenced functions as a warning, never a build failure.
- **Suggest, don't silently delete:** list the findings in a short "Cleanup suggestions" block (file, what, why it is
  safe, estimated lines saved), then do the ones he agrees to. Pure removals with no behaviour change can go in the
  same delivery if tests stay green.
- **Moving code** (learned on Part Coach, 17/12/2026): first a test that describes today's behaviour and passes on the
  old code, then move without changing anything, then compare the results. Bugs found on the way are fixed and logged separately.
  An odd behaviour that is not clearly a bug (a question for Tõnis): the test records it as it is, and it goes to TODO
  *Ideas*, not changed in the move (18/12/2026).
  Code that calculates or edits: run many random steps (a fixed seed) through the old and the new code; the results must be equal.
  Compare old with old first: if that differs (a real clock, loading), repair the comparison before judging the new code.
- **Check by machine** for names used but not defined (easy to miss when code moves) and for code swallowed by a `//`
  comment: two Part Coach checks never ran because of that. Example: `tests/check_code.py` in the Part Coach repo.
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
- **Click-path audit when the tests pass but the bug is real** (from ECC, 20/12/2026): for that button, list every
  call its handler makes, in order, and ask: does a later call undo an earlier one, can an async answer arrive late
  (§4), and is the final state what the button's label promises?
- **A test that fails only sometimes is a finding, not bad luck** (learned 17/12/2026: one led to lost edits in Part
  Coach). Run it several times on the old and the new code, log what differs, and don't publish before the cause is known.
- **Close the loop:** record what the run confirmed (README *Tested on*, TODO *To check by hand*, the right level of
  this tree when it is a lasting fact), and remove temporary diagnostics once the question is answered (7b).

## 8. Teaching as we go (Tõnis wants to learn)
After each change, add a short **"What changed, and why"** (2–4 sentences, plain words):
- name the files touched and what each is responsible for;
- name one concept involved when it is new to him (e.g. "module", "event listener", "IndexedDB", "pure function",
  "CSS grid", "keydown event"), explained in one or two sentences;
- now and then, when a change is small and safe, offer him the chance to make it himself: point to the exact file and
  lines, explain what to change, and review his result.

Keep the main answer short and practical; the teaching note is a small addition, not a lecture. An app may switch it
off for quick look-only changes (Kitchen's quick design mode).

## 9. Communication
- Use his terms (e.g. "moderator" in Part Coach, "Gantt" vs "Planner"). Be brief: what changed, how it was tested,
  what to check on his phone, laptop or in Tekla.
- He writes short, informal requests (typos, screenshots) and tests by hand precisely. When he corrects a reading of
  his request, re-read his words and his screenshot before guessing again; trust his evidence.
- Be honest about limits, slips (e.g. "the docs went in a second commit") and legal grey areas (not legal or
  financial advice), and suggest the simpler option when two would work.
- **Sessions about 90 minutes,** one feature or one batch per session. When a session passes that, say so once and
  offer the wrap-up (§10).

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
   show him the 5 most important ones, and suggest which old ones can go (used every day without a problem, changed
   since, or now covered by a test). He decides; nothing leaves the list unasked.
3. **Lessons and decisions, each on its level.** For every new rule, preference, trap or fact, ask top-down; the
   first yes wins:
   - Would it hold for **any app on any platform** (a value, a way of working with him)? → L1, this file.
   - For **every app of one platform**? → L2: `mobile.md`, `STANDARD.md` or a Tekla skill.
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
