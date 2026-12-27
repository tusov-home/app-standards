# Feedback, undo, errors, Back and guiding

Part of the phone standard, `mobile.md` (one folder up): read it when a toast, question, error, save, form, dialog, sheet, page address, notice or next step changes. A § number without a file name means a section of
`mobile.md`; its heading there says which file holds it.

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
