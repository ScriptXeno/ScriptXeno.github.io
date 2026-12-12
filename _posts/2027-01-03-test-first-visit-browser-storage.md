---
title: "Test the first visit, not just the demo: a browser storage checklist for coding agents"
seo_title: "Test the First Visit: Browser Storage Checks for Coding Agents"
description: "A reproducible Playwright lab shows how a populated browser hides a first-visit crash, and how to test empty, returning and unreadable saved state separately."
author: zuchhuang
guest: true
date: 2027-01-03 09:00:00 +0530
categories: [AI Agents, Developer Platforms]
tags: [ai agents, browser automation, developer-tools, debugging, playwright, testing, localstorage]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-03-test-first-visit-browser-storage-images@main/2027-01-03-test-first-visit-browser-storage.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-03-test-first-visit-browser-storage-images@main/thumb-800w.webp
  alt: "Five Playwright test cases for browser storage: returning visitor, first visit with the old code failing, first visit fixed, malformed JSON and old schema"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---

When a coding agent implements a feature and then opens it in the same browser it has been using all afternoon, it's easy to mistake a successful demo for a successful first visit. The browser might already have the one piece of data that makes a broken initialization function work. A new user has no such data. The bug does not require a slow network, a failed deployment, or a complicated framework. It can come from a single call to `localStorage.getItem()`.

Here is a small, deliberately broken task-list app and a set of browser checks that expose that difference. I ran all five cases on December 11, 2026 with Playwright 1.65.2 against local Chrome 158.0.8127.108 and separately against a dedicated remote Chrome 158.0.8127.88. Both runs returned the same assertions and visible messages. This is a controlled synthetic experiment, not a report of a customer incident or a browser-provider performance comparison. You can run the entire exercise on your own computer.

> *Guest post by Zuch Huang, who works on Cloudbrowser. ScriptXeno read through the test script and edited for house style.*

## One successful demo tells you less than you think

Suppose the current version of a task list retrieves and displays saved tasks like this:

```js
const tasks = JSON.parse(localStorage.getItem('demo-tasks-v2'));
const labels = tasks.map(task => task);
```

This appears to work as soon as storage contains the text `["Existing task"]`. But `getItem()` returns JavaScript `null` when the key does not exist. Parsing that value gives `null`, not an empty array, so the second line throws. A newly opened page might show its static title and button while the script silently fails to populate the list.

There are two separate contracts here. The UI needs an array, but the browser storage operation returns a string or `null`. A robust startup routine has to translate between them, check whether a saved value has the expected shape, and choose what a user sees in each situation. The successful demo only exercises one translation: a valid stored string becoming an array.

This matters particularly during agent-assisted development. If the agent adds one task, reloads, tweaks the styling, reloads again and decides the feature is done, it has never checked the missing-key path in that workflow. In the next task, a persistent desktop may retain that fixture state. Reusing it is convenient when the test is explicitly about returning visitors; it is the wrong setup when the question is what happens before the app has written its first record.

## Make browser state part of the test specification

For this exercise the application owns exactly one storage key. Identify the cases before asking the agent to run anything:

| Case | Initial storage value | Required observation |
| --- | --- | --- |
| Returning visitor | Valid JSON array of strings | Show the saved tasks and allow adding new ones. |
| First visit | Key absent, not the string `"null"` | Show an explicit empty state and a usable Add task action. |
| First save then reload | Key absent, then a deliberate task addition | Reload shows exactly the task that was added. |
| Unreadable value | A malformed JSON string | Show a recovery state and preserve the original string. |
| Previous schema | An object rather than an array | Preserve the original value and make the incompatibility visible. |

Those last two rows should not be treated as synonyms for an empty list. Missing data is an ordinary first-visit condition. Data that exists but cannot be interpreted by this version deserves a different response. A generic `catch { return []; }` could appear to fix the blank page while introducing a data-loss bug: if the app saves the replacement array, it can overwrite the old data before a recovery or migration step has a chance to inspect it.

In the proposed correction, the editor is disabled for unreadable data. A real application needs a clear recovery workflow, perhaps allowing the user to export the original data or offering a validated migration from a known schema. The small fixture only preserves the value and displays a recovery message. It does not implement export, schema migration, storage quota handling or recovery from blocked browser storage.

