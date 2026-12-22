"""
Shared phone checks (mobile.md §14): the checks that are the same in every phone app, in one copy.

Every app keeps only a small config (tests/phone.config.json: its pages, how to put in made-up example
data, which field to type in, which bars sit at the bottom) and runs this file from its own folder:

    git clone https://github.com/tusov-home/app-standards ../app-standards   # once, next to the app
    python3 ../app-standards/tests/phone_checks.py tests/phone.config.json
    python3 ../app-standards/tests/phone_checks.py tests/phone.config.json --only speed   # one part

What it checks (rule numbers from mobile.md):
  start    the app starts and every page shows something, without errors (the quick test before publishing, §14)
  static   viewport tag (§1), content security policy (§12), no confirm() (§4), APP_FILES complete (§7)
  phone    on every page (Pixel 7): tap targets ≥ 44 px (§2), text ≥ 12 px (§11), axe: no serious or
           critical findings (§9); the same inside the listed dialogs
           behind every listed dialog and sheet the page stays still: real finger drags on and beside it (§5)
  widths   340 / 360 / 412 px in light and dark, landscape 915 × 412, text at 200 %: no sideways scrolling
  typing   focusing a text field: other bottom bars step aside, the field is on screen and not covered (§1)
  safety   a request to another site is blocked (§12), an unexpected error shows the banner (§4),
           the app opens offline with its data (§7) and leaves other apps' saved copies alone (§7), no page errors
  speed    on a phone slowed down 4×: start until usable ≤ 1 s and no layout jumps (CLS < 0.1), every page
           shows within 200 ms, every listed tap answers within 200 ms (INP); again with 2 years of
           made-up data (the app's tests/bigdata.js)
An app without page addresses gives the steps to each page instead of "#hash". "known" in the config lists agreed gaps
({"section: name of the check": "why"}): they are printed, not counted; one that passes again fails until it is taken out.
Screenshots go to <app>/tests/screenshots/phone-*.png; a JSON summary to tests/screenshots/phone-checks.json.
Exit code 0 only when every check passes.
"""
import functools
import json
import re
import socket
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
AXE = HERE / "vendor" / "axe.min.js"

results = []   # (section, name, ok, detail)
errors = []    # page errors / console errors seen during the run
known = {}     # { "section: name": why } gaps the app has agreed to live with for now ("known" in its config)


def check(section, name, ok, detail=""):
    why = known.get(f"{section}: {name}")
    if why and ok:  # solved: the exemption must go, or it hides the next break
        ok, detail = False, "passes now: take it out of \"known\" in phone.config.json"
    elif why:
        print(f"  known [{section}] {name} — {why}")
        return
    results.append((section, name, bool(ok), detail))
    print(("  ok   " if ok else "  FAIL ") + f"[{section}] {name}" + (f" — {detail}" if detail and not ok else ""))


# ---------- what is measured inside the page ----------

