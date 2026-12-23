---
title: "Vibe Coding Security Checklist: 7 Tests to Run Before You Launch"
description: "Seven security checks for an app you built with AI, each with a command or a test you can do yourself in an afternoon, plus what the studies found."
author: oceanofanything
date: 2026-08-19
categories: [Vibe Coding, AI, cybersecurity]
tags: [Claude Code, AI safety, vibe coding, ai coding tools]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-08-19-indie-hacker-vibe-coding-security-checklist-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-08-19-indie-hacker-vibe-coding-security-checklist-images@main/cover-v2-800w.webp
  alt: "One door with six locks labelled secrets, auth, input, defaults, packages and logging: vibe-coding security"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---

> **In short:** most of the damage comes from a few gaps. One user can open another user's data, secret keys end up in the code or in git history, and database tables are left open. Test those three first. All seven checks below take an afternoon, and you don't need a security background.
{: .prompt-tip }

You described an app to Lovable, Bolt, Replit or Claude Code, and it works. An app can work perfectly and still show every customer's data to anyone who asks, and nothing on the screen will tell you. These are the checks to run before you share the link. For what these builders cost and which jobs suit them, see [vibe coding for small teams](/posts/vibe-coding-small-teams-custom-apps-2026/).

## What the studies found

- **Escape tested about 1,400 public apps** made with tools like Lovable, Base44 and Create.xyz in 2025. [It found](https://escape.tech/blog/methodology-how-we-discovered-vulnerabilities-apps-built-with-vibe-coding/) nearly 2,000 high-impact security issues, more than 400 exposed secrets, and 175 cases of exposed personal information. Most of the apps came from Lovable, so the numbers don't compare one builder with another.
- **AI-assisted code leaks more secrets.** GitGuardian found a secret in [3.2% of commits made with Claude Code](https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/), against 1.5% of all public commits on GitHub.
- **The builder itself can have a hole.** In July 2025 [Wiz found](https://www.wiz.io/blog/critical-vulnerability-base44) that anyone could register for private apps made with Base44, using only an app ID that was visible in the web address. Wix, which owns Base44, fixed it within a day and said it saw no sign of abuse.

None of these are new kinds of bugs. They get through because nobody asked the AI to check for them, and the app looks finished.

## 1. Can one user open another user's data?

This is the most important test. Broken access control is number one in the [OWASP Top 10](https://top10.owasp.org/2025/), the standard list of web app risks.

1. Create two accounts, A and B. Add a record in each, such as an invoice or a note.
2. Log in as A, open the record and note its ID. It's usually in the web address.
3. Log in as B in a private window, and put A's ID in the address.
4. Do the same with the request behind the page. In the browser's developer tools, open the Network tab, right-click the request and choose "Copy as cURL". Change the ID and run it in a terminal.

B should get an error every time. If B sees A's record, the app checks that you're logged in but not that the record is yours. Hiding a button doesn't fix this, because the request still works. The fix belongs on the server, in every route that takes an ID. OWASP has a [guide to authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) you can give to your AI tool.

## 2. Is your database open to the public?

Many builders use Supabase, where the browser talks to the database directly. The key in your page is meant to be public. What protects the data is a setting called Row Level Security. Supabase says to [turn it on for every table the browser can reach](https://supabase.com/docs/guides/database/postgres/row-level-security), because a table without it can be read and changed by any role that has been given access to it.

Copy the project address and the public key from your page's network requests, then ask for a table without logging in:

```shell
curl "https://YOUR-PROJECT.supabase.co/rest/v1/YOUR_TABLE?select=*&limit=3" \
  -H "apikey: YOUR_PUBLIC_KEY"
```

An empty list or an error is what you want for private data. If rows come back, anyone can read them. Repeat it for each table that holds user data. If you use Firebase or another service, look up its security rules and run the same kind of test.

## 3. Are there secrets in your code or its history?

Adding `.env` to `.gitignore` doesn't remove a file you've already committed. This shows every commit that touched it:

```shell
git log --all --oneline -- .env
```

No output means it was never committed. If you see even one line, treat every key in that file as leaked.

Then scan the whole history with [gitleaks](https://github.com/gitleaks/gitleaks), a free scanner:

```shell
gitleaks git -v
```

Gitleaks now only gets security fixes, and its author is working on a successor called Betterleaks, but it still does this job.

Last, open your live site, view the page's JavaScript files, and search them for `sk-`, `secret` and `service_role`. Anything sent to the browser is public. Calls to paid APIs belong in a small server function that holds the key.

If you find a leaked key, **replace it with a new one first** and clean up second. Deleting it from the code doesn't stop someone who has already copied it. Do the same for any key you've pasted into an AI chat.

## 4. Does user input reach the database or the page unchecked?

Search the code for these:

- **Database queries built by joining text**, such as `"SELECT * FROM users WHERE id = " + id`. They should [pass values as parameters](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) instead.
- **`dangerouslySetInnerHTML`** in React, or `innerHTML` in plain JavaScript. If the text comes from a user, they could run code in other people's browsers.
- **File uploads** where only the form checks the type and size. The server has to check as well.

A quick test: put `<b>test</b>` in every text box and see how it's displayed later. If the word shows up in bold, the page is treating user text as code.

## 5. Do the packages it chose really exist?

AI models sometimes invent package names. In a [study of 576,000 code samples](https://arxiv.org/abs/2406.10279) from 16 models, 19.7% of the packages they named didn't exist. An attacker can register one of those names and wait for people to install it. The rate was much lower for commercial models (5.2%) than for open ones (21.7%), and the study was first published in 2024, so today's models may do better.

Before you install a package you don't know, look it up:

```shell
npm view PACKAGE name time.created version repository.url
```

An "E404" error means it doesn't exist. Be careful with one that was created last week or has no source code link. Then run `npm audit` to list the known security holes in what you already use.

## 6. Were the development settings left on?

- **Error pages.** Open an address that doesn't exist and submit a broken form. You should see a plain message, not file paths and code.
- **Admin pages.** Log out and try `/admin`, `/dashboard` and `/api`. Each one should ask you to log in.
- **CORS.** Search for `Access-Control-Allow-Origin`. If it's `*` on a route that returns private data, limit it to your own domain.
- **Login attempts.** Enter a wrong password 20 times. If nothing slows you down, add a limit. Do the same for sign-up and password reset, or a bot can run up your email bill.

## 7. Would you notice an attack?

You need three things before launch:

1. **An error tracker**, so that you hear about failures before your users tell you.
2. **Logs without secrets in them.** Search the code for `console.log` and remove any that print passwords, tokens or whole requests.
3. **A spending limit** on every paid API and on your hosting.

Write down what you would do first if someone reported seeing another person's data. "Take the site offline and replace the keys" is a good enough plan for a small app.

## Let the AI do the first pass

Your coding tool can do some of the searching. Paste this in:

```text
List every API route in this project in a table. For each one, show: the file,
whether it requires login, whether it checks that the record belongs to the
current user, and the line that does the check. Write "MISSING" where there is
no check. Don't change any code yet.
```

Check the "yes" answers yourself. The model that forgot a check can also tell you it's there. Tests 1 and 2 are the proof, because they show what the live app really does.

## When a checklist isn't enough

Pay a developer or a security tester for a review if the app handles payments directly, health information, children's data, or anything your customers would be harmed by losing. An afternoon of tests finds the common mistakes. It doesn't prove the app is safe.

## FAQ

### Is vibe coding secure?

It can be, but not by default. The usual bugs are ordinary ones that a developer would look for. The risk is that the person launching the app doesn't know to look.

### What is the most common security problem in vibe-coded apps?

I haven't found a study that ranks them reliably. Test access control first: it tops the OWASP list, and one mistake there can expose everyone's data.

### Can I just ask the AI to make my app secure?

It helps, but a vague request gets a vague answer. Ask for one check at a time, then confirm the result on the live site.

### How often should I repeat these tests?

Run all seven before launch. After that, repeat tests 1 and 2 whenever you add a new page, table or API route, and test 5 when you add a package.

## Sources and corrections

I read the studies linked above on 23 December 2026. I ran the git and npm commands on a test project. The gitleaks and Supabase commands follow those tools' own documentation, and I haven't run them for this post.

An earlier version of this page had some of the figures wrong. It said Escape had scanned 5,600 apps: that's how many it collected, and it tested about 1,400. It also compared GitGuardian's 3.2% with "human-only" commits, when the 1.5% covers all public commits.
