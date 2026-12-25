---
title: "How to Contribute to Open Source Without Coding: Real Tasks in 4 Small Tools"
seo_title: "Contribute to Open Source Without Coding: Real, Open Tasks"
description: "Six open tasks that need no code, ten that need only HTML, CSS or a text file, and one rule I wrote and tested as an example."
author: oceanofanything
date: 2027-01-07 09:00:00 +0530
categories: [Developer Platforms]
tags: [open-source, github]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-07-contribute-to-open-source-without-coding-images@main/2027-01-07-contribute-to-open-source-without-coding.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-07-contribute-to-open-source-without-coding-images@main/thumb-800w.webp
  alt: "A help wanted flyer stapled to a wooden pole, with tear-off strips reading Test on a Mac, Translate, Draw a cover, Write a rule, Write a guide and Light theme, one strip already torn off, beside the headline No code? You can still help"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: github-projects
---
> **In short:** you can help an open-source project by testing it on your computer, translating a page, trying it with a screen reader or writing down where you got stuck. Below are 16 open tasks of that kind in four small tools: six need no code at all, and ten need only HTML, CSS or a text file. Another 22 tasks are for programmers.
{: .prompt-tip }

Most advice on contributing without code stops at "fix a typo". This page lists tasks that are open, say what "done" means, and tell you how to test the result.