## Run the five cases with Playwright

Use Node.js and an installed Google Chrome. In a clean project directory:

```bash
npm init -y
npm install --save-dev playwright@1.65.2
```

Save the following as `first-visit.cjs`. The script serves an inert HTML document through Playwright's request routing at a non-resolving example origin. It does not require an internet service or a localhost web server. Every case starts in its own browser context, so no personal browser profile, existing site, or customer data is involved.

```js
const { chromium } = require(process.env.PLAYWRIGHT_MODULE_PATH || 'playwright');
const assert = require('node:assert/strict');
const ORIGIN = 'https://first-visit-fixture.invalid';
const key = 'demo-tasks-v2';
const html = (fixed) => `<!doctype html><meta charset="utf-8"><title>Task list</title>
<h1>Task list</h1><p id="message" role="status"></p><ul id="tasks"></ul>
<label for="task">New task</label><input id="task"><button id="add">Add task</button>
<script>
const key = ${JSON.stringify(key)};
const list = document.querySelector('#tasks');
const msg = document.querySelector('#message');
const input = document.querySelector('#task');
let tasks;
${fixed ? `const raw = localStorage.getItem(key);
try {
  const parsed = raw === null ? [] : JSON.parse(raw);
  if (!Array.isArray(parsed) || parsed.some(t => typeof t !== 'string')) throw new Error('Unexpected shape');
  tasks = parsed;
} catch {
  msg.textContent = 'Saved tasks cannot be read. Export or inspect the original value before resetting.';
  input.disabled = document.querySelector('#add').disabled = true;
}` : "tasks = JSON.parse(localStorage.getItem(key));"}
function render() {
  list.replaceChildren(...tasks.map(task => {
    const li = document.createElement('li'); li.textContent = task; return li;
  }));
  msg.textContent = tasks.length === 0 ? 'No tasks yet. Add a task.' : tasks.length + ' saved task(s).';
}
document.querySelector('#add').addEventListener('click', () => {
  if (!input.value.trim()) return;
  tasks.push(input.value.trim());
  localStorage.setItem(key, JSON.stringify(tasks)); input.value = ''; render();
});
${fixed ? 'if (tasks) render();' : 'render();'}
</script>`;
(async () => {
 const browser = process.env.CDP_URL
   ? await chromium.connectOverCDP(process.env.CDP_URL)
   : await chromium.launch({channel:'chrome',headless:true});
 const samples=[];
 async function check(label, seed, fixed, add=false) {
   const context=await browser.newContext();
   const page=await context.newPage();
   await context.route(ORIGIN+'/**', r=>r.fulfill({contentType:'text/html',body:html(fixed)}));
   if(seed!==undefined) {
      await page.goto(ORIGIN+'/seed');
      await page.evaluate(([key,seed])=>localStorage.setItem(key,seed),[key,seed]);
   }
   const pageErrors=[];
   page.on('pageerror',e=>pageErrors.push(e.message));
   await page.goto(ORIGIN+'/tasks');
   const read=async()=>({
     message: await page.locator('#message').textContent(),
     tasks: await page.locator('#tasks li').allTextContents(),
     canAdd: await page.locator('#add').isEnabled(),
     stored: await page.evaluate(key=>localStorage.getItem(key),key)
   });
   const initial=await read();
   let afterReload=null;
   if(add) {
     await page.locator('#task').fill('First task');
     await page.locator('#add').click();
     await page.reload();
     afterReload=await read();
   }
   samples.push({label,seed:seed??null,fixed,initial,afterReload,pageErrors});
   await context.close();
 }
 await check('seeded legacy app',JSON.stringify(['Existing task']),false);
 await check('new visitor legacy app',undefined,false);
 await check('new visitor corrected app',undefined,true,true);
 await check('malformed saved data corrected app','{not JSON',true);
 await check('old schema corrected app',JSON.stringify({tasks:['Old task']}),true);
 assert.deepEqual(samples[0].initial.tasks,['Existing task']);
 assert.equal(samples[0].pageErrors.length,0);
 assert.equal(samples[1].pageErrors.length,1);
 assert.equal(samples[1].initial.message,'');
 assert.equal(samples[1].initial.stored,null);
 assert.equal(samples[2].initial.message,'No tasks yet. Add a task.');
 assert.deepEqual(samples[2].afterReload.tasks,['First task']);
 assert.equal(samples[2].pageErrors.length,0);
 for (const row of samples.slice(3)) {
   assert.equal(row.initial.canAdd,false);
   assert.equal(row.initial.stored,row.seed);
   assert.equal(row.pageErrors.length,0);
 }
 console.log(JSON.stringify({browser:browser.version(),fixtureOrigin:ORIGIN,synthetic:true,samples},null,2));
 await browser.close();
})().catch(e=>{
  console.error(process.env.CDP_URL ? "Remote run failed (endpoint withheld)." : e);
  process.exitCode=1;
});
```

