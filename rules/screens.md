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
   **The app shows where, the user places** (learned on STM, 27/12/2026): it marks the spot, says why and offers a button; it never
   puts an object in his work by itself. Bars that appeared "randomly" only confused, and could not even be clicked.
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
7. **Show where you are** in multi-step work (a quiet step strip: done ✓, current in full ink, §3e); every step can always be opened.
   **A sign-off that can be skipped decides nothing** (learned on STM, 27/12/2026: *Accept the model* was saved, but nothing depended
   on it). Make it a real gate, or leave it out.
   A step may change only its own objects (his choice, STM 1.136); a refused change says which step does it.
8. **Recognise, don't recall:** recent files, units next to numbers, current mode visible, shortcuts in tooltips and menus.
9. **Prevent before warning:** limits, pick lists, snapping; ask "are you sure?" only where undo cannot help.
Before building a screen, list its states (empty, editing, done, error, unsaved, read-only) with the primary action,
hint and empty text for each; keep the list under *States and next actions* in the README, or in the part its → names (`docs/UI.md`).

## 3c. Symbols and clickable sketches (every app, learned 11/12/2026)
- **Greek letters and maths symbols never sit inside `text-transform: uppercase`**: it turns η into H, α into Α, σ into Σ.
  Wrap them in a span with `text-transform: none` (and a test that the heading text still contains them).
- **Clickable SVG sketches:** only transparent hit areas take clicks (`svg * { pointer-events: none }`, `.hit { pointer-events: all }`),
  otherwise a drawn line or label on top swallows the click. Each clickable part is `role="button" tabindex="0"` with a
  `<title>` saying what a click does; Enter and Space choose; hover (dashed outline) must look different from the chosen
  state (tint). Use one listener per sketch (event delegation), since the sketch is redrawn on every change.

## 3e. Clean and light (every app, chosen 26/12/2026)
Part Coach is the example (its `docs/STYLE.md`, *Buttons* and *Windows*). Each app keeps its own colours, fonts and mood; this restraint
is shared. A new screen starts with text and space only. A line, box, fill or colour comes in when it tells the user something that
space, order and words do not.

| Not this (the ready-made look) | But this |
|---|---|
| **A coloured stripe on the left edge** of a chosen row, card, note or message | Chosen: a soft fill over the whole row, same corners all round, text in full ink. Status: a symbol, word or number in the status colour |
| A frame around every button and field | A soft fill (about 8 % of the text colour); the one main action is solid |
| A card or box around every group, boxes in boxes | A heading and space; a thin neutral line only between rows of one list |
| Small CAPITAL labels above headings | A normal small heading, muted |
| Shadows and gradients for depth | Flat. A shadow only on what really floats: a menu, a window |
| The accent colour in several places | A button in the accent colour means one thing: **the next step** (§3b). Chosen and on are neutral |
| A pill or badge around every value | Plain text, right-aligned, muted when it says "none" |

- **Chosen never competes with the next step** (STM, 26/12/2026: *Select*, the snap buttons and the current step were as blue as *Generate*, so the
  next step was unclear). A chosen tool, tab or step and a switch that is on get a neutral fill or line and full ink; the accent fill is left for the one next
  step. Test: look at the screen with half-closed eyes; one thing stands out, and it is what to do now. An app may keep the accent for "on" where one big
  button leads anyway (Part Coach: Play). Selected objects in a drawing keep the accent, because they lie among lines, not among buttons.
- **Chosen, pointed at and focused look different:** hover is a weaker fill than chosen, keyboard focus keeps its outline. Chosen is also
  in the code (`aria-current`, `aria-selected` or `aria-pressed`), and it moves nothing: no thicker frame or bolder text that shifts the row.
- **Lines that carry data stay:** a beam's edge, a bar's start in Gantt, a table's grid, a neutral line between two panes. The test: remove it.
  Does the user lose information? Then it stays.
- **Light never means hard to see:** contrast, tap sizes and "never colour alone" from the level 2 file still count.
- **Existing screens** follow when they are touched for another reason, one part at a time. A look Tõnis asks for always wins.
- **Look before delivery:** a screenshot in light and dark, and the question from §7: which decoration could go?
