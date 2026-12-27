# Reach, touch and typing

Part of the phone standard, `mobile.md` (one folder up): read it when a layout, bar, button, gesture or input field changes. A § number without a file name means a section of
`mobile.md`; its heading there says which file holds it.

## 1. Reach and layout

- **Thumb zone.** Everything tapped often sits in the bottom half of the screen. The top is for reading: title, the
  day, status. (Kitchen: the recipes page puts its rows and search at the bottom; Budgeting: the tab bar.) [look]
- **One bar at the bottom of every page** holds the page's main actions (Kitchen `.page-dock`, Budgeting `.tabs`).
  At most 5 items in a bottom navigation bar. [look]
- **Swipe between pages** in the bar's order, and the same pages are reachable by tap. A swipe is a shortcut, never
  the only way. [auto]
- **No sideways-scrolling strips for navigation** (section tabs, filters): wrap them onto a second row so every
  choice is visible. A swipe that starts inside something that scrolls sideways by itself (a wide table) scrolls
  that, never the page (Budgeting `inSidewaysScroller` in `js/ui/swipe.js`). [auto]
- **One content width** for pages, sheets and bars, so edges line up (Kitchen `--content-w` and `--gutter`).
  On a laptop the app stays a centred column; it does not stretch to 1366 px. [look]
- **Safe areas.** The viewport tag has `viewport-fit=cover`, and bars use `env(safe-area-inset-bottom)` (and `-top`
  where something sits at the top edge). Without `viewport-fit=cover` the insets are 0 and bars can sit under the
  notch or the gesture line. [auto: tag present; phone: notch]
- **Typing gets the room.** Keep `interactive-widget=resizes-content`, so the page ends where the keyboard starts.
  While a text field has focus on a touch screen, **fixed bottom bars step aside** (tabs, docks, next-step bar):
  with two bars on top of the keyboard there is no room left for the field (Budgeting `js/ui/keyboard.js`,
  `body.typing`). A bar that **holds** the field (Kitchen's search and add docks) stays and rides on the keyboard;
  only the others step aside. [auto]
- **Focus is never hidden** (WCAG 2.4.11): a focused field or button is never covered by a fixed bar, a toast or the
  keyboard; scroll it into view when it would be. [auto]
- `theme-color` for light and dark, matching the page background, so Android's status bar blends in. [auto]
- **Landscape and big screens:** nothing breaks when the phone is turned or on a tablet: no sideways scrolling,
  bars still reachable, dialogs fit (they may scroll). [auto: 915 × 412]
- **A sideways layout turns the bars with the phone** (only if an app has one of its own; not a must): what is leftmost in
  the upright bottom bar is lowest in the column on the right, and the header goes to the left edge. The order never
  changes, so the thumb finds everything again. In CSS `flex-direction: column-reverse`, without order numbers of its own
  (Part Coach 3.12.4, `css/fall.css`). When the picture itself is turned, **arrows on buttons turn with it:** there higher is to the
  right and later is up, so ▲ becomes ▶ (one span around the arrow, turned in CSS; Part Coach 3.13.0). [auto]

## 2. Touch

- **Targets:** at least **44 × 44 px** for anything tappable, **48 px** high for main buttons and bottom-bar items.
  A small-looking control is fine if its tap area is big enough (padding or an invisible `::after`). [auto]
- **Two heights:** main rows (the readout or main action row, the play row, the tabs) **48 px**; every other button
  **40 px** to the eye, tapped on 44 through an invisible `::after`. Set once as tokens (`--h-main`, `--h-btn`), so
  a screen never mixes many sizes (Part Coach 3.2.8). [auto]
- **Something you can tap must look tappable to the browser too.** Chrome on a phone moves a tap that lands near a
  target onto the nearest element that listens for clicks (touch adjustment). A canvas or area that only handles
  `pointerdown`/`pointerup` then loses taps near its edge to a clickable neighbour. Give it a `click` listener (it
  may do nothing) and keep the neighbour 8 px away (Part Coach 3.2.9: the song map lost taps to the status line). [auto]
- **A tap that closes a pop-up or menu does nothing else:** what lies behind it does not react (no play, no jump), and
  the next tap works as usual. Remember on `pointerdown` (on `window`, with capture, before the pop-up closes itself)
  that one was open, and ignore that press until the finger is up (Part Coach 3.2.40, `js/ui/graph-touch.js`). [auto]
- **A press that stops a movement does nothing else:** a finger that catches a flick holds it still; a tap then starts nothing, and
  what was playing before plays on when the finger is gone (Part Coach 3.16.3, `catchGlide()` in `js/ui/flick.js`). [auto]
- At least **8 px** between neighbouring targets, so a thumb does not hit the wrong one. [look]
- **No hover-only information.** Tooltips are a laptop extra; on the phone the same information is visible or one
  tap away. [look]
- **Gestures always have a visible twin** (WCAG 2.5.7): swipe to delete also has a Delete button; pull down to close
  also has tap above the sheet and Back. While dragging, say what letting go will do (Kitchen `#swipe-hint`). [auto]
- **Long-press** only for extras, never for the only way to do something. Turn off text selection and the callout on
  interactive areas (`user-select: none`, `-webkit-touch-callout: none`). [look]
- **Haptics:** short (10–30 ms), only for a real event (saved, timer done, swipe committed), and off when the user
  turned them off. One module, `js/ui/haptics.js`. [phone]
- **The screen stays on** only while it is needed (a recipe open, a timer running), through the Wake Lock API, and is
  released when the page is hidden. [phone]
- **Speeds come from the events' own times:** a flick or swipe measures its speed with `e.timeStamp` (when the finger
  was there), never `performance.now()` in the handler (when the code got round to it). On a busy phone the touches wait
  in a queue, and a quick flick then looks like a slow drag (Part Coach 3.1.14). Tests give each touch its time
  (`timestamp` in CDP's `Input.dispatchTouchEvent`) and flick once while the page is busy. [auto]

## 3. Typing and quick entry

- **The most frequent action takes 2 taps and about 5 seconds** from opening the app: e.g. add an expense, add an item
  to the shopping list. Count the taps in the Playwright test when the feature is built. [auto]
- **Amounts:** `inputmode="decimal"`, accept both `12,30` and `12.30`, show the unit or currency next to the field,
  `autocomplete="off"`. No `type="number"` for money (it rejects the comma on some phones and changes with the scroll
  wheel). [auto]
- **Inputs are at least 16 px**, or iPhone Safari zooms the page when a field gets focus. [auto]
- `enterkeyhint` on single fields ("add", "search", "done"), and Enter does that action. [auto]
- **No keyboard pop-up on open:** a dialog or form gives focus to its heading (`tabindex="-1"`), not to a text box,
  unless typing is the only thing the screen is for (search, quick add). [auto]
- Pick lists, chips and steppers before free text, wherever the choices are known. [look]
- Remember the last choice (payer, category, shop) as the default for the next entry. [auto]
- **Errors inline:** a wrong value is named next to the field when leaving it or on Save, with the way out
  ("Amount: please enter a number, e.g. 12,50"), never only in a toast. [auto]