Run:

```bash
node first-visit.cjs
```

The script launches Chrome using the installed `chrome` channel rather than downloading a different browser. If Chrome is unavailable, install it before running the example, or adapt the script to use Playwright's packaged Chromium. It deliberately uses the same origin in each case, rather than inventing a new hostname for every fixture. The storage isolation comes from the fresh context. A second tab or a reload within the same context would not reset origin-local storage.

The setup step for a returning visitor first opens a page at the fixture origin and seeds the single key. Only the following navigation to `/tasks` is assessed. In a full end-to-end environment, setup might instead exercise the application through its UI or create state through an approved test fixture. The important distinction is that the seed belongs to a named test case. It must not be applied unconditionally to all tests.

The script will stop with a failing assertion if the observed behavior differs from the deliberately specified outcomes. It reports page errors in addition to DOM text, button state and the exact value in storage.

## What came out of the two runs

The measured results were as follows:

| Case | Initial UI | After save and reload | Page errors |
| --- | --- | --- | --- |
| Seeded legacy app | `1 saved task(s).` | Not exercised | 0 |
| New visitor, legacy app | Empty status text; Add task appears enabled | Not exercised | 1 |
| New visitor, corrected app | `No tasks yet. Add a task.` | `1 saved task(s).`, First task visible | 0 |
| Malformed data, corrected app | Recovery message; Add task disabled | Not exercised | 0 |
| Old schema, corrected app | Recovery message; Add task disabled | Not exercised | 0 |

The new-visitor run of the legacy app produced this JavaScript error:

```text
Cannot read properties of null (reading 'map')
```

The corrected new-visitor run began with the key still absent, meaning the UI didn't have to create storage just to show an empty state. Following the deliberate Add task action and reload, the saved text was exactly `["First task"]`. The two recovery-state cases ended with their original malformed and old-schema values unchanged.

I also ran the same test logic against a separate remote Chrome over its authorized CDP connection. That browser's outbound network was blocked and all fixture responses came from Playwright. The purpose was to cross-check the logic against a second actual browser environment, not to claim that a hosted browser is necessary or that running Chrome elsewhere fixes a frontend bug. The separate instance was deleted afterward. These results describe the two tested Chrome versions, not every browser engine or every storage policy.

## The three assertions that matter

A screenshot is useful evidence, but it can miss the difference between a page that displays a visually convincing shell and a working application. In this example the title and Add task button are present even when the script has thrown. When creating an automated or agent-driven test, ask for three kinds of evidence.

**First, assert the state that the user can see.** In a genuinely empty task list, assert a specific empty-state message and a useful action. Do not merely check that zero rows exist. Zero rows are compatible with both a correct empty state and a broken render. For the recovery path assert a different message and check that the user cannot accidentally add a task over data the app cannot interpret.

**Second, assert the absence or presence of the record that caused the state.** The fixture checks the return value of `localStorage.getItem(key)`, including strict `null` for absence. It checks the saved value after a real addition, and checks that an incompatible value remains unchanged. Do not log all the storage for a real site; it may contain sensitive data. Inspect only the fixture keys you own and use synthetic values in test artifacts.

**Third, capture uncaught page errors before the measured navigation.** The error handler in the fixture is installed before loading the task page. That provides a diagnosis for the blank UI. In a larger app, a page error may be unrelated to the specific feature and a test might have an agreed allowlist of known failures, but it should never quietly discard every error. Distinguish errors from console warnings and from the visible behavior you need to verify.