MEASURE = """(scope) => {
  const root = scope ? document.querySelector(scope) : document;
  const skip = %SKIP%;
  const visible = (el) => { const r = el.getBoundingClientRect(); const st = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && st.visibility !== 'hidden' && st.display !== 'none'
      && !el.closest('[hidden], details:not([open]) > :not(summary)'); };
  const small = [];
  const sel = 'button, a[href], [role="button"], input:not([type="hidden"]), select, summary, label:has(> input[type="radio"])';
  for (const el of root.querySelectorAll(sel)) {
    if (!visible(el) || skip.some((s) => el.closest(s))) continue;
    if (el.matches('input[type="radio"]')) continue;                 // its label is the target
    if (el.matches('a') && el.closest('p, li .sub, .hint, .small, td')) continue; // links in a sentence are exempt
    // Inline controls inside a longer sentence ("Roast for [20 minutes]") are exempt (WCAG 2.5.8 inline exception).
    if (/^inline(-block)?$/.test(getComputedStyle(el).display) && el.closest('p, li')
        && el.parentElement.textContent.trim().length > el.textContent.trim().length + 10) continue;
    let target = el;
    // A check box or file input is tapped through its label.
    if (el.matches('input[type="checkbox"], input[type="file"]')) target = el.closest('label') || el;
    if (el.matches('input:not([type="checkbox"]):not([type="file"]), select')) {
      const r = el.getBoundingClientRect();
      if (r.height < 43.5) small.push(`${el.tagName.toLowerCase()}#${el.id} height ${Math.round(r.height)}`);
      continue;
    }
    const r = target.getBoundingClientRect();
    const after = getComputedStyle(target, '::after');
    const hitH = after.position === 'absolute' ? Math.max(r.height, parseFloat(after.height) || 0) : r.height;
    const hitW = after.position === 'absolute' ? Math.max(r.width, parseFloat(after.width) || 0) : r.width;
    if (hitW < 43.5 || hitH < 43.5) {
      const name = (el.getAttribute('aria-label') || el.innerText || el.title || '').trim().replace(/\\s+/g, ' ').slice(0, 28);
      small.push(`${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''}.${[...el.classList].join('.')} "${name}" ${Math.round(hitW)}×${Math.round(hitH)}`);
    }
  }
  const tiny = new Set();
  const walker = document.createTreeWalker(root === document ? document.body : root, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const el = walker.currentNode.parentElement;
    if (!walker.currentNode.textContent.trim() || !el || !visible(el) || skip.some((s) => el.closest(s))) continue;
    // Text only for screen readers (1 px box, clipped) is not read by eye.
    const box = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    if ((box.width <= 1 && box.height <= 1) || cs.clipPath === 'inset(50%)' || cs.clip === 'rect(0px, 0px, 0px, 0px)') continue;
    const px = parseFloat(getComputedStyle(el).fontSize);
    if (px < 11.95) tiny.add(`${el.tagName.toLowerCase()}.${[...el.classList].join('.')} ${px}px "${walker.currentNode.textContent.trim().slice(0, 20)}"`);
  }
  return { small: [...new Set(small)], tiny: [...tiny] };
}"""

OVERFLOW = "document.documentElement.scrollWidth > document.documentElement.clientWidth + 1"


# ---------- helpers ----------

def free_port():
    with socket.socket() as s:
        s.bind(("localhost", 0))
        return s.getsockname()[1]


