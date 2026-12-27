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

**What to read when** (25/12/2026: every session read everything, about 70,000 characters of rules). This file in full, always; then:

| When | Read |
|---|---|
| Something on a screen changes (layout, buttons, words, keys, sketches) | `rules/screens.md` (§3, §3b, §3c, §3e) |
| A test is written or changed | `rules/testing.md` (part of §7) |
| Wrap-up | `rules/wrap-up.md` (§10) |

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
Behaviour, structure and a clean, light look (§3e) are shared; colours, fonts and mood are free.

## 1. Before building: ask, keep it simple
- **Read first, then ask** (learned 16/12/2026: a skill loads only itself). Before the first question or any code,
  read this file, the level 2 file (both with the parts their *What to read when* names for the task) and the app's `CLAUDE.md`, `README.md` and `TODO.md` in full; if an output is cut off, read the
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
- **Show it before you build it: picture, agree, then build** (Part Coach, 23/12/2026; STM, 26/12/2026: "without visuals it's incredibly
  difficult for me to grasp your thought process"). For how something works, or a choice between solutions: a simple sketch with real
  numbers and few words. For a wish that can mean two layouts: a rough version of each in a throwaway copy of the app, a screenshot
  of both, and he chooses by looking (he took the one that was not recommended). When he says "wait", stop building and find the
  solution together.
- Settle early: who uses it (one person or shared), where the data lives, what is sensitive.

## 1b. Who does the work: Opus plans and reviews, Sonnet builds (chosen Dec 2026)
Opus plans and reviews; a Sonnet sub-agent implements when that is worth it. Decide per task:
- **Does the effort level fit?** (27/12/2026; Anthropic's advice: start with Opus at medium, change the effort before the model.) He starts
  every chat with Opus at medium. After his first message, before building, ask in this order; the first yes wins:
  1. Can an error hide (a calculation, saved data, a Tekla model)? → high.
  2. Did one fix for the same fault already fail? → high.
  3. Can he check the result by eye (a text, a colour, spacing)? → low.

  All no: medium, and say nothing. Otherwise one line before starting, with the reason: "This changes a calculation: I suggest high
  effort." He changes it in the model menu; Claude cannot. Say it once; no answer or "go on": work at the level he has.
- **Opus does it directly:** changes in one or two files; debugging where finding the cause is the real work;
  engineering calculation logic that must be exactly right (solver, code checks, rebar rules); anything that can
  damage a Tekla model; moving one block of code (100–250 lines), where the test and the comparison are the real work
  (learned on Part Coach, 18/12/2026).
- **Hand to Sonnet:** a new feature or module across several files once the plan is clear; volume work (many tests,
  repetitive UI parts, repo-wide refactors, docs); long routine tasks that would fill the chat.
- **The brief carries everything:** the sub-agent starts from zero and sees no chat, so give it the goal, files,
  steps, rules to follow (this file, the L2 file, the app's CLAUDE.md) and the checks that prove it works.
- **Fresh eyes on the plan, before the build** (from Google's elephant-goldfish-model, 27/12/2026): for work that goes to Sonnet
  and for high stakes, a reviewer sub-agent that never saw the chat reads the brief and the code, and changes nothing. First it says in its own
  words what will be built and how the app works today: if that is wrong, the brief is unclear. Then it lists every decision the
  brief leaves to the builder, and what already exists in the code. Opus repairs the brief; a choice that is Tõnis's goes to him.
  One round, no report file. Small, clear changes skip it.
- **Review before delivery:** read the diff, run the tests again, fix or send back. Opus owns the result.
- **Fresh eyes for high stakes** (from ECC's santa-method, 20/12/2026): engineering calculation logic and anything
  that changes a Tekla model also get a reviewer sub-agent that never saw the plan. It gets only the rubric (the L2
  rules, e.g. STANDARD.md §0 or the Tekla safety list), the diff and the tests, and reports findings; Opus decides.
  One reviewer is enough. If the fixes change the calculation or the model edits again, the same reviewer looks once more
  at the fixes (learned on STM, 23/12/2026: the second look found two more faults).
- **Every finding brings its evidence** (from elephant-goldfish-model, 27/12/2026), from any reviewer: the file and line, what goes wrong for whom
  (§1, a fault somebody can meet), and **Blocker** (don't build or deliver), **Major** (fix now) or **Nit** (only if cheap). No
  evidence: "not confirmed", and Opus checks it before acting on it.
- Say it in one line when handing over ("Handing the build to Sonnet"). Tõnis can override either way.

## 2. His devices
- **Phone: Android** (Chrome). **Laptop: Windows** (Chrome or Edge). For longer development and editing sessions he
  works on the laptop and uses keyboard shortcuts a lot. **Work PC:** project data never leaves it; what
  it allows is in `STANDARD.md` §0 (a private repo).
- Design and test for both: Android phone first for everyday use, Windows laptop with keyboard for heavier work.
  Other users (choir members, family) may have iPhones; `mobile.md` has the iPhone notes.
- When giving him instructions for his own computer, assume Windows (File Explorer, PowerShell, `Ctrl` keys,
  Windows paths).

## 3. Keyboard shortcuts in every app → `rules/screens.md`
Every app gets keyboard shortcuts for its frequent actions, never while the user is typing, shown in tooltips and with `?`.

## 3b. Guiding the user → `rules/screens.md`
The app points to the next step, one primary button per state; every refusal names the way out; buttons say verb + object.

## 3c. Symbols and clickable sketches → `rules/screens.md`

## 3d. Less is more, and a better way replaces the old one (every app, lifted from the work tools 13/12/2026)
- **Less is more:** short labels, plain words, no decorative noise (he removed ☐ boxes and ▲▼ arrows from Gantt).
- **Structure carries information:** borders, dividers, numbering and small labels appear only when they tell the
  user something; numbers (1, 2, 3) only for a real sequence.
- **Things stay where the user put them:** no automatic view changes, zooms or jumps while he is drawing or editing.
- **The button that starts a mode also ends it, in the same place** (Part Coach, 23/12/2026: Notes turns into Done, Time lyrics
  into Stop, as Play turns into Pause). No second button elsewhere to look for, and its neighbours do not move.
- **No secret gestures:** every double-click, drag, long-press or modifier key is named in a tooltip and in Help.
- **A better way replaces the old one** (27/12/2026, his choice; before, the old way always stayed as a setting): when a comparison or
  his own try shows that the new way is better, the old one goes, with its setting and its code. Not clearly better, or a matter of
  taste: ask him, with a setting for the old way as one option. Old files keep opening. A check that makes data or a model *invalid*
  is always one strict rule with no setting: an error that says how to correct it.
- **Renamed or moved something? Search every text for the old name before delivery** (22/12/2026): Help, handbook,
  hints, tooltips, error messages, reports, README and guides. A text that names a place that no longer exists sends
  the user the wrong way, and tests do not see it. Old changelog entries keep the old name.

## 3e. Clean and light → `rules/screens.md`
Space and words first; no ready-made decoration: no coloured left stripe on a chosen row or card, no frame around every button, no box in a box.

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
- **"Could not read" never looks like "empty", and a failed save never like "saved"** (learned on Part Coach, 26/12/2026: after a
  read error a share file with 1 of 3 songs said "Saved"). A reader that fails gives an error, not an empty list; a save tells its
  caller whether it worked, and only then comes the "Saved", "Sent" or "Loaded". **And the caller uses that answer** (Budgeting,
  26/12/2026: the storage said "not saved", nobody listened, and changes were gone after a restart).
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
- **Writing or changing a test?** Read `rules/testing.md` first: how a test can lie (waits, flags instead of the screen, a click
  no finger can do), stand-ins, hangs. Each rule there comes from a fault that a green test had missed.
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
- **Say what you work on before you build** (STM, 27/12/2026: two sessions changed the same checks and both took 1.147.0; bringing them
  together cost a full round of tests): fetch, then push one line to the top of *Next* in the app's `TODO.md`:
  `In work (27/12 13:05): strut widths in Generate`. A line of another session about the same part: tell him before you start. The line goes
  with the delivery; one older than a day is left over: ask him.
- **Another session may push at the same time** (learned 22/12/2026): `git fetch` before the commit. A refused push: read
  what came in, put your work on top (`git rebase`), test again, push. Never force.
  **Choose the version number last** (STM, 26/12/2026: the same number was taken twice): fetch, take in what is new, then number, full
  test, fetch once more, commit and push at once. Something new came in during the test: next free number, test again.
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
- **Do the texts still match the app?** (drift check, from Google's elephant-goldfish-model, 27/12/2026) At every 10th MINOR version
  (1.140, 1.150), before each MAJOR, and before someone new gets the app (not every MINOR: STM is already at 1.136), a fresh
  sub-agent compares the README, the Help and the app's row in its platform's status with the code. It lists only the
  differences, each with the line in the text and the line in the code. Tõnis chooses per difference: correct the text, change
  the code, or accept it and write down why.
- **Moving code** (learned on Part Coach, 17/12/2026): first a test that describes today's behaviour and passes on the
  old code, then move without changing anything, then compare the results. Bugs found on the way are fixed and logged separately.
  An odd behaviour that is not clearly a bug (a question for Tõnis): the test records it as it is, and it goes to TODO
  *Ideas*, not changed in the move (18/12/2026).
  Code that calculates or edits: run many random steps (a fixed seed) through the old and the new code; the results must be equal.
  Compare old with old first: if that differs (a real clock, loading), repair the comparison before judging the new code.
- **Check by machine** for names used but not defined (easy to miss when code moves) and for code swallowed by a `//`
  comment: two Part Coach checks never ran because of that. The shared linter `tests/lint.py` (app-standards README, *Lint*) finds
  both, and hidden errors, unused names, storage outside its module and files over 600 lines. Old findings are recorded, new ones fail.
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

## 10. Wrap-up → `rules/wrap-up.md`
When he says "wrap up" or runs `/wrap-up`, or at the end of a session that passed about 90 minutes: read that file and follow it.
