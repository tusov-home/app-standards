# Debugging and optimising

Part of level 1, `how-i-build.md` (one folder up): read it when something is broken, slow, or a test fails only sometimes. A § number means a section of `how-i-build.md`.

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
