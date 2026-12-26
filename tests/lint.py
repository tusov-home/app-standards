#!/usr/bin/env python3
"""Reads the code for mistakes without running it: the level 1 lint rules (how-i-build §7b), one copy for every app.

    python3 ../app-standards/tests/lint.py            from the app's folder: fails on anything new
    python3 ../app-standards/tests/lint.py --list     also shows the findings that are already recorded
    python3 ../app-standards/tests/lint.py --record   records today's findings as known; look at the diff before the commit

ESLint reads the JavaScript (rules: lint/level1.mjs), Ruff the Python scripts. The first run downloads both (needs Node and
internet). Each app keeps two files:
    tests/lint.json         its files: js, pages (.html with a module script), scripts (plain, not modules), workers,
                            storage (may touch the device storage), globals (names from other scripts), python,
                            joined: [{"files": […], "globals": […]}] files the build joins into one script (Gantt)
    tests/lint.known.json   how many findings of each rule each file had when they were recorded. More than that fails.
A repo without a tests/ folder (engineeringtools) keeps both files in its main folder.
Undefined names and syntax errors are never recorded: they always fail.
"""
import collections
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent / "lint"
CONFIG = Path("tests/lint.json") if Path("tests").is_dir() else Path("lint.json")
KNOWN = CONFIG.with_name("lint.known.json")
WINDOWS = sys.platform == "win32"
RUFF = "0.16.9"
RUFF_HOME = HERE / "node_modules" / f"ruff-{RUFF}"
RUFF_RULES = "E9,F,E722,S110"  # syntax, undefined and unused names, bare except, an error that is dropped
DEFAULTS = {"js": ["js/**/*.js"], "pages": [], "scripts": [], "workers": [], "storage": [], "globals": [], "python": ["tests"], "joined": []}
ALWAYS = {"syntax", "no-undef", "no-const-assign", "no-import-assign", "no-func-assign", "no-dupe-args", "no-unreachable",
          "F821", "F822", "F823"}


def run(command, **more):
    return subprocess.run(command, capture_output=True, text=True, encoding="utf-8", check=False, **more)


def stop(what, result):
    sys.exit(f"{what}\n{(result.stderr or result.stdout).strip()}")


def install():
    """Fixed versions, so a new release never turns a check red by itself."""
    wanted = json.loads((HERE / "package.json").read_text(encoding="utf-8"))["dependencies"]
    for name, version in wanted.items():
        found = HERE / "node_modules" / name / "package.json"
        if not found.is_file() or json.loads(found.read_text(encoding="utf-8"))["version"] != version:
            result = run(["npm.cmd" if WINDOWS else "npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund"], cwd=HERE)
            if result.returncode:
                stop("Could not install ESLint (is Node installed, is there internet?)", result)
            break
    if not RUFF_HOME.is_dir():
        result = run([sys.executable, "-m", "pip", "install", "--quiet", "--target", str(RUFF_HOME), f"ruff=={RUFF}"])
        if result.returncode:
            stop("Could not install Ruff", result)


def eslint(app, arguments, **more):
    command = ["node", str(HERE / "node_modules/eslint/bin/eslint.js"), "--config", str(HERE / "level1.mjs"), "--format", "json", *arguments]
    env = {**os.environ, "LINT_APP": json.dumps(app), **more.pop("env", {})}
    result = run(command, env=env, **more)
    if result.returncode not in (0, 1):  # 2 = ESLint itself could not run
        stop("ESLint could not run", result)
    return json.loads(result.stdout)


def javascript(app):
    """[(file, line, rule, message)] from ESLint."""
    root = Path.cwd().resolve()
    out = [(Path(f["filePath"]).resolve().relative_to(root).as_posix(), m.get("line", 0), m["ruleId"] or "syntax", m["message"])
           for f in eslint(app, [*app["js"], *app["pages"], *app["workers"]]) for m in f["messages"]]
    for group in app["joined"]:
        out += joined(app, group)
    return out


