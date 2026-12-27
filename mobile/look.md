# Accessibility, look and STYLE.md

Part of the phone standard, `mobile.md` (one folder up): read it when text size, spacing, colour, motion, words, labels for screen readers or an app's `docs/STYLE.md` change. A § number without a file name means a section of
`mobile.md`; its heading there says which file holds it.

## 9. Accessibility (beyond touch and contrast)

- **WCAG 2.2 AA** is the target. An automatic **axe** check runs on every page and open dialog in the Playwright
  tests (self-hosted copy in `tests/vendor/`), with no serious or critical findings. [auto]
- **Screen readers (TalkBack):** one `h1` per page and headings in order; every icon-only button has a label; toasts
  and banners are announced (`role="status"` / `role="alert"`); dialogs have a label and return focus where they
  came from; the current tab has `aria-current="page"`. One manual TalkBack pass before each MINOR/MAJOR release. [auto + phone]
- **Text size 200 %:** nothing cut off, no sideways scrolling; text wraps, bars may grow taller. Sizes in `rem`. [auto]
- **Reduced motion and colour** as in §11. [auto]

## 11. Type, spacing, colour, motion and words

- **Type scale:** body **16 px**; small text (labels, hints, muted second lines) at least **12 px** (0.75 rem); titles
  20–28 px; one or two big numbers per screen may be larger. Three or four sizes per screen. [auto: 12 px]
- **Spacing** from the scale 4 · 8 · 12 · 16 · 24 · 32 px. Related things sit closer than unrelated ones. [look]
- **Contrast:** text 4.5:1 against its background, large text and icons 3:1, in light **and** dark mode, also on
  frosted glass or pictures (check the worst spot of the background). [auto: axe; look: glass]
- **Never colour alone:** every status also has a word, a symbol or a number. Pairs that must look different also
  differ for red-green colour blindness. [look]
- **Light and dark** both designed and tested; follow the phone's setting by default. [auto]
- **A setting for dark or light** (if the app has one: *Same as this device*, *Dark*, *Light*): one small plain script in the
  `<head>`, before the styles, decides and writes `<html data-theme="dark">`, so the first picture has the right colour. The
  styles look only at `data-theme`, never at `prefers-color-scheme`, and dark stands inside `@media screen`, so paper stays
  light. It also sets `theme-color`; drawings (canvas) paint themselves again (Part Coach 3.12.0, `js/theme.js`). [auto]
- **Motion** helps the user follow where something went and is short (150–300 ms). With `prefers-reduced-motion`,
  swap movement for a fade or nothing. [auto]
- **Words** follow how-i-build §3b (verbs on buttons, one name per thing, units). Here: each app keeps its
  **glossary** in `docs/STYLE.md` (*pocket*, *wallet*, *deposit*, *withdraw*); dates and amounts use `Intl` with the
  app's locale. UI language is a per-app choice (English now; a second language means all
  text in one module per language). [look]
- **Privacy on screen** (money and health apps): a "Hide amounts" switch shows •••• instead of numbers, for showing
  the phone to someone. [auto]

## 13. What each app decides itself (`docs/STYLE.md`)

Short, one page: the app's mood in one sentence; colour tokens (light and dark) and what each is for; font(s) and
weights; materials (flat, paper, frosted glass…); icon style; corner radii; motion character; tone of the words and
the glossary; feature rules that only this app has (e.g. Kitchen's sheet stack, Budgeting's monthly routine). Tokens
live at the top of `css/style.css`; STYLE.md says why they look that way, the CSS holds the values.

**For a new app, write STYLE.md before any CSS:** 4–6 named colours, the font(s) and their roles, and a rough text
sketch of the main screen. Then check the plan against how-i-build §3e and other typical "AI-made" looks, and change what is only a default:
cream background with a terracotta accent; near-black with one acid-green accent; "A · B · C" meta lines; "→" on every button. The app's own
subject (money, cooking, singing) is where its look comes from. A look Tõnis asks for always wins.
