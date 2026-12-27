# Offline, updates, speed, reminders and sync

Part of the phone standard, `mobile.md` (one folder up): read it when stored data, sync, `sw.js`, the manifest, start-up, speed or reminders change. A § number without a file name means a section of
`mobile.md`; its heading there says which file holds it.

## 7. Offline, install and updates

- **Works offline:** a service worker with a cache name to bump. Fetch **network first with `cache: "no-cache"`**
  (GitHub Pages lets browsers keep files for 10 minutes; without it a phone mixes new HTML with old JS), and fall
  back to the saved copy when offline or when the site answers with an error. A list of every app file
  (`APP_FILES`) is saved at install, so even a screen never opened before works offline; a unit test fails when a new
  JS file is missing from the list. [auto]
- **An app deletes only its own saved copies.** Saved copies (`caches`), `localStorage` and "clear site data" belong to
  the web address, so all apps under `tusov-home.github.io` share them. Every cache name starts with the app's own
  prefix (`kitchen-app-`, `household-budget-`), and clean-up (in `activate`, and in an update button) touches only
  names with that prefix. Until 22/12/2026 Kitchen and Budgeting each removed the other's copy, and the other app then
  did not open without internet. [auto]
- **Everything the service worker hands out says "ask again"** (`Cache-Control: no-cache` on the answer). Chrome also
  keeps scripts in its own memory and trusts GitHub's 10 minutes: a reload in the same tab can then run an old file
  without asking the worker, even right after an update (Part Coach 3.1.13). [auto]
- **Installs to the home screen:** `manifest.webmanifest` with name, short name, 192 and 512 px icons (plus a
  maskable one), `display: standalone`, theme and background colours. Offer installing once, in Settings. [auto]
- **Keeps its data:** call `navigator.storage.persist()` once there is data worth keeping. Backup to a file from the
  first version, and a test that restores a backup made by the previous version. iPhone users get a note to add the
  app to the Home Screen (Safari deletes site data after ~7 days without use otherwise). [auto]
- **Update banner:** compare the deployed version with the running one (MAJOR.MINOR.PATCH, compared as numbers); show
  "New version · Reload" and never reload by itself while the user is typing. [auto]
- **What's new:** after an update, one short line or card says what changed for the user (from the CHANGELOG's first
  bullet), once. [auto]
- **Rollback:** a bad release is undone by reverting the commit and releasing it as a *new, higher* version (phones
  only move forward). Write it in the repo's CLAUDE.md. [—]
- **Fast start:** usable within **1 s** on a mid-range Android phone when installed (test with 4× CPU slowdown).
  A start screen counts: it must be gone within the same second (a greeting may stay longer once a day, as in
  Kitchen). No layout jumps after the first paint (CLS under 0.1). No frameworks, self-hosted fonts in WOFF2 (max 3 weights),
  pictures in WebP, nothing loaded from other sites. Large or rare screens can load their module on first use. [auto]
- **Stays fast with years of data:** a test with 2 years of made-up records (thousands of rows, the app's
  `tests/bigdata.js`) keeps every screen usable within the same limits; long lists draw what is visible or page in
  steps. Lesson from Budgeting: a screen that asks the store for the same kind of record once per row gets slow
  with years of data; keep records of one type ready (cached until the next change). [auto]
- **How speed is measured** (shared checks): 4× slower CPU through Chrome DevTools; cold starts from the saved
  copy (the service worker), median of three; page switches from setting the address until the next frame; taps
  with the browser's Event Timing (the same numbers Chrome reports as INP; under 16 ms is not recorded and counts as
  fast). Only the date is shifted for test data; Playwright's fake clock would also fake the timers being measured.
- **Share in:** where the app reads files (bank statements, recipes), add a share target or file handler to the
  manifest, so Android's share sheet can send the file straight to the app (Budgeting does this). [phone]

## 8. Reminders outside the app

- An app with a weekly or monthly routine **reminds without being opened**. Simplest and private: Settings offers
  "Add a weekly reminder to my calendar" (an `.ics` file with a repeating event and a link back to the page).
  Push notifications need a small server and a privacy note; only with a clear Yes and a way to turn them off. [phone]
- Never more than one reminder per routine step; a reminder links to the exact page (`#buys`). [—]

## 10. Two phones and sync

- **Local-first:** every change is saved on the phone at once and synced later (Google Sheet through Apps Script).
  The app works fully without a connection. [auto]
- Records carry `id`, `updatedAt` and `by`; the newer change wins; maps of timestamped entries merge entry by entry;
  deletions are kept as `deleted` markers so they reach the other phone. [auto]
- **When both changed the same thing,** the one that lost is not silently gone: the screen says "Kristiina changed
  this too; hers is newer" with a way to put yours back, where it matters (money amounts, approvals). [auto]
- **Never rename a storage key or field without a migration.** Old data must keep loading; keep a fixture of the
  oldest format still in use and a test that loads it. [auto]
- **Stored data belongs to the web address** (its domain). Moving an app to another GitHub account or a custom domain
  gives everyone an empty app; a new path on the same domain keeps the data, but breaks links and home screen icons,
  because GitHub Pages does not redirect. Decide the address before sharing an app (Part Coach, 17/12/2026). [—]
- Device-only data (imported statements, timers, settings for this phone, error log, form draft) is named as such in
  the code and in the Privacy section, and never goes into the shared Sheet or a backup. [auto]
- A change to `apps-script/Code.gs` must be said clearly: Tõnis pastes it by hand. [—]
