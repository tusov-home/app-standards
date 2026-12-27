# Code hygiene

Part of level 1, `how-i-build.md` (one folder up): read it when one of the moments under *When* comes. A § number means a section of `how-i-build.md`.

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
