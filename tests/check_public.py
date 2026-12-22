#!/usr/bin/env python3
"""Private-data check for the public repos (how-i-build §5, mobile.md §12): stops real addresses, accounts, phone
numbers, e-mail addresses, personal codes and keys before they are published.

    python3 ../app-standards/tests/check_public.py     from the app's folder

It reads every file git tracks, and every line and message in commits that are not on GitHub yet: a line that is
added and removed again before the push still ends up in the public history. Run it BEFORE each push; the GitHub
Action (publish-app.yml) runs it again and then stops the publish, but by that time the data is already on GitHub.

Made-up examples and things that are public on purpose go into tests/public-check.allow in the app, one per line:
    Näite tn                 a hit that contains this text is fine (case does not matter)
    file: lib/*.min.js       files like this are not read (only for other people's code)
    # why it is allowed
A hit shows the file, the line and the first 4 characters only, because the logs of a public repo are public too.
It finds patterns, not meaning: a bare street or a person's name gets through, so still read your own diff.
"""
import fnmatch
import re
import subprocess
import sys
from pathlib import Path

ALLOW_FILE = Path("tests/public-check.allow")
UP = "A-ZÄÖÜÕŠŽÅ"
LOW = "a-zäöüõšžåß"


def valid_iban(text):
    s = re.sub(r"\s", "", text).upper()
    return int("".join(str(int(c, 36)) for c in s[4:] + s[:4])) % 97 == 1


def valid_personal_code(text):
    """Estonian personal code: sex and century, birth date, serial number and a check digit."""
    d = [int(c) for c in text]
    if not (1 <= d[0] <= 6 and 1 <= int(text[3:5]) <= 12 and 1 <= int(text[5:7]) <= 31):
        return False
    for weights in ((1, 2, 3, 4, 5, 6, 7, 8, 9, 1), (3, 4, 5, 6, 7, 8, 9, 1, 2, 3)):
        rest = sum(a * b for a, b in zip(d, weights)) % 11
        if rest < 10:
            return rest == d[10]
    return d[10] == 0


# (what it is, pattern, extra test or None). Made-up bank accounts pass by themselves: their check digits are wrong.
RULES = [
    ("a street address", re.compile(rf"\b[{UP}][{UP}{LOW}-]+ (?:tn|TN|tänav|TÄNAV|pst|PST|mnt|MNT)\.? ?\d+", 0), None),
    ("a street address", re.compile(rf"\b[{UP}][{LOW}-]*(?:straße|strasse|str\.|allee|platz|damm|gatan|vägen|gränd) \d+"), None),
    ("a bank account", re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}(?: ?[A-Z0-9]{1,3})?\b"), valid_iban),
    ("a personal code", re.compile(r"(?<![\w.-])\d{11}(?![\w.-])"), valid_personal_code),
    ("a phone number", re.compile(r"(?<![\w+])\+[1-9]\d{0,2}[ -]?\(?\d(?:[ ()-]?\d){6,11}\b"), None),
    ("an e-mail address", re.compile(r"\b[\w.+-]+@(?!example\.|users\.noreply\.github\.com|anthropic\.com)[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}\b", re.I), None),
    ("a key", re.compile(r"AIza[\w-]{30,}|gh[pousr]_\w{30,}|github_pat_\w{30,}|sk-[\w-]{24,}|-----BEGIN [A-Z ]*PRIVATE KEY"), None),
    ("a private link", re.compile(r"script\.google\.com/macros/s/[\w-]{30,}|docs\.google\.com/\w+/d/[\w-]{25,}|dropbox\.com/scl/f[io]/[\w-]{12,}"), None),
]


def git(*args):
    out = subprocess.run(["git", *args], capture_output=True)
    return out.stdout.decode("utf-8", "replace").splitlines() if out.returncode == 0 else []


def read_allow():
    texts, files = [], []
    if ALLOW_FILE.is_file():
        for line in ALLOW_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("file:"):
                files.append(line[5:].strip())
            elif line and not line.startswith("#"):
                texts.append(line.lower())
    return texts, files


def lines_to_check(skip_files):
    """(where, text) for every tracked line, then for every line and message of commits that are not on GitHub yet."""
    skipped = lambda name: any(fnmatch.fnmatch(name, pattern) for pattern in skip_files)
    for name in git("ls-files"):
        if skipped(name) or not Path(name).is_file():
            continue
        try:
            text = Path(name).read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # pictures, sounds, fonts
        for i, line in enumerate(text.splitlines(), 1):
            yield f"{name}:{i}", line
    commit = name = ""
    for line in git("log", "origin/main..HEAD", "-p", "--no-color", "--format=@@commit %h%n@@message %B"):
        if line.startswith("@@commit "):
            commit, name = line[9:], "message"
        elif line.startswith("+++ "):
            name = line[6:]
        elif name == "message" or (line.startswith("+") and not skipped(name)):
            yield f"commit {commit}, {name}", line


def check():
    allowed, skip_files = read_allow()
    hits = {}
    for where, line in lines_to_check(skip_files):
        for what, pattern, extra in RULES:
            for m in pattern.finditer(line):
                found = m.group(0)
                # the words around it count too: the allowed text "Näite tn" also covers its house numbers
                if (extra and not extra(found)) or any(a in line[max(0, m.start() - 40):m.end() + 40].lower() for a in allowed):
                    continue
                hits.setdefault((where, what, found[:4]), None)
    return list(hits)


def main():
    if not git("rev-parse", "--show-toplevel"):
        print("private-data check: run it inside the app's git folder")
        return 2
    hits = check()
    if not hits:
        print("private-data check: nothing found")
        return 0
    print("private-data check: FAILED, this must not be published")
    for where, what, start in hits:
        print(f"  {where}: looks like {what} ({start}…)")
    print("Replace it with something made up. In a commit that is not pushed yet: change the commit too (git commit --amend).\n"
          f"Made up already, or public on purpose? Add it to {ALLOW_FILE} with the reason.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
