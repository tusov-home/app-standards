# Screens: keys, guiding the user, sketches

Part of level 1, `how-i-build.md` (one folder up): read it when something on a screen changes. "how-i-build §3b" means the section here.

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
