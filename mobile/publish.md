# Publishing

Part of the phone standard, `mobile.md` (one folder up): read it before the first push of a session. A § number without a file name means a section of
`mobile.md`; its heading there says which file holds it.

## 15. Publishing: quick tests first, all tests after (chosen 22/12/2026)

Every push to `main` starts the app's `.github/workflows/publish.yml`, a short file that calls the one shared copy,
`.github/workflows/publish-app.yml` in `tusov-home/app-standards`:

| Step | What | Red means |
|---|---|---|
| 1 Quick tests | `check_public.py`, unit tests, the app starts and every page shows something | nothing was published |
| 2 Publish | GitHub Pages, only the newest commit on `main` | the old version stays online |
| 3 All other tests | side by side, each on its own machine | **it is live and something is broken:** fix it or roll back before anything else |

- **Before every push, here:** `python3 ../app-standards/tests/check_public.py`, the unit tests and the tests of the
  screens the change touches. The rest runs on GitHub.
- **Saved data, sync, `sw.js`, `Code.gs` or a big change:** push to the branch `try-next` first
  (`git push --force origin HEAD:try-next`). All tests run there and nothing is published. Green: the same commit goes
  to `main`. Always this one branch, overwritten each time: a claude.ai session cannot delete branches on GitHub.
  Other finished `try-…` branches: `tidy-branches.yml` (app-standards) deletes them where a repo calls it.
- **After a push:** `gh run list -R <repo> --commit "$(git rev-parse HEAD)"`, then `gh run view <id> --json jobs`. Say
  when steps 1 and 2 are green ("live"), and give the result of step 3 before the session ends.
- **A step 3 test that fails only sometimes** is a finding (how-i-build §7c), never a reason to press "Re-run" and go on.
- **"2 Publish" red with "No artifacts named github-pages":** GitHub did not see its own package yet (twice on
  22/12/2026; since then the job waits 20 s first). If it still happens, start a new run: `gh workflow run publish.yml -R <repo> --ref main`. "Re-run" can never work here: it adds a second package to the same
  run and stops with "Multiple artifacts".
- **Stopped by the clock:** look at the log which step was running. The limits count for the tests alone (since 22/12/2026), so a
  stopped test step hangs; a slow "Get the test browser" is GitHub's bad day, and only then "Re-run failed jobs" is right.
- Pages setting of each app: *Settings → Pages → Source:* **GitHub Actions**. "Deploy from a branch" publishes
  without waiting for any test; "None" takes the site down.
- A change to `publish-app.yml` reaches every app: try it on a `try-…` branch of one app first.
