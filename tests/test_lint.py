#!/usr/bin/env python3
"""Tests for lint.py: a small made-up app, clean at first, then one planted fault at a time:  python3 tests/test_lint.py"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

LINT = Path(__file__).resolve().parent / "lint.py"
CLEAN = {
    "tests/lint.json": json.dumps({"pages": ["index.html"], "scripts": ["js/errors.js"], "workers": ["sw.js"], "storage": ["js/storage.js"]}),
    "index.html": '<h1>Hi</h1>\n<script type="module">\nimport { add } from "./js/lib/sum.js";\ndocument.title = add(1, 2);\n</script>\n',
    "js/lib/sum.js": "export const add = (a, b) => a + b;\n",
    "js/storage.js": "export const load = () => localStorage.getItem('x');\n",
    "js/errors.js": "window.onerror = () => {};\n",
    "js/ui/page.js": "export function ask(p) {\n  p.catch(() => {}); // fine: only a hint\n  try { p.go(); } catch (e) { /* fine: closed already */ }\n}\n",
    "sw.js": "self.addEventListener('fetch', () => caches.keys());\n",
    "tests/check.py": "print('ok')\n",
}
# what is planted: file, text added at the end, the rule that must find it
FAULTS = [
    ("js/ui/page.js", "missing();\n", "no-undef"),
    ("js/ui/page.js", "function (\n", "syntax"),
    ("index.html", "<script type=\"module\"></script>", None),  # a second, empty script changes nothing
    ("js/ui/page.js", "try { ask(1); } catch (e) {}\n", "how/no-hidden-error"),
    ("js/ui/page.js", "ask(1).catch(() => null);\n", "how/no-hidden-error"),
    ("js/ui/page.js", "ask(1).catch(function () {});\n", "how/no-hidden-error"),
    ("js/ui/page.js", "// ready if (ask) { return; }\n", "how/no-code-in-comment"),
    ("js/ui/page.js", "const spare = 1;\n", "no-unused-vars"),
    ("js/ui/page.js", "localStorage.clear();\n", "no-restricted-globals"),
    ("js/ui/page.js", "window.localStorage.clear();\n", "no-restricted-properties"),
    ("js/ui/page.js", "confirm('Sure?');\n", "no-alert"),
    ("js/lib/sum.js", "document.title = 'x';\n", "no-restricted-globals"),
    ("js/ui/page.js", "ask({ a: 1, a: 2 });\n", "no-dupe-keys"),
    ("js/ui/page.js", "// line\n" * 601, "max-lines"),
    ("tests/check.py", "print(missing)\n", "F821"),
    ("tests/check.py", "import os\n", "F401"),
    ("tests/check.py", "try:\n    print()\nexcept Exception:\n    pass\n", "S110"),
]
bad = []


def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (f"\n{detail}" if not ok else ""))
    if not ok:
        bad.append(name)


def lint(app, *options):
    result = subprocess.run([sys.executable, str(LINT), *options], cwd=app, capture_output=True, text=True, encoding="utf-8", check=False)
    return result.returncode, result.stdout + result.stderr


def add(app, file, text):
    (app / file).write_text((app / file).read_text(encoding="utf-8") + text, encoding="utf-8")


def new_app(folder):
    for name, text in CLEAN.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")
    return folder


with tempfile.TemporaryDirectory() as home:
    code, out = lint(new_app(Path(home) / "clean"))
    check("a clean app passes", code == 0, out)
    for i, (file, text, rule) in enumerate(FAULTS):
        app = new_app(Path(home) / str(i))
        add(app, file, text)
        code, out = lint(app)
        check(f"{rule or 'no fault'}: {text.strip()[:45]!r}", (code == 1 and f"[{rule}]" in out) if rule else code == 0, out)

    app = new_app(Path(home) / "page")
    (app / "index.html").write_text(CLEAN["index.html"].replace("add(1, 2)", "wrong(1, 2)"), encoding="utf-8")
    code, out = lint(app)
    check("a fault inside index.html is named with its own line", code == 1 and "index.html:4 " in out, out)

    app = new_app(Path(home) / "known")
    add(app, "js/ui/page.js", "try { ask(1); } catch (e) {}\n")
    lint(app, "--record")
    code, out = lint(app)
    check("a recorded finding does not fail", code == 0 and "known 1 how/no-hidden-error" in out, out)
    add(app, "js/ui/page.js", "try { ask(2); } catch (e) {}\n")
    code, out = lint(app)
    check("one more in the same file fails", code == 1, out)
    (app / "js/ui/page.js").write_text(CLEAN["js/ui/page.js"], encoding="utf-8")
    code, out = lint(app)
    check("a solved one is reported", code == 0 and "1 recorded findings are solved" in out, out)
    add(app, "js/ui/page.js", "missing();\n")
    lint(app, "--record")
    code, out = lint(app)
    check("an undefined name fails even after --record", code == 1 and "[no-undef]" in out, out)

    app = new_app(Path(home) / "typo")
    (app / "tests/lint.json").write_text('{"storrage": []}', encoding="utf-8")
    code, out = lint(app)
    check("a wrong name in lint.json stops with the known names", code == 1 and "storrage" in out, out)
    (app / "tests/lint.json").write_text('{"js": ["src/*.js"]}', encoding="utf-8")
    code, out = lint(app)
    check("files that do not exist stop the check, never a silent pass", code == 1 and "could not run" in out, out)

sys.exit(1 if bad else 0)