Together these assertions create a small causal chain: an initial storage value, the observed UI, and the resulting saved value. They are much easier for a reviewer to evaluate than an instruction like “test the page and tell me whether it is good.”

## Choose a fresh context or a retained profile on purpose

The script uses `browser.newContext()` for every case, including an existing remote connection. A different approach is to open a fresh test profile and manually exercise the public staging app, useful when checking browser-level behavior outside an automated test runner. A separate test profile also helps keep browser history, extensions and existing login state out of the first-visit test.

A new page on its own is not the same thing. Two same-origin pages inside a single context share localStorage. That is desirable when you want to validate the returning-user experience but invalidates the assumption behind a fresh-visitor test. Conversely, deleting the old context before checking a migration erases the evidence of the very problem you need to solve.

For an app with an account backend, browser state and account state are independent test dimensions. A new browser context might still see a populated dashboard after signing in to a seeded account. Clearing the browser's storage cannot delete those server rows, and it is not a substitute for using a valid test account with no records. This fixture has no backend, so an absent storage key really is sufficient to establish its first-visit condition.

When you do use a browser that is managed somewhere else, the optional `CDP_URL` branch connects to an existing Chromium instance that you are authorized to control. It uses new contexts, not the browser's existing logged-in context, and closes each created context. Keep any authenticated endpoint out of source files, shell history, CI logs and screenshots. The endpoint is a control credential. Manage the external browser's lifetime separately. The error handler suppresses detailed remote failures rather than risk printing an endpoint; for iterative debugging, use the local fixture. The routing in this fixture is also intentional: the remote browser cannot normally see a developer's localhost just because Playwright is running on that developer's machine.

## A practical handoff for coding agents

For an agent implementing a storage-backed feature, include the state matrix in its task. Here is a compact review prompt that does not depend on any particular coding assistant:

> Run the task list in a fresh browser context with no seeded key. Record the visible status, the result of adding the first task and reloading, and any uncaught page errors. In a separate context seed a valid saved array and verify the returning-user state. In two more isolated contexts seed malformed JSON and the old object schema. Verify that the UI distinguishes both from a genuinely empty list and does not overwrite the original data. Only use synthetic values and our owned test origin. Report actual observed assertions, not just screenshots. Do not clear data from my everyday profile.

The explicit storage values make a review repeatable across people and coding agents. A human reviewer can also reproduce one case in a clean profile and check whether the words shown to a new visitor make sense. For a live public staging page, repeat the first-visit check independently of the agent's existing test profile and use only dummy data. Neither a new tab nor running the same seeded test twice establishes that a new visitor can succeed.

There are other failure modes this example intentionally leaves out, such as an exception from a browser that denies storage, quota exhaustion while saving, a multi-tab writer updating the value concurrently, or a schema migration that cannot preserve old data. Add those cases if the application actually faces those conditions. Do not mark the whole storage feature production-ready on the strength of these five tests alone.

The useful conclusion is modest: make the initial browser and account state an explicit input to a test. Keep clean, returning and migration cases separate. A persistent profile is valuable when continuity is the feature under test, but if an ordinary first visit is the feature, a demo that only works with already-populated storage has not passed the test.

## Sources and replication

- [MDN: Storage.getItem()](https://developer.mozilla.org/en-US/docs/Web/API/Storage/getItem)
- [Playwright: Browser contexts and isolation](https://playwright.dev/docs/browser-contexts)
- [Playwright: BrowserType.connectOverCDP](https://playwright.dev/docs/api/class-browsertype#browser-type-connect-over-cdp)

All observed results in the table are from the synthetic fixture above, run on December 11, 2026.

---

**About the author:** Zuch Huang works on Cloudbrowser, which supplied the second, disposable Chrome environment used in this lab. Its [browser-in-browser page](https://cloudbrowser.tv/browser-in-browser){:rel="nofollow"} demonstrates a hosted desktop you can open for manual public-page checks without installing another local browser; the local lab above does not require it. This article was drafted with AI assistance and the described cases were executed and checked against actual browser output.
