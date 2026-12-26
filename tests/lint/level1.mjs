// Level 1 lint rules: true for every app and tool (how-i-build §4, §5, §7b). Run through ../lint.py.
// A rule for one platform or one app does not belong here: see "Lint" in the README of app-standards.
import globals from 'globals';
import own from './own-rules.mjs';

const app = JSON.parse(process.env.LINT_APP);   // the app's tests/lint.json, passed on by lint.py
const names = (list) => Object.fromEntries(list.map((name) => [name, 'readonly']));
const PAGE = ['document', 'window', 'navigator', 'location'];
const STORES = ['localStorage', 'sessionStorage', 'indexedDB'];
// files the build joins into one script share their names: names are checked in the joined text (LINT_JOINED), the rest per file
const joined = app.joined.flatMap((group) => group.files);
const inOne = { sourceType: 'script', parserOptions: { ecmaFeatures: { globalReturn: true } } };
const NAMES = ['no-undef', 'no-const-assign', 'no-func-assign', 'no-redeclare'];
const UNUSED = ['error', { args: 'none', caughtErrors: 'none', ignoreRestSiblings: true }];
const code = [...app.js, ...app.pages.map((page) => `${page}/*.mjs`)];

const storeWords = 'Only the storage module touches the device storage (how-i-build §4).';
const LIB = 'lib/ is pure logic, without the page (how-i-build §4).';
const ban = (list, message) => list.map((name) => ({ name, message }));
const banOnWindow = (list, message) => list.map((property) => ({ object: 'window', property, message }));

/** The page's own <script type="module">, with empty lines above it, so the line numbers match the .html file. */
const pageScript = {
  preprocess(text) {
    const open = /<script type="module">/.exec(text);
    if (!open) return [];
    const start = open.index + open[0].length;
    const above = '\n'.repeat(text.slice(0, start).split('\n').length - 1);
    return [{ text: above + text.slice(start, text.indexOf('</script>', start)), filename: 'page.mjs' }];
  },
  postprocess: (lists) => lists.flat(),
};

const joinedText = [{
  files: ['joined.js'],
  languageOptions: { ecmaVersion: 2024, ...inOne, globals: { ...globals.browser, ...names(app.globals) } },
  rules: { ...Object.fromEntries(NAMES.map((rule) => [rule, 'error'])), 'no-unused-vars': UNUSED },
}];

export default process.env.LINT_JOINED ? joinedText : [
  { linterOptions: { reportUnusedDisableDirectives: 'error' } },
  { files: app.pages.length ? app.pages : ['no-page'], plugins: { own: { processors: { page: pageScript } } }, processor: 'own/page' },
  {
    files: code,
    plugins: { how: own },
    languageOptions: {
      ecmaVersion: 2024,
      sourceType: 'module',
      globals: { ...globals.browser, ...names(app.globals) },
    },
    rules: {
      // always an error, never recorded as known (ALWAYS in lint.py)
      'no-undef': 'error',
      'no-const-assign': 'error',
      'no-import-assign': 'error',
      'no-func-assign': 'error',
      'no-dupe-args': 'error',
      'no-unreachable': 'error',
      // today's findings are recorded per app, new ones fail
      'no-dupe-keys': 'error',
      'how/no-hidden-error': 'error',
      'how/no-code-in-comment': 'error',
      'no-unused-vars': UNUSED,
      'no-restricted-globals': ['error', ...ban(STORES, storeWords)],
      'no-restricted-properties': ['error', ...banOnWindow(STORES, storeWords)],
      'no-alert': 'error',
      'max-lines': ['error', { max: 600 }],
    },
  },
  {
    files: ['**/lib/**'],   // pure logic: no page and no storage
    rules: { 'no-restricted-globals': ['error', ...ban([...PAGE, ...STORES], LIB)] },
  },
  ...(app.scripts.length ? [{   // a plain script cannot export: it puts its functions on window (window.STM), so that is fine
    files: app.scripts.map((script) => ['**/lib/**', script]),
    rules: {
      'no-restricted-globals': ['error', ...ban([...PAGE, ...STORES].filter((name) => name !== 'window'), LIB)],
      'no-restricted-properties': ['error', ...banOnWindow([...PAGE, ...STORES], LIB)],
    },
  }] : []),
  ...(app.storage.length ? [{
    files: app.storage,     // the files that may touch the device storage
    rules: { 'no-restricted-globals': 'off', 'no-restricted-properties': 'off' },
  }] : []),
  ...(app.scripts.length ? [{ files: app.scripts, languageOptions: { sourceType: 'script' } }] : []),
  ...(joined.length ? [{
    files: joined,
    languageOptions: inOne,
    rules: Object.fromEntries([...NAMES, 'no-unused-vars'].map((rule) => [rule, 'off'])),
  }] : []),
  ...(app.workers.length ? [{ files: app.workers, languageOptions: { sourceType: 'script', globals: globals.serviceworker } }] : []),
];
