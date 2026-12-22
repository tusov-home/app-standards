"""Finds tests that look before the page is drawn (mobile.md §14):

    python3 ../app-standards/tests/slow_draw.py 25 tests/app.spec.py [its own arguments]

The address (#month) changes at once, the page is drawn a moment later. On a fast computer a test that reads the page
in between nearly always gets away with it; on GitHub's machines it fails now and then. This runs a Playwright test
with every 'hashchange' handler the given number of milliseconds late, so such a check fails every time. Fix the test:
wait for something on the new page (its heading), not for the address. Tests with fixed waits need a small number.
"""
import os
import runpy
import sys

from playwright.sync_api import Browser

if len(sys.argv) < 3:
    sys.exit(__doc__)
late, script = int(sys.argv[1]), sys.argv[2]
sys.argv = sys.argv[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
new_context = Browser.new_context


def slow_context(self, *args, **kwargs):
    ctx = new_context(self, *args, **kwargs)
    ctx.add_init_script("""(() => { const add = window.addEventListener.bind(window);
        window.addEventListener = (type, run, options) =>
          add(type, type === 'hashchange' ? (e) => setTimeout(() => run(e), %d) : run, options); })()""" % late)
    return ctx


Browser.new_context = slow_context
runpy.run_path(script, run_name="__main__")