def serve(root):
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    port = free_port()
    srv = ThreadingHTTPServer(("localhost", port), functools.partial(Quiet, directory=str(root)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://localhost:{port}/"


def watch(page):
    page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
    page.on("console", lambda m: m.type == "error" and errors.append(f"console: {m.text}"))


class App:
    def __init__(self, config_path):
        self.config_path = Path(config_path).resolve()
        self.cfg = json.loads(self.config_path.read_text(encoding="utf-8"))
        self.root = (self.config_path.parent / self.cfg.get("root", "..")).resolve()
        self.shots = self.root / "tests" / "screenshots"
        self.shots.mkdir(parents=True, exist_ok=True)
        self.pages = self.cfg["pages"]          # { name: "#hash" }, or { name: [steps] } without page addresses
        known.update(self.cfg.get("known", {}))
        self.skip = self.cfg.get("skip_targets", [])

    def measure_js(self):
        return MEASURE.replace("%SKIP%", json.dumps(self.skip))

    def new_page(self, browser, base, device=None, scheme="light", bypass_csp=False, **extra):
        opts = dict(device or {})
        opts.update(extra)
        ctx = browser.new_context(**opts, color_scheme=scheme, bypass_csp=bypass_csp,
                                  locale=self.cfg.get("locale", "en-GB"), timezone_id=self.cfg.get("timezone", "Europe/Berlin"))
        for pattern in self.cfg.get("block", []):
            ctx.route(pattern, lambda r: r.fulfill(status=200, body='{"ok":false,"error":"offline in tests"}'))
        page = ctx.new_page()
        if self.cfg.get("fixed_time"):
            page.clock.set_fixed_time(self.cfg["fixed_time"])
        watch(page)
        page.goto(base + self.cfg.get("start", ""))
        page.wait_for_timeout(400)
        if self.cfg.get("wait_gone"):  # e.g. a start screen that stays a moment
            page.locator(self.cfg["wait_gone"]).wait_for(state="detached", timeout=10000)
        for step in self.cfg.get("setup", []):
            self.run_step(page, step)
        if self.cfg.get("wait_gone"):  # again: a reload in the setup brings it back
            page.locator(self.cfg["wait_gone"]).wait_for(state="detached", timeout=10000)
        return ctx, page

    def run_step(self, page, step):
        """A setup or open step: {"js": "..."}, {"click": "selector"}, {"key": "f"}, {"fill": [sel, text]},
        {"goto": "#hash"}, {"upload": [sel, file in the app]}, {"js_file": "tests/x.js"}, {"wait": ms}, {"reload": true}."""
        if "js" in step:
            page.evaluate(step["js"])
        if "js_file" in step:  # a file in the app holding one (async) arrow function, e.g. tests/bigdata.js
            page.evaluate((self.root / step["js_file"]).read_text(encoding="utf-8"))
        if "click" in step:
            page.locator(step["click"]).first.click()
        if "key" in step:
            page.keyboard.press(step["key"])
        if "fill" in step:
            page.locator(step["fill"][0]).fill(step["fill"][1])
        if "upload" in step:
            page.set_input_files(step["upload"][0], str(self.root / step["upload"][1]))
        if "goto" in step:
            page.evaluate(f"location.hash = {json.dumps(step['goto'])}")
        if step.get("reload"):
            page.reload()
        page.wait_for_timeout(step.get("wait", 250))

    def go(self, page, name):
        if isinstance(self.pages[name], list):  # an app without page addresses: the steps that lead there
            for step in self.pages[name]:
                self.run_step(page, step)
            return
        page.evaluate(f"location.hash = {json.dumps(self.pages[name])}")
        page.wait_for_timeout(300)


# ---------- the checks ----------

def static_checks(app):
    html = (app.root / "index.html").read_text(encoding="utf-8")
    vp = re.search(r'<meta name="viewport" content="([^"]+)"', html)
    vp = vp.group(1) if vp else ""
    check("static", "viewport tag has viewport-fit=cover (safe areas)", "viewport-fit=cover" in vp, vp)
    check("static", "viewport tag has interactive-widget=resizes-content", "interactive-widget=resizes-content" in vp, vp)
    csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html)
    csp = csp.group(1) if csp else ""
    check("static", "content security policy: default-src 'self', script-src 'self', object-src 'none'",
          all(p in csp for p in ("default-src 'self'", "script-src 'self'", "object-src 'none'")), csp[:120] or "missing")
    check("static", "no inline <script> (the policy forbids them)", not re.search(r"<script(?![^>]*\bsrc=)[^>]*>", html))
    js_files = [p.relative_to(app.root).as_posix() for p in (app.root / "js").rglob("*.js")]
    confirms = [f for f in js_files if re.search(r"\bconfirm\(", re.sub(r"//.*|/\*[\s\S]*?\*/", "", (app.root / f).read_text(encoding="utf-8")))]
    check("static", "no browser confirm() boxes", not confirms, ", ".join(confirms))
    sw = (app.root / "sw.js").read_text(encoding="utf-8")
    block = re.search(r"APP_FILES\s*=\s*\[([\s\S]*?)\]", sw)
    listed = {s.lstrip("./") for s in re.findall(r"['\"]([^'\"]+)['\"]", block.group(1))} if block else set()
    retired = app.cfg.get("retired", [])   # old files kept only for phones on an older version
    missing = [f for f in js_files if f not in listed and f not in retired]
    check("static", "sw.js APP_FILES lists every JS file (offline from the first visit)", block and not missing, ", ".join(missing) or ("no APP_FILES" if not block else ""))


def start_checks(app, browser, base, pixel):
    """The quick test before publishing (publish-app.yml): a missing file or bracket stops the whole app, and no
    unit test sees that. Opens every page once and looks for text, page errors and the error banner."""
    ctx, page = app.new_page(browser, base, device=pixel)
    banner = app.cfg.get("error_banner", "#error-banner")
    for name in app.pages:
        app.go(page, name)
        text = page.locator("body").inner_text()
        broken = page.locator(banner).count() and page.locator(banner).first.is_visible()
        check("start", f"{name} shows something and no error", len(text) > 20 and not broken, text[:80])
    ctx.close()


def phone_checks(app, browser, base, pixel):
    ctx, page = app.new_page(browser, base, device=pixel, bypass_csp=True)  # bypass only to load axe
    axe_src = AXE.read_text(encoding="utf-8")
    skip_rules = app.cfg.get("axe_skip_rules", [])

    def axe(label, scope=None):
        page.add_script_tag(content=axe_src) if not page.evaluate("!!window.axe") else None
        found = page.evaluate("""async ([scope, skip]) => {
          const rules = Object.fromEntries(skip.map((r) => [r, { enabled: false }]));
          const r = await axe.run(scope ? document.querySelector(scope) : document, { resultTypes: ['violations'], rules });
          return r.violations.filter((v) => v.impact === 'serious' || v.impact === 'critical')
            .map((v) => `${v.id} (${v.nodes.length}): ${v.nodes[0].target.join(' ')}`);
        }""", [scope, skip_rules])
        check("a11y", f"{label}: axe finds nothing serious", not found, "; ".join(found[:4]))

    for name in app.pages:
        app.go(page, name)
        r = page.evaluate(app.measure_js(), None)
        check("touch", f"{name}: tap targets ≥ 44 px", not r["small"], "; ".join(r["small"][:5]))
        check("text", f"{name}: no text under 12 px", not r["tiny"], "; ".join(r["tiny"][:5]))
        axe(name)
    for d in app.cfg.get("dialogs", []):
        app.go(page, d["page"])
        for step in d["open"]:
            app.run_step(page, step)
        scope = d.get("scope", "dialog[open]")
        if not page.locator(scope).count():
            check("touch", f"dialog {d['name']}: opens", False, f"{scope} not found")
            continue
        r = page.evaluate(app.measure_js(), scope)
        check("touch", f"dialog {d['name']}: tap targets ≥ 44 px", not r["small"], "; ".join(r["small"][:5]))
        check("text", f"dialog {d['name']}: no text under 12 px", not r["tiny"], "; ".join(r["tiny"][:5]))
        axe(f"dialog {d['name']}", scope)
        page.screenshot(path=str(app.shots / f"phone-dialog-{d['name']}.png"))
        page.keyboard.press("Escape")
        page.wait_for_timeout(200)
    ctx.close()


# Where everything outside the open card is scrolled to, the page itself included.
SCROLLED = """(scope) => {
  const card = document.querySelector(scope);
  const at = [["page", Math.round(window.scrollY)]];
  for (const el of document.querySelectorAll("body *")) {
    if (el.scrollTop > 0 && !(card && card.contains(el))) at.push([el.id || el.className || el.tagName, Math.round(el.scrollTop)]);
  }
  return JSON.stringify(at);
}"""


def background_checks(app, browser, base, pixel):
    """The page behind an open dialog or sheet must not scroll (§5). Uses the browser's own touch
    input, as made-up touch events never scroll anything."""
    layers = [(f"dialog {d['name']}", d["page"], d["open"], d.get("scope", "dialog[open]"))
              for d in app.cfg.get("dialogs", []) if d.get("still", True)]  # "still": false = a small menu, the page may scroll
    layers += [(f"sheet {s['name']}", s["page"], s.get("open", []), s["scope"]) for s in app.cfg.get("sheets", [])]
    if not layers:
        return
    ctx, page = app.new_page(browser, base, device=pixel, bypass_csp=True)
    cdp = ctx.new_cdp_session(page)
    # Every page long enough to scroll, so a missing lock always shows.
    page.add_style_tag(content="body { min-height: 3000px !important; }")

    def drag_up(x, y):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
        for i in range(1, 13):
            cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": y - i * 20}]})
            page.wait_for_timeout(16)
        cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
        page.wait_for_timeout(500)  # it may glide on

    # First prove that the finger can scroll a page at all.
    app.go(page, next(iter(app.pages)))
    drag_up(*app.cfg.get("finger", [4, 500]))  # "finger": where the first page scrolls (not on a graph that keeps its touches)
    check("touch", "test finger scrolls an ordinary page", page.evaluate("window.scrollY") > 0)
    for label, name, steps, scope in layers:
        app.go(page, name)
        for step in steps:
            app.run_step(page, step)
        page.wait_for_timeout(400)
        if not page.locator(scope).count() or not page.locator(scope).first.is_visible():
            check("touch", f"{label}: opens", False, f"{scope} not found")
            continue
        before = page.evaluate(SCROLLED, scope)
        box = page.locator(scope).first.bounding_box()
        drag_up(box["x"] + box["width"] / 2, min(box["y"] + box["height"] - 20, 600))
        drag_up(4, 500)  # beside it
        after = page.evaluate(SCROLLED, scope)
        check("touch", f"{label}: the page behind stays still", before == after, f"{before} → {after}")
        page.keyboard.press("Escape")
        page.wait_for_timeout(400)
    ctx.close()


def width_checks(app, browser, base, pixel):
    for scheme in ("light", "dark"):
        for w in (340, 360, 412):
            ctx, page = app.new_page(browser, base, device={**pixel, "viewport": {"width": w, "height": 800}}, scheme=scheme)
            bad = []
            for name in app.pages:
                app.go(page, name)
                if page.evaluate(OVERFLOW):
                    bad.append(name)
                if w == 340 or scheme == "dark" and w == 412:
                    page.screenshot(path=str(app.shots / f"phone-{scheme}-{w}-{name}.png"))
            check("widths", f"{scheme} {w} px: no sideways scrolling", not bad, ", ".join(bad))
            ctx.close()
    # Turned phone / small tablet
    ctx, page = app.new_page(browser, base, device={**pixel, "viewport": {"width": 915, "height": 412}})
    bad = [n for n in app.pages if (app.go(page, n), page.evaluate(OVERFLOW))[1]]
    check("widths", "landscape 915 × 412: no sideways scrolling", not bad, ", ".join(bad))
    page.screenshot(path=str(app.shots / "phone-landscape.png"))
    ctx.close()
    # Phone set to very large text: rem-based sizes double
    ctx, page = app.new_page(browser, base, device=pixel)
    page.add_style_tag(content="html { font-size: 200% !important; }")
    bad = [n for n in app.pages if (app.go(page, n), page.evaluate(OVERFLOW))[1]]
    check("widths", "text at 200 %: no sideways scrolling", not bad, ", ".join(bad))
    page.screenshot(path=str(app.shots / "phone-text-200.png"))
    ctx.close()


def typing_checks(app, browser, base, pixel):
    for t in app.cfg.get("typing", []):
        ctx, page = app.new_page(browser, base, device=pixel)
        app.go(page, t["page"])
        for step in t.get("open", []):
            app.run_step(page, step)
        field = page.locator(t["field"]).first
        field.focus()
        page.wait_for_timeout(500)
        state = page.evaluate("""([sel, bars]) => {
          const f = document.querySelector(sel); const r = f.getBoundingClientRect();
          const cx = r.left + Math.min(r.width / 2, 40), cy = r.top + r.height / 2;
          const hit = document.elementFromPoint(cx, cy);
          const shown = bars.filter((b) => { const el = document.querySelector(b);
            return el && !el.contains(f) && el.offsetHeight > 0 && getComputedStyle(el).display !== 'none' && getComputedStyle(el).visibility !== 'hidden'; });
          return { onScreen: r.top >= 0 && r.bottom <= innerHeight, covered: !(hit === f || f.contains(hit) || (hit && hit.closest('label') === f.closest('label'))), shown };
        }""", [t["field"], t.get("bars", [])])
        name = t.get("name", t["field"])
        check("typing", f"{name}: other bottom bars step aside", not state["shown"], ", ".join(state["shown"]))
        check("typing", f"{name}: the field is on screen and not covered", state["onScreen"] and not state["covered"], json.dumps(state))
        page.evaluate("document.activeElement.blur()")
        page.wait_for_timeout(200)
        back = [b for b in t.get("bars", []) if t.get("bars_back", True) and page.locator(b).count() and not page.locator(b).first.is_visible()]
        check("typing", f"{name}: bars come back after typing", not back, ", ".join(back))
        ctx.close()


def safety_checks(app, browser, base, pixel):
    ctx, page = app.new_page(browser, base, device=pixel)
    # A stand-in answers for the other site, so only the policy can block it (not a computer without internet).
    page.route("https://example.com/**", lambda r: r.fulfill(status=200, headers={"Access-Control-Allow-Origin": "*"}, body="x"))
    blocked = page.evaluate("fetch('https://example.com/x').then(() => false, () => true)")
    check("safety", "a request to another site is blocked (CSP)", blocked)
    sel = app.cfg.get("error_banner", "#error-banner")
    page.evaluate("() => { Promise.reject(new Error('phone-checks: made-up error')); }")
    page.wait_for_timeout(300)
    shown = page.locator(sel).count() and page.locator(sel).first.is_visible()
    check("safety", "an unexpected error shows the 'your data is safe' banner with Reload", shown
          and page.locator(sel).first.get_by_role("button", name=re.compile("Reload")).count() == 1)
    errors[:] = [e for e in errors if "phone-checks: made-up error" not in e and "example.com" not in e
                 and "Content Security Policy" not in e]
    # Offline: let the service worker install, then start with the network off
    off = app.cfg.get("offline", {})
    page.evaluate("navigator.serviceWorker && navigator.serviceWorker.ready")
    page.wait_for_timeout(800)
    page.reload()
    page.wait_for_timeout(500)
    ctx.set_offline(True)
    page.reload()
    page.wait_for_timeout(800)
    if off.get("page"):
        app.go(page, off["page"])
    text = page.locator("body").inner_text()
    check("safety", f"opens offline with its data ({off.get('text', '')!r})", off.get("text", "") in text and len(text) > 20)
    ctx.set_offline(False)
    errors[:] = [e for e in errors if "ERR_INTERNET_DISCONNECTED" not in e and "Failed to fetch" not in e]
    ctx.close()
    # Apps on one web address share the browser's saved copies: put one there under another app's name before
    # the app's service worker starts for the first time, and see that it is still there afterwards.
    ctx = browser.new_context()
    for pattern in app.cfg.get("block", []):
        ctx.route(pattern, lambda r: r.fulfill(status=200, body='{"ok":false,"error":"offline in tests"}'))
    page = ctx.new_page()
    page.goto(base + "manifest.webmanifest")  # the same address, without starting the app
    page.evaluate("caches.open('another-app-v1').then((c) => c.put('/x', new Response('x')))")
    page.goto(base)
    state = ""
    for _ in range(100):  # until the service worker has started (at most 20 s)
        state = page.evaluate("navigator.serviceWorker.getRegistration().then((r) => (r && r.active ? r.active.state : ''))")
        if state == "activated":
            break
        page.wait_for_timeout(200)
    names = page.evaluate("caches.keys()")
    check("safety", "leaves the saved copies of other apps on the same address alone",
          state == "activated" and "another-app-v1" in names, f"service worker {state or 'missing'}, saved copies: {names}")
    ctx.close()


# ---------- speed (mobile.md §4 response time, §7 fast start and years of data) ----------

PERF_INIT = """(() => {
  const READY = %READY%, GONE = %GONE%;
  const perf = window.__perf = { cls: 0, events: [], readyAt: 0, goneAt: 0 };
  try {
    new PerformanceObserver((list) => { for (const e of list.getEntries()) if (!e.hadRecentInput) perf.cls += e.value; })
      .observe({ type: 'layout-shift', buffered: true });
    new PerformanceObserver((list) => { for (const e of list.getEntries()) perf.events.push({ name: e.name, d: e.duration }); })
      .observe({ type: 'event', buffered: true, durationThreshold: 16 });
  } catch (e) { /* older browser: no numbers */ }
  const seen = (sel) => { const el = document.querySelector(sel); return el && el.getClientRects().length > 0; };
  (function poll() {
    if (!perf.readyAt && READY && seen(READY)) perf.readyAt = performance.now();
    if (!perf.goneAt && GONE && document.readyState !== 'loading' && !document.querySelector(GONE)) perf.goneAt = performance.now();
    if (!perf.readyAt || (GONE && !perf.goneAt)) requestAnimationFrame(poll);
  })();
})();"""

DATE_SHIFT = """(() => {
  const Real = Date, shift = Real.parse(%AT%) - Real.now();
  class Shifted extends Real {
    constructor(...args) { super(...(args.length ? args : [Real.now() + shift])); }
    static now() { return Real.now() + shift; }
  }
  window.Date = Shifted;
})();"""

SWITCH = """async (hash) => {
  const t0 = performance.now();
  await new Promise((done) => {
    addEventListener('hashchange', () => requestAnimationFrame(() => setTimeout(done, 0)), { once: true });
    location.hash = hash;
  });
  return performance.now() - t0;
}"""

TAP_EVENTS = ("pointerdown", "pointerup", "click", "keydown", "keyup", "keypress", "input", "change", "touchstart", "touchend", "mousedown", "mouseup")


def median(values):
    v = sorted(values)
    return v[len(v) // 2]


def speed_checks(app, browser, base, pixel):
    sp = app.cfg.get("speed")
    if not sp:
        check("speed", "configured (speed: ready, interactions, big_data)", False, "no 'speed' section in the config")
        return
    start_budget = sp.get("start_budget_ms", 1000)
    switch_budget = sp.get("switch_budget_ms", 200)
    tap_budget = sp.get("tap_budget_ms", 200)
    rate = sp.get("cpu_slowdown", 4)
    # bypass_csp: the test's own waiting helpers need it; it doesn't change how fast the app is.
    ctx = browser.new_context(**pixel, bypass_csp=True, locale=app.cfg.get("locale", "en-GB"), timezone_id=app.cfg.get("timezone", "Europe/Berlin"))
    for pattern in app.cfg.get("block", []):
        ctx.route(pattern, lambda r: r.fulfill(status=200, body='{"ok":false,"error":"offline in tests"}'))
    ctx.add_init_script(PERF_INIT.replace("%READY%", json.dumps(sp["ready"])).replace("%GONE%", json.dumps(app.cfg.get("wait_gone"))))
    if app.cfg.get("fixed_time"):
        # Only the date moves (Playwright's clock would also replace performance.now and spoil the timings).
        ctx.add_init_script(DATE_SHIFT.replace("%AT%", json.dumps(app.cfg["fixed_time"])))
    page = ctx.new_page()
    watch(page)
    page.goto(base + app.cfg.get("start", ""))
    page.wait_for_timeout(400)
    for step in app.cfg.get("setup", []):
        app.run_step(page, step)
    # Installed app: the service worker has saved every file.
    page.evaluate("navigator.serviceWorker && navigator.serviceWorker.ready")
    page.wait_for_timeout(800)
    cdp = ctx.new_cdp_session(page)

    def measure(label):
        cdp.send("Emulation.setCPUThrottlingRate", {"rate": rate})
        # Start: three cold starts from the home screen, the middle one counts.
        starts, gones, shifts = [], [], []
        for i in range(3):
            # A real cold start each time: a new query string forces a full page load (a changed #hash alone
            # can stay in the same page and keep the old numbers).
            page.goto(f"{base}?start={i}{sp.get('start_hash', '')}")
            page.wait_for_function("window.__perf && window.__perf.readyAt > 0", timeout=20000)
            if app.cfg.get("wait_gone"):
                page.wait_for_function("window.__perf.goneAt > 0", timeout=20000)
            page.wait_for_timeout(1200)  # late layout jumps count too
            m = page.evaluate("({ ready: __perf.readyAt, gone: __perf.goneAt, cls: __perf.cls })")
            starts.append(m["ready"]); gones.append(m["gone"]); shifts.append(m["cls"])
        ready = median(starts)
        check("speed", f"{label}: start until usable ≤ {start_budget} ms at {rate}× slower CPU ({round(ready)} ms)", ready <= start_budget)
        if app.cfg.get("wait_gone"):
            gone = median(gones)
            check("speed", f"{label}: start screen gone ≤ {start_budget} ms ({round(gone)} ms)", gone <= start_budget,
                  "the start screen keeps the app from being usable")
        cls = max(shifts)
        check("speed", f"{label}: layout doesn't jump while starting (CLS {cls:.3f} < 0.1)", cls < 0.1)
        # Page switches
        slow = []
        names = list(app.pages)
        home = app.pages[names[0]]
        for name in names:
            times = []
            for _ in range(3):
                if page.evaluate("location.hash") == app.pages[name]:
                    page.evaluate(SWITCH, home if app.pages[name] != home else app.pages[names[1]])
                times.append(page.evaluate(SWITCH, app.pages[name]))
            t = median(times)
            if t > switch_budget:
                slow.append(f"{name} {round(t)} ms")
            print(f"         {label}: switch to {name}: {round(t)} ms")
        check("speed", f"{label}: every page shows within {switch_budget} ms", not slow, ", ".join(slow))
        # Taps (Event Timing = what Chrome reports as INP)
        for it in sp.get("interactions", []):
            app.go(page, it["page"])
            for step in it.get("before", []):
                app.run_step(page, step)
            page.evaluate("__perf.events = []")
            for step in it["steps"]:
                app.run_step(page, step)
            page.wait_for_timeout(400)
            evs = [e for e in page.evaluate("__perf.events") if e["name"] in TAP_EVENTS]
            worst = max((e["d"] for e in evs), default=None)
            if worst is None:
                # The browser only records events of 16 ms or more: nothing recorded = faster than that.
                check("speed", f"{label}: tap '{it['name']}' answers within {tap_budget} ms (under 16 ms)", True)
            else:
                check("speed", f"{label}: tap '{it['name']}' answers within {tap_budget} ms ({round(worst)} ms)", worst <= tap_budget)
            for step in it.get("after", []):
                app.run_step(page, step)
        cdp.send("Emulation.setCPUThrottlingRate", {"rate": 1})

    measure("normal data")
    if sp.get("big_data"):
        for step in sp["big_data"]:
            app.run_step(page, step)
        page.wait_for_timeout(500)
        size = page.evaluate("Object.keys(localStorage).reduce((a, k) => a + (localStorage.getItem(k) || '').length, 0)")
        print(f"         2 years of made-up data: {size // 1024} KB in storage")
        measure("2 years of data")
    ctx.close()


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    app = App(sys.argv[1])
    print(f"Phone checks for {app.cfg.get('app', app.root.name)} ({app.root})")
    srv, base = serve(app.root)
    try:
        static_checks(app)
        with sync_playwright() as p:
            browser = p.chromium.launch()
            pixel = p.devices["Pixel 7"]
            parts = (start_checks, phone_checks, background_checks, width_checks, typing_checks, safety_checks, speed_checks)
            only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
            if only:  # e.g. --only speed  (while working on one part; the full run is the real check)
                parts = [p for p in parts if p.__name__.replace("_checks", "") in only]
                if "static" not in only:
                    results.clear()
            for part in parts:
                try:
                    part(app, browser, base, pixel)
                except Exception as e:  # one broken part must not hide the others
                    check(part.__name__.replace("_checks", ""), "runs without crashing", False, str(e).splitlines()[0])
            browser.close()
    finally:
        srv.shutdown()
    check("safety", "no page errors", not errors, "; ".join(errors[:3]))
    failed = [r for r in results if not r[2]]
    summary = {"app": app.cfg.get("app"), "passed": len(results) - len(failed), "total": len(results),
               "checks": [{"section": s, "name": n, "ok": ok, "detail": d} for s, n, ok, d in results]}
    (app.shots / "phone-checks.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"\n{summary['passed']}/{summary['total']} phone checks passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