> Disclosure: these are our own tools. ShoutingToad, FussyBowerbird and CHERNOBYL belong to [N&D Co.](https://ndcompany.in), sysview is on my own GitHub account, and both work with ScriptXeno. The tasks are unpaid. What you get is credit, if you want it.
{: .prompt-info }

## The four tools

| Tool | What it does | Licence | Open tasks |
|---|---|---|---|
| [ShoutingToad](https://github.com/NDcompany/ShoutingToad) | Crawls a website and reports SEO and accessibility problems | AGPL-3.0 | [8](https://github.com/NDcompany/ShoutingToad/issues) |
| [FussyBowerbird](https://github.com/NDcompany/FussyBowerbird) | Renders blog cover images from HTML and checks them for cut or hidden words | MIT | [7](https://github.com/NDcompany/FussyBowerbird/issues) |
| [sysview](https://github.com/OCEANOFANYTHING/sysview) | Shows what a computer or server is doing, in the terminal or a browser | MIT | [9](https://github.com/OCEANOFANYTHING/sysview/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22%2C%22good+first+issue%22) |
| [CHERNOBYL](https://github.com/NDcompany/Chernobyl) | Lets you control coding agents on your PC from your phone | GPL-3.0 | [14](https://github.com/NDcompany/Chernobyl/issues) |

They are small projects. When I counted, all the code in these four came from our own accounts and from bots, so the first person to finish a task will be the first outside contributor.

## Six tasks that need no code

| Task | What you do | You need |
|---|---|---|
| [Try ShoutingToad with a screen reader or only the keyboard](https://github.com/NDcompany/ShoutingToad/issues/28) | Start a crawl, read the issues, open one address, save the report. Say where you got stuck. | NVDA, JAWS, Narrator, VoiceOver, Orca, or just a keyboard |
| [Try the installer on your Linux or Mac](https://github.com/NDcompany/ShoutingToad/issues/26) | Install, crawl one site, uninstall, and write down what went wrong | Fedora, Arch, openSUSE, Wayland or an Apple-chip Mac helps most |
| [Find pages that break the screenshots](https://github.com/NDcompany/ShoutingToad/issues/27) | Crawl a few pages slowly and compare each picture with your browser | Chrome or Edge |
| [Translate the ShoutingToad README](https://github.com/NDcompany/ShoutingToad/issues/25) | Write it, or read all of a draft. A machine translation nobody has read will be closed. | A language you speak well |
| [Write a guide to making a cover by hand](https://github.com/NDcompany/FussyBowerbird/issues/3) | Follow the steps yourself, then write them down in 25 lines or fewer | A little HTML, to follow the steps |
| [Make an index of CHERNOBYL's decision records](https://github.com/NDcompany/Chernobyl/issues/36) | List more than 30 short documents, with one plain sentence each | Patience and a text editor |

The screen reader test is the one I would pick first. The issue says nobody has done it yet, and it asks for a list of problems, not for fixes.

## Ten tasks for HTML, CSS or a text file

These tools are mostly written in Rust, but these tasks aren't.

**Text files (ShoutingToad)**

- [Add a rule for a platform you know](https://github.com/NDcompany/ShoutingToad/issues/32), such as Shopify or WordPress
- [Start a rule pack for Webflow, Wix, Squarespace or Magento](https://github.com/NDcompany/ShoutingToad/issues/31)
- [Teach it to recognise more website tools](https://github.com/NDcompany/ShoutingToad/issues/30), such as a booking system that is common in your country

**HTML covers (FussyBowerbird)**

- [Draw a new cover design](https://github.com/NDcompany/FussyBowerbird/issues/8) for the gallery
- [Draw one square and one tall example](https://github.com/NDcompany/FussyBowerbird/issues/7)
- [Test a cover in Arabic, Hindi, Japanese or Chinese](https://github.com/NDcompany/FussyBowerbird/issues/4). The check has only been tried with Latin letters. Reporting what it says is enough to start; a test page or a fix comes after that.
- [Mark the language of each gallery design](https://github.com/NDcompany/FussyBowerbird/issues/9)

**The dashboard page (sysview)**

- [Give three form fields real labels](https://github.com/OCEANOFANYTHING/sysview/issues/39), about an hour
- [Stop all movement when the system asks for reduced motion](https://github.com/OCEANOFANYTHING/sysview/issues/38), about an hour
- [Add a light theme](https://github.com/OCEANOFANYTHING/sysview/issues/36). This is the biggest of the ten, and some chart colours are set in JavaScript.

"No Rust" means you don't write any. To run the project's own tests you still [install Rust](https://rustup.rs) once and copy the command from the issue. For a ShoutingToad rule, the [released program](https://github.com/NDcompany/ShoutingToad/releases/latest) can already check the file and run it.

## A worked example: one rule, and the mistake I made

To see what a rule task is like, I wrote one. Every Squarespace site has a [built-in address](https://support.squarespace.com/hc/en-us/articles/206541717-Built-in-domains) that ends in `squarespace.com`. If a page still links there after the owner has moved to their own domain, a rule can point it out.

I followed ShoutingToad's [guide to a first rule](https://github.com/NDcompany/ShoutingToad/blob/main/docs/rule-packs.md#write-your-first-rule-in-5-minutes) and saved this as `squarespace.toml`:

```toml
[pack]
name = "Squarespace"
version = "0.1.0"

[[rule]]
id = "built-in-address-links"
name = "Link to the built-in squarespace.com address"
kind = "issue"
priority = "medium"
description = "The page links to the site's built-in squarespace.com address, not to its own domain."
fix = "Edit the link so it uses your own domain, or a path such as /contact."
when = { selector = 'a[href*=".squarespace.com"]' }
```

The file was valid. Then I tried it on two test pages: one with the mistake, and one that was fine except for a "Powered by Squarespace" link in the text. The rule reported **both**. The normal link to `www.squarespace.com` matched too.

The fix was one line:

```toml
when = { selector = 'a[href*=".squarespace.com"]:not([href*="//www.squarespace.com"])' }
```

Now it reported only the page with the mistake:

```text
$ shouting-toad rules validate squarespace.toml
Squarespace (squarespace) 0.1.0: 1 rule in squarespace.toml
All rule packs are valid.

$ shouting-toad crawl http://127.0.0.1:8765/ --rules squarespace.toml --max-urls 10
  [Issue       Medium] Squarespace: Link to the built-in squarespace.com address      1 URLs
```

That is why the issue asks you to try each rule on a page that has the mistake and one that doesn't, and then on three real sites that do it right. I haven't done the three real sites, so this rule isn't finished. The [rule pack task](https://github.com/NDcompany/ShoutingToad/issues/31) needs at least five, and you may start from this one.

## If you do write code

The other 22 tasks need Rust, TypeScript, Java, C#, more involved JavaScript, or a change to the automatic tests. A few to start with:

- [Run FussyBowerbird's tests on Windows and macOS too](https://github.com/NDcompany/FussyBowerbird/issues/5) (a GitHub Actions file)
- [Make the sysview dashboard usable with a screen reader](https://github.com/OCEANOFANYTHING/sysview/issues/37) (HTML and JavaScript)
- [List listening ports on Windows and macOS](https://github.com/OCEANOFANYTHING/sysview/issues/33) (Rust)
- [Show days and months in the phone's language](https://github.com/NDcompany/Chernobyl/issues/24) (TypeScript)
- [Use plain words in the Android 4.4 app](https://github.com/NDcompany/Chernobyl/issues/32) (Java)

## How to take a task

1. Open the issue and check that nobody has taken it.
2. Write "I'll take this". It is yours for 14 days.
3. For a test, answer in the issue. For a file, fork the repository, change one thing and open a pull request.
4. The rules promise an answer within 7 days: a yes, questions, or a no with the reason.

AI tools are allowed if you say so, read every line and test the result. Pull requests that nobody has run get closed. Each project has the full rules in its `CONTRIBUTING.md`: [ShoutingToad](https://github.com/NDcompany/ShoutingToad/blob/main/CONTRIBUTING.md), [FussyBowerbird](https://github.com/NDcompany/FussyBowerbird/blob/main/CONTRIBUTING.md), [sysview](https://github.com/OCEANOFANYTHING/sysview/blob/main/CONTRIBUTING.md), [CHERNOBYL](https://github.com/NDcompany/Chernobyl/blob/main/CONTRIBUTING.md).

**Credit** goes in the release notes, in the project's README and on this blog. You choose the name and link, nobody is listed without saying yes, and you can have it changed or removed later.

## Picking a first task in any other project

- **Look for a "done" line.** A good task says when it is finished. If it doesn't, ask before you start.
- **Check that somebody answers.** Open a few recent issues from outsiders and see how long the reply took.
- **Read the contributing file first.** Some projects want an issue before any pull request, and some don't accept AI-written changes.
- **Start with something you already know.** Your language, your screen reader or your shop system is knowledge the maintainers may not have.

A merged pull request also counts towards GitHub's own badges; our [guide to GitHub achievements](/posts/achieve-github-badge-with-ease/) explains which.

## FAQ

### Can I contribute to open source without knowing how to code?

Yes. Testing, translating, writing guides and reporting accessibility problems are all contributions. In the four tools above, six open tasks need no code.

### Do I get paid?

No. These tasks are unpaid, and the credit is optional.

### Do I need to know Git?

Not for the test tasks, where you answer in a comment on the issue. For small text files, GitHub's website can [edit a file and open a pull request](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files) for you.

### What if the task I want is taken?

Ask in the issue. A task is held for 14 days, and then somebody else may ask for it. The rule and website-tool tasks stay open for more than one person.

## How I checked this

I read all 38 open tasks and the four contributing files on GitHub on 25 December 2026, and counted contributors from the commit and pull request lists. None of the tasks was taken that day; open the issue to see how it is now. The rule was tested with ShoutingToad 1.4.1 on Linux, against two small pages on my own machine.
