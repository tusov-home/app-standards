# Tests of a phone app

Part of the phone standard, `mobile.md` (one folder up): read it when a test is written or changed, or a page, dialog or sheet is added. A § number without a file name means a section of
`mobile.md`; its heading there says which file holds it.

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