def joined(app, group):
    """Names in files that share one scope: checked in the joined text, reported with their own file and line."""
    lines, where = [], []
    for pattern in group["files"]:
        found = sorted(Path().glob(pattern))
        if not found:
            sys.exit(f"{CONFIG}: no file matches {pattern}")
        for path in found:
            text = path.read_text(encoding="utf-8").splitlines()
            lines += text
            where += [(path.as_posix(), i) for i in range(1, len(text) + 1)]
    names = {**app, "globals": app["globals"] + group.get("globals", [])}
    found = eslint(names, ["--stdin", "--stdin-filename", "joined.js"], input="\n".join(lines), env={"LINT_JOINED": "1"})
    return [(*where[min(m.get("line", 1), len(where)) - 1], m["ruleId"] or "syntax", m["message"]) for f in found for m in f["messages"]]


def python(app):
    """The same from Ruff."""
    folders = [p for p in app["python"] if Path(p).exists()]
    if not folders:
        return []
    ruff = RUFF_HOME / "bin" / ("ruff.exe" if WINDOWS else "ruff")
    result = run([str(ruff), "check", "--isolated", "--no-cache", "--select", RUFF_RULES, "--output-format", "json", *folders])
    if result.returncode not in (0, 1):
        stop("Ruff could not run", result)
    root = Path.cwd().resolve()
    return [(Path(m["filename"]).resolve().relative_to(root).as_posix(), m["location"]["row"],
             "syntax" if m["code"] in (None, "invalid-syntax") else m["code"], m["message"]) for m in json.loads(result.stdout)]


def compare(findings, known):
    """(new, recorded, solved): a file with more findings of a rule than recorded shows all of them, because a count
    cannot say which one is new."""
    groups = collections.defaultdict(list)
    for finding in findings:
        groups[finding[0], finding[2]].append(finding)
    new, recorded = [], []
    for (file, rule), group in sorted(groups.items()):
        allowed = 0 if rule in ALWAYS else known.get(file, {}).get(rule, 0)
        (new if len(group) > allowed else recorded).extend(group)
    solved = sum(max(0, count - len(groups.get((file, rule), []))) for file, rules in known.items() for rule, count in rules.items())
    return new, recorded, solved


def record(findings):
    table = collections.defaultdict(collections.Counter)
    for file, _, rule, _ in findings:
        if rule not in ALWAYS:
            table[file][rule] += 1
    text = json.dumps({file: dict(sorted(table[file].items())) for file in sorted(table)}, indent=1)
    KNOWN.write_text(text + "\n", encoding="utf-8", newline="\n")


def show(findings):
    for file, line, rule, message in findings:
        print(f"    {file}:{line}  {message}  [{rule}]")


def main(argv):
    unknown = set(argv) - {"--list", "--record"}
    if unknown:
        sys.exit(f"Unknown option {' '.join(sorted(unknown))}. Use --list or --record.")
    if not CONFIG.is_file():
        sys.exit(f"No {CONFIG} here. Run this from the app's folder; what goes in it: app-standards README, Lint.")
    settings = json.loads(CONFIG.read_text(encoding="utf-8"))
    wrong = set(settings) - set(DEFAULTS)
    if wrong:
        sys.exit(f"{CONFIG}: unknown name {', '.join(sorted(wrong))}. Known: {', '.join(DEFAULTS)}.")
    app = {**DEFAULTS, **settings}
    install()
    findings = javascript(app) + python(app)
    if "--record" in argv:
        record(findings)
        print(f"  recorded in {KNOWN.as_posix()}")
    known = json.loads(KNOWN.read_text(encoding="utf-8")) if KNOWN.is_file() else {}
    new, recorded, solved = compare(findings, known)
    if "--list" in argv:
        show(recorded)
    totals = collections.Counter(rule for _, _, rule, _ in recorded)
    if totals:
        print("  known " + ", ".join(f"{count} {rule}" for rule, count in totals.most_common()))
    if solved:
        print(f"  note  {solved} recorded findings are solved: run with --record, so they cannot come back")
    show(new)
    print(f"  FAIL  lint: {len(new)} findings in places with something new" if new else "  ok    lint: nothing new")
    return 1 if new else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
