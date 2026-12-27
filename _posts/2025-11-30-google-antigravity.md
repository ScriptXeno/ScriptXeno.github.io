---
title: "Google Antigravity: Is It a VS Code Fork? IDE, Extensions, Free Tier"
seo_title: "Is Google Antigravity a VS Code Fork? IDE, VS Code Extension (2026)"
description: "Yes, Google Antigravity's IDE is a VS Code fork built on licensed Windsurf tech. Plus the official VS Code extension, Antigravity 2.0, free tier and models."
author: oceanofanything
date: 2025-11-30
categories: [Technology, news, AI]
tags: [Claude Code, browser automation, vibe coding, ai coding tools]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-11-30-google-antigravity-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-11-30-google-antigravity-images@main/cover-v2-800w.webp
  alt: "Space-age travel poster with an apple in orbit: Google Antigravity, a VS Code fork with a free tier"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==

---

Yes, the Google Antigravity IDE is a VS Code fork. It is built on the open-source Code - OSS codebase, using technology Google licensed from Windsurf when it hired Windsurf's leaders in July 2025. Google itself has never described it that way, though. Its launch post doesn't mention VS Code, Code - OSS or Windsurf. If you'd rather keep your own VS Code, you don't need the fork at all: since August 2026 Google ships an official **Google Antigravity extension for VS Code** (and for JetBrains, Visual Studio, Zed, Xcode and Eclipse) that works on the free plan.

This post started as launch coverage in November 2025. I rewrote it on December 8, 2026 from Google's [Antigravity docs](https://antigravity.google/docs), [download page](https://antigravity.google/download) and [pricing page](https://antigravity.google/pricing), plus the press coverage linked below. Versions and plans change often, so check those pages before you install.

## TL;DR

