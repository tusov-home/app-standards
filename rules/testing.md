# Tests that tell the truth

Part of level 1, `how-i-build.md` (one folder up): read it when a test is written or changed. What to test and when: `how-i-build.md` §7.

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
- **A control that is moved or changed is checked in every mode of the app** (Part Coach, 21/12/2026: a pop-up worked in all three
  tabs, but a style rule hid it while a take was open). List the modes first (*States and next actions* in the README or its `docs/UI.md`, §3b).
- **A comparison of old and new code proves itself with a planted fault** (learned on STM, 25/12/2026): after moving or rewriting code,
  change one number in the new code on purpose. The comparison must find it; if not, it compares too little, or the old with the old.
- **A test for a fix fails on the old code first** (learned on Part Coach, 26/12/2026: two new tests passed there too; one tapped beside
  the graph, one broke the wrong step). Run it on a copy with the old code: only a red one there proves the green one here.
- **An old test turns red after a fix? First look at the screen: who is right?** (learned on Budgeting, 26/12/2026: a test expected
  "Copied" in a browser that was not allowed to copy, so it protected the bug.) Change the test only when the app is right, and
  let it check the real result (what is on the clipboard), not the message.
- **A new browser test runs five times before the first push** (learned on STM, 30/12/2026): it was green once here and red on GitHub, because a second message
  covered the first. Five short runs cost less than one round on GitHub.
- **Before a push, search the tests for the words and names you changed** (`grep -rn "Copied" tests`) and run those too (Budgeting,
  26/12/2026: one missed test cost an extra round of 5 minutes on GitHub).
- **Find the cause before loosening a limit** (learned on STM, 27/12/2026): a test was red on GitHub by 1.3·10⁻⁷ against 10⁻⁷. The cause was
  found first (another Node version, and the search keeps its best step), then the test got the app's own limit, 10⁻⁶. A test is
  never stricter than what the app promises, and never looser without a reason written down.
