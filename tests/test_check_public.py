"""Tests for check_public.py, each in a small git folder of its own:  python3 tests/test_check_public.py

The examples are put together from pieces, so this file has nothing in it that the check itself would stop.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

CHECK = Path(__file__).resolve().parent / "check_public.py"
failed = []


def run(files, allow="", then=None):
    """Put the files in a git folder that knows an empty origin/main; then = files of a second commit."""
    with tempfile.TemporaryDirectory() as folder:
        def git(*args):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", *args],
                           cwd=folder, check=True, capture_output=True)
        git("init", "-q", "-b", "main")
        git("commit", "-q", "--allow-empty", "-m", "start")
        git("update-ref", "refs/remotes/origin/main", "HEAD")
        for step in (files, then or {}):
            for name, text in step.items():
                path = Path(folder) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            if allow:
                (Path(folder) / "tests").mkdir(exist_ok=True)
                (Path(folder) / "tests/public-check.allow").write_text(allow, encoding="utf-8")
            git("add", "-A")
            git("commit", "-q", "--allow-empty", "-m", "step")
        r = subprocess.run([sys.executable, str(CHECK)], cwd=folder, capture_output=True, text=True)
        return r.returncode, r.stdout


def expect(name, stopped, files, word="", **more):
    code, out = run(files, **more)
    ok = code == (1 if stopped else 0) and word in out
    print(("  ok   " if ok else "  FAIL ") + name)
    if not ok:
        failed.append(name)
        print(out)
    return out


IBAN = "DE89" + "3704 0044 0532 0130 00".replace(" ", "")  # the textbook example, its check digits are right
expect("an Estonian address", True, {"a.js": "party: '" + "METSA TN" + " 12A KÜ'"}, "a street address")
expect("a German address", True, {"a.md": "Lives at " + "Lindenstraße" + " 5"}, "a street address")
expect("a bank account with right check digits", True, {"a.csv": IBAN}, "a bank account")
expect("a made-up bank account passes", False, {"a.csv": "EE001234567890123456"})
expect("a phone number", True, {"a.md": "Call +372" + " 5123 4567"}, "a phone number")
expect("an e-mail address", True, {"a.md": "someone" + "@" + "mail.ee"}, "an e-mail address")
expect("example.com passes", False, {"a.md": "someone@example.com"})
expect("a key", True, {"a.js": "gh" + "p_" + "a1" * 18}, "a key")
expect("a sync address", True, {"a.js": "https://script.google.com/macros/s/" + "AKfy" + "x" * 40}, "a private link")
expect("ordinary code and amounts pass", False, {"a.js": "const a = 12345678901; // 45,00 € on 05/11/2026, tee 3 cups, version 3.1.10"})
expect("an allowed example passes", False, {"a.js": "NÄITE TN" + " 1"}, allow="# made up\nNäite tn\n")
expect("a file of other people's code is not read", False, {"lib/x.min.js": "me" + "@" + "mail.ee"}, allow="file: lib/*.min.js\n")
expect("added and removed again before the push", True, {"a.md": "Metsa" + " tn 12"}, "commit ", then={"a.md": "gone"})
out = expect("the hit is not shown in full", True, {"a.md": "+49" + " 30 1234567"})
if "1234567" in out:
    failed.append("the log shows the number")
print("\nAll checks passed." if not failed else "\nFailed: " + ", ".join(failed))
sys.exit(1 if failed else 0)