- **VS Code fork?** The standalone Antigravity IDE is a Code - OSS fork built on Windsurf technology Google licensed (per [Thoughtworks' Technology Radar](https://www.thoughtworks.com/radar/tools/google-antigravity) and [VentureBeat](https://venturebeat.com/ai/google-antigravity-introduces-agent-first-architecture-for-asynchronous)). Google hasn't confirmed it.
- **Antigravity in VS Code?** Yes. Install the `Google.google-antigravity` extension from the VS Code Marketplace (VS Code 1.90 or newer). It sets up the local `agy` agent service on first launch.
- **Antigravity 2.0** (May 19, 2026) is an agent app without a code editor. The old IDE is still a separate download (standalone v2.10.0 on December 8, 2026).
- **Free?** Yes. The free plan has a weekly agent quota with Gemini Helium and Gemini Hydrogen. Google AI Pro and Ultra get bigger quotas that refresh every five hours, plus Claude models.
- **Browser agent:** current versions drive your own Chrome through the Chrome DevTools MCP server, or use a built-in browser in the app. There is no documented way to use Anthropic's Claude in Chrome extension with it.

## Is Antigravity a VS Code fork?

Everything about the standalone IDE says so. It looks and works like VS Code, it installs VS Code-style extensions, and reviewers found leftovers from Windsurf (itself a VS Code fork) in it. [VentureBeat](https://venturebeat.com/ai/google-antigravity-introduces-agent-first-architecture-for-asynchronous) spotted a command called "Search for files edited by Cascade", and Cascade was the name of Windsurf's agent. [Thoughtworks](https://www.thoughtworks.com/radar/tools/google-antigravity) calls Antigravity a "standalone VS Code fork, built on technology licensed from Windsurf".

The Windsurf link comes from a deal, not a copy. In July 2025 Google hired Windsurf CEO Varun Mohan and part of his team and licensed Windsurf's technology, a deal VentureBeat put at about $2.4 billion. Antigravity launched four months later. [The Pragmatic Engineer](https://blog.pragmaticengineer.com/the-pulse-antigravity-2-0-takes-ide-out-of-its-new-ide/) called the first version "pretty much a clone of Windsurf".

What Google said is narrower. Its [launch post](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/) of November 20, 2025 describes an "agentic development platform" that "is compatible with MacOS, Windows, and Linux", and says nothing about what it is built on. [Visual Studio Magazine](https://visualstudiomagazine.com/articles/2025/11/21/googles-antigravity-ide-sparks-forking-debate.aspx) noted the silence the next day, and that is where the "forking debate" headlines came from.

So the fair answer: a VS Code fork in practice, by way of Windsurf, without an official label.

### What being a fork means for you

- **Extensions:** like other VS Code forks, Antigravity can't use Microsoft's extension marketplace by default. Users report that it pulls from **Open VSX**, the open registry, and some have hit Open VSX rate limits ([Google AI forum thread](https://discuss.ai.google.dev/t/unable-to-download-extensions/146201)). Extensions that aren't on Open VSX can be installed by hand from a `.vsix` file. Guides that point the IDE at Microsoft's marketplace instead may break Microsoft's terms of use, so I wouldn't do that on a work machine.
- **Settings:** third-party guides describe an import step for VS Code or Cursor settings in the setup wizard. Google's own [getting-started codelab](https://codelabs.developers.google.com/getting-started-agy-ide) doesn't mention one, so check your version before relying on it.
- **Updates:** a fork follows upstream VS Code with a delay. If a feature lands in VS Code this month, expect it in Antigravity later, if at all.

## Can you use Antigravity in VS Code?

Yes, and for most people this is now the better option. Google [announced IDE extensions on August 20, 2026](https://antigravity.google/blog/antigravity-ide-extensions), and its [docs](https://antigravity.google/docs/ide) list them as generally available. Versions on the [download page](https://antigravity.google/download) on December 8, 2026:

| Editor | Extension version | Requirement |
|---|---|---|
| VS Code and VS Code Insiders | v1.14.0 | VS Code 1.90 or newer |
| Visual Studio 2026, or 2022 (17.14 or later) | v1.0.261130.0 | Windows 10 or 11 |
| JetBrains IDEs (IntelliJ, PyCharm, WebStorm, GoLand, CLion, Rider and others) | v1.5.0 | 2026.2.1 or newer |
| Zed | v1.5.0 | macOS and Linux |
| Xcode | v1.5.0 | Xcode 27 beta 6 or newer |
| Eclipse | v1.2.0 | 2026-06 or newer |

To install it in VS Code, search the Extensions view for "Google Antigravity" (publisher Google), or run:

```bash
code --install-extension Google.google-antigravity
```

Per the [VS Code extension docs](https://antigravity.google/docs/ide/extensions/vscode), it works on any Antigravity plan, including the free one, and "automatically installs the local agy backend service on first launch". You sign in with your Google account and keep your own editor, extensions and settings.

## Antigravity 2.0: the app, the IDE, the CLI

Google split Antigravity into several products at I/O on [May 19, 2026](https://antigravity.google/blog/google-io-2026):

- **Antigravity app (v2.43.1, December 24, 2026):** a desktop "command center" for running several agents at once. It grew out of the IDE's Agent Manager and has no code editor ([InfoWorld hands-on](https://www.infoworld.com/article/4234567/hands-on-with-antigravity-2-no-ide-just-agent-chat.html)).
- **Antigravity IDE (standalone v2.10.0):** the original VS Code fork, still offered as its own download. Enterprise sign-in doesn't work in it, only in the app, CLI and extensions ([FAQ](https://antigravity.google/docs/faq)).
- **Antigravity CLI (v1.5.30, December 12, 2026):** a terminal agent, installed with a curl script on macOS and Linux or a PowerShell script on Windows. It replaced Gemini CLI for consumer plans: since June 18, 2026, Gemini CLI no longer serves Google AI Pro, Ultra or free Code Assist users ([Google Developers Blog](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli)).
- **Python SDK (v0.1.24):** needs Python 3.10 or newer.
- **IDE extensions:** the table above.

Some users weren't happy that the new app dropped the editor ([feedback thread](https://discuss.ai.google.dev/t/feature-request-feedback-reconsider-vscode-compatibility-in-v2-0/145652)). If you liked the VS Code feel, use the standalone IDE or, better, the extension in your own VS Code.

Platforms for the app: macOS 13 or newer (Apple Silicon or Intel), Windows 10 64-bit or newer (x64 and ARM64), and Linux x64 or ARM64 with glibc 2.28 or newer (Ubuntu 20 and later, Debian 10, Fedora 36, RHEL 8).

## Free tier and paid plans

The free preview from launch is gone. Per the [pricing page](https://antigravity.google/pricing), as of December 2026:

- **Individuals ($0):** a baseline agent quota that refreshes weekly, with Gemini Helium and Gemini Hydrogen, across the app, CLI, IDE extensions and Python SDK.
- **Google AI Pro:** a higher quota that refreshes every five hours, more Gemini 4 models, Claude Sonnet 5.5 and Opus 5.5 (non-trial subscriptions only), and optional AI credit overages.
- **Google AI Ultra:** the highest quota, refreshed every five hours, with full access to the partner models.
- **Business (Google Cloud):** seat plans from $30 per seat per month, or pay-as-you-go with no seat fee.

At launch in November 2025 the model list was Gemini 3 Pro, Claude Sonnet 4.5 and OpenAI's open-weight GPT-OSS. Older models such as Gemini 3.8 Flash and the Claude 4.6 models no longer appear on the consumer plans.

The free tier is enough to try real agent tasks, but daily use will hit the weekly quota. For other no-cost options, see our list of [free AI coding tools for solo developers](/posts/best-free-ai-coding-tools-2026-solo-developers/).

## The browser agent: do you need a Chrome extension?

Not any more. At launch, the browser subagent worked through an "Antigravity Browser Extension" for Chrome. The current [browser docs](https://antigravity.google/docs/browser) describe two set-ups:

- **CLI, IDE and extensions:** the `/browser` subagent drives your local Google Chrome through the Chrome DevTools MCP server, started with `npx`. You need Chrome 144 or newer with "Allow remote debugging" turned on, plus Node.js, and it works only on local workspaces (not Remote-SSH or Dev Containers).
- **The app (v2.30.0 and newer, personal accounts):** a built-in browser panel, with "no separate browser install or setup" needed.

Either way, the agent can open your web app, click through flows, take screenshots and record what it did, which is still Antigravity's strongest feature for frontend work.

People also search for using **Claude in Chrome with Antigravity**. There is no official integration and nothing in Antigravity's docs about it, so treat any guide that claims otherwise with care. Browser agents in general carry real risks, which we cover in [whether AI browser agents are safe yet](/posts/ai-browser-agents-safe-for-small-business/).

## What Antigravity does well

The idea behind it hasn't changed since launch. You describe a task, and agents plan it, edit code, run terminal commands and tests, and use the browser to check the result. Instead of only a chat reply you get **artifacts**: the plan, diffs, terminal logs, screenshots and recordings, so you can check the work before you accept it. That review-the-evidence loop is the main reason to pick it over a plain chat sidebar, and it is now the same whether you use the app, the IDE or the VS Code extension.

How it compares with Claude Code, Copilot and the others is in our [AI coding assistants ranking](/posts/best-ai-coding-assistants-2026-tested-and-ranked/). If you switch between agents, keep your project rules in one instruction file; our [study of AGENTS.md and CLAUDE.md files in the 10,000 most-starred GitHub repos](/posts/agents-md-vs-claude-md/) shows which file teams use and what they put in it.

## FAQ

### Is Google Antigravity a fork of VS Code?

The standalone Antigravity IDE is a fork of Code - OSS, the open-source base of VS Code, built on Windsurf technology Google licensed in 2025. Google doesn't say so in its own announcements; the evidence comes from reviewers and the IDE's behaviour.

### Is Antigravity a fork of Windsurf?

It is built on Windsurf technology that Google licensed when it hired Windsurf's CEO and team in July 2025, and reviewers found Windsurf leftovers in it. Windsurf itself is a VS Code fork, so both statements are true.

### Can I use Antigravity inside VS Code?

Yes. Install the official "Google Antigravity" extension (`Google.google-antigravity`) from the VS Code Marketplace. It needs VS Code 1.90 or newer and works on the free plan.

### Does Antigravity support VS Code extensions?

The standalone IDE installs VS Code-style extensions, from Open VSX rather than Microsoft's marketplace, according to user reports. Extensions missing from Open VSX can be installed from a `.vsix` file. With the VS Code extension route, you keep your normal marketplace.

### Is Google Antigravity free?

Yes, there is a free plan with a weekly agent quota, Gemini Helium and Gemini Hydrogen. Paid Google AI Pro and Ultra plans raise the quota and add Claude models.

### Does Antigravity work on Linux?

Yes. The app and the standalone IDE ship for Linux x64 and ARM64 with glibc 2.28 or newer, which covers Ubuntu 20 and later, Debian 10, Fedora 36 and RHEL 8.
