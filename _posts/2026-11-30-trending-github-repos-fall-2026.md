---
title: "Trending GitHub Repos, Fall 2026: 14 Picks From 11,223 New Projects"
description: "Trending GitHub repos of fall 2026, picked from all 11,223 repos created September to November with 100+ stars, after an activity check that 103 of the top 300 failed."
author: oceanofanything
date: 2026-11-30 19:45:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [best trending github repositories, github trending, github, open-source, ai coding tools, ai agents, MCP, self-hosted, docker]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-11-30-trending-github-repos-fall-2026-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-11-30-trending-github-repos-fall-2026-images@main/thumb-v2-800w.webp
  alt: "Fall 2026 in numbers: 11,223 new repos passed 100 stars, 103 of the top 300 failed an activity check, and the most-starred picks"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: github-projects
---

GitHub's trending page shows you one day. I wanted the whole season, so I pulled every public repository created between 1 September and 30 November 2026 that had at least 100 stars by the end of November. That came to **11,223 repos**. I then checked the 300 most-starred ones for signs of real use, because a big star count on GitHub no longer tells you much by itself.

This post gives you 14 picks that passed, what the full set says about where developers' attention went this autumn, and the method, so you can check my work.

## TL;DR

- 11,223 new public repos reached 100 stars in fall 2026. Only 60 passed 10,000.
- More of them were created each month: 2,915 in September, 3,914 in October and 4,394 in November, even though November's repos had the least time to collect stars.
- AI coding agents dominate the tags: 660 repos are tagged `claude-code`, 644 `ai-agents`, 434 `mcp` and 432 `codex`.
- Rust is the fourth most common language (950 repos), ahead of HTML, C++ and Go.
- Of the 300 most-starred repos, 103 failed a simple activity check (commits, issues and pull requests, owner account age). Failing doesn't mean the stars are fake, but it does mean I couldn't verify that people use the project.
- My picks: a Photoshop rebuild in Rust, a local AI runner, a tool that pools your AI subscriptions across agents, Google's spec-review plugin for coding agents, a Docker Desktop replacement, and nine more.

## The 14 picks at a glance

Stars as of 30 November 2026. "Rank" is the position among all 11,223 repos by stars.

| Repo | What it is | Stars | Rank | Language | License |
|---|---|---|---|---|---|
| [storytold/photocraft](https://github.com/storytold/photocraft) | Photoshop-style image editor in Rust | 82,269 | 2 | Rust | Apache-2.0 |
| [Gathin23/cleanyourtv](https://github.com/Gathin23/cleanyourtv) | Debloats Android TV and Google TV over Wi-Fi | 62,083 | 4 | Python | custom (read it) |
| [Niko1221/Strata](https://github.com/Niko1221/Strata) | Runs large AI models on your own computer | 49,374 | 5 | C++ | MIT |
| [yetone/magpie](https://github.com/yetone/magpie) | Pools your AI plans so any agent can use any of them | 43,590 | 7 | Go | MIT |
| [NandhaKishorM/laya](https://github.com/NandhaKishorM/laya) | Local model for typed decisions in agents | 36,072 | 8 | Python | Apache-2.0 |
| [KnifeLemon/Filee](https://github.com/KnifeLemon/Filee) | Offline drag-and-drop file converter | 32,739 | 10 | C# | MIT |
| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | Spec drafting and fresh-eyes review for coding agents | 24,143 | 17 | Python | Apache-2.0 |
| [anefzaoui/misterdownloadmanager](https://github.com/anefzaoui/misterdownloadmanager) | Free download manager, IDM alternative | 19,772 | 23 | Rust | GPL-3.0 |
| [libracoder/kiri](https://github.com/libracoder/kiri) | Lightweight Docker Desktop replacement | 14,526 | 35 | Rust | Apache-2.0 |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | Local video editing for coding agents | 12,896 | 40 | Python | MIT |
| [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) | Agent-driven port of an app to Rust, with behavior checks | 11,882 | 44 | Rust | Apache-2.0 |
| [aws/aws-emulator](https://github.com/aws/aws-emulator) | Local emulator of the AWS APIs | 10,283 | 56 | Rust | CC0-1.0 |
| [microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer) | Cuts coding-agent cost by learning from past sessions | 8,265 | 83 | Python | MIT |
| [vercel-labs/ui](https://github.com/vercel-labs/ui) | UI behavior library that agents build with | 8,094 | 87 | TypeScript | Apache-2.0 |

## What 11,223 new repos say about fall 2026

**Agents are the story.** 778 of the new repos tag themselves `claude`, `claude-code` or `claude-skills`. Add `codex` (432), `mcp` (434), `agent-skills` (334) and `mcp-server` (173) and you can see where builders spent the autumn: tools that plug into coding agents rather than standalone apps. Seven of my 14 picks are agent tools, and others, like PhotoCraft and Laya, ship an MCP server too.

**Rust keeps climbing.** Python leads (2,952 repos), then TypeScript (1,240), JavaScript (1,047) and Rust (950). Five of the 14 picks are written in Rust, including the Photoshop rebuild, the download manager and the Docker Desktop replacement.

![Top languages among 11,223 new GitHub repos, fall 2026](https://cdn.jsdelivr.net/gh/ScriptXeno/2026-11-30-trending-github-repos-fall-2026-images@main/languages.webp){: width="1200" height="675" }
_Top languages among the 11,223 repos. 863 repos report no language at all._

**Many repos skip the basics.** 4,412 of the 11,223 have no topics, and 1,671 have no license file. Without a license you have no clear right to use the code, so check that before you build on anything below.

**The noise is real.** The tag list also contains `roblox-script` (300 repos), `trial-version` (262) and `windows-11` (260), which mostly mark game cheats and "free download" repos of paid software. 1,199 repos were either forks or used words like crack, keygen, cheat or trial version, and I dropped them before ranking anything.

## How I picked them

I ran the collection on my home research server over GitHub's public search API, one request every seven seconds, in five-day windows so no window hit the 1,000-result cap. That gave the full list of 11,223 repos.

I wanted to check stargazers too. In 2024, researchers behind the StarScout study estimated about 4.5 million suspected fake stars on GitHub, so a raw star count is weak evidence. But on 30 November 2026 GitHub's API returned an empty stargazer list for every repo I tried, `torvalds/linux` and `anthropics/claude-code` included, and the REST endpoint returned 404. So I used signals that are still public, on the 300 most-starred repos left after the spam filter:

| Check | Pass if | Failed |
|---|---|---|
| Commits on the default branch | 50 or more | 82 |
| Issues plus pull requests | 5 or more per 1,000 stars | 53 |
| Owner account (people, not organisations) | at least 90 days old when the repo was made | 13 |

103 of the 300 failed at least one check, and 42 failed both of the first two. The median repo that failed still had 4,594 stars.

Failing is not an accusation. Big labs often publish a finished snapshot with a handful of commits: DeepSeek's DeepInfer had 6 commits and OpenAI's `math` repo had 13, and both failed the commit check. The check only says I couldn't see a community using the project yet. From the 197 that passed, I picked the 14 most useful for developers and left out game emulators and anything built around running copyrighted games.

## Desktop apps that replace paid software

### PhotoCraft: a Photoshop rebuild in Rust

[PhotoCraft](https://github.com/storytold/photocraft) is the second most-starred new repo of the season. Its README calls it a clean-room reimplementation of Adobe Photoshop, written entirely in Rust, with layers, masks, adjustment layers, layer styles, type, vectors, brushes and real PSD files. It renders on the GPU through wgpu (Metal, Vulkan, DX12 or WebGPU).

Two details stood out. The project says re-saving keeps the render of 307 of the 309 test files from the psd-tools suite, which is a concrete, checkable claim. And every action is a command, so you can drive the editor from the UI, a CLI, a JSON control channel or an MCP server. The same organisation published sister apps this autumn for PDFs, video, word processing, raw photos, vector art, CAD and motion graphics, and five of them are also in the top 50.

It also has the busiest community of the 14: 17,624 commits and 18,363 issues and pull requests in two months.

### Filee: drag-and-drop file conversion, offline

[Filee](https://github.com/KnifeLemon/Filee) opens a ring of target formats at your cursor when you hold Ctrl (Option on macOS) and drag files. It covers images, PDF, Word, Excel, PowerPoint, e-books, archives, fonts, CAD, 3D models and geospatial data without Office or LibreOffice, and nothing is uploaded. On Windows, install it with:

```powershell
winget install KnifeLemon.Filee
```

### Mister Download Manager: an IDM alternative

[Mister Download Manager](https://github.com/anefzaoui/misterdownloadmanager) is a GPL-3.0 download manager for Windows and Linux (macOS is experimental) with torrent and magnet support, 87 languages and no ads or sign-up. The README claims a 1 GB file downloads in 1 second against IDM's 5.5 seconds. That figure comes from the project's own local test server, so treat it as a best case.

### Kiri: Docker Desktop, but small

[Kiri](https://github.com/libracoder/kiri) is a Rust container runtime that works with the `docker` CLI, Compose and buildx you already use. It runs on macOS 14+, Windows 10 and 11 through WSL 2, and Linux. On a Mac:

```bash
brew install --cask libracoder/kiri/kiri
docker --context kiri run --rm alpine echo hello
```

If you self-host tools like n8n in Docker on a laptop, this is worth a test. My [n8n self-hosting guide](/posts/how-to-self-host-n8n-installation-guide/) uses plain Docker Compose, which Kiri says it supports.

### CleanYourTV: debloat an Android TV

[CleanYourTV](https://github.com/Gathin23/cleanyourtv) uses the Android debug bridge, the same one phones have, to strip ads and tracking from Android TV and Google TV over Wi-Fi. The README says a coding assistant does the work in about fifteen minutes. It can't run on Samsung, LG, Roku, Vizio or Hisense VIDAA TVs. The project warns that lookalike domains such as cleanyourtv.com are not theirs and that it publishes no app in any app store. GitHub can't classify its license, so read the license file before reusing the code.

## Tools for AI coding agents

### Google's Elephant Goldfish Model: design with context, review without it

This is the pick I'd install first. [EGM](https://github.com/google/elephant-goldfish-model) is a plugin with two roles. The Elephant holds your project context and drafts a specification. Goldfish reviewers then read the draft and the source material without the earlier conversation, so they catch assumptions you and the Elephant stopped noticing. You approve the spec before anything gets built.

It installs into Claude Code, Codex, ChatGPT desktop and Antigravity. For Claude Code:

```bash
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm
```

It was posted to Hacker News six times, more than any other pick.

### magpie: pool every AI plan you pay for

[magpie](https://github.com/yetone/magpie) puts your Claude, ChatGPT, Copilot, Gemini or Grok plans, coding-plan keys (GLM, Kimi Code and others), pay-as-you-go keys and local models behind one app and a local gateway. Any agent can then use any of them, and when one quota runs out, the next takes over. Its tagline sums it up as "Claude Code on your ChatGPT Pro. Codex on your Claude Max."

It's the 7th most-starred new repo and has 8,344 issues and pull requests, so plenty of people use it. Before you route one company's subscription into another company's agent, read that provider's terms. Plan limits are why people want this, and they're also why providers may object. If you're comparing plan costs, my [Claude Code + Opencode Zen cost breakdown](/posts/claude-code-unlimited-opencode-zen/) has the numbers for one such setup.

### TokenEconomizer: cheaper agent runs from past sessions

[TokenEconomizer](https://github.com/microsoft/TokenEconomizer) comes from researchers at UC Berkeley, Microsoft Research and Microsoft Security. It learns from the sessions an agent has already run in a repository. It remembers facts each session would otherwise rediscover, such as `python -m pytest` working where `pytest` is missing, and it stops loading tools that go unused. The authors report 18.4% to 30.9% lower mean cost on SWE-Bench tasks across five agent and model combinations, cheaper in all 30 repository and combination cells they tested.

If agent bills worry you, pair it with the limits in my [runaway agent cost checklist](/posts/ai-agent-runaway-cost-controls-checklist/).

### ffmpeg-skill: give your agent a video editor

[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) lets Claude Code, Cursor, Codex or any MCP client edit video with your local FFmpeg and then check its own output. It needs no cloud and no API keys, runs on the Python standard library, and starts with `npx ffmpeg-skill`. After an edit it can write a local HTML review page that shows each step and the result in a phone frame.

### Rust Anything: port an app to Rust, with checks

[Rust Anything](https://github.com/erkamyaman/rust-anything) is the youngest pick. It was created on 16 November and averaged about 900 stars a day in its first two weeks. It records how your original app behaves, has your agent port it to Rust, and checks the port behaves the same. Setup adds it to Claude Code, Codex, Cursor, Gemini CLI and OpenCode.

Read its warning first: recording runs the original app's real code. Work on a copy, point any server at a test database, and use the `--sandbox` mode.

### UI SDK from Vercel Labs

[UI SDK](https://github.com/vercel-labs/ui) is a beta library of interface behaviors (keyboard navigation, focus, selection, dismissal, popups, drag and drop, and the ARIA they need) with adapters for React, Vue, Svelte, Solid and Web Components. It's written for agents to build with, and it ships as a skill:

```bash
npx skills@latest add vercel-labs/ui --skill ui-sdk
```

Install skills only from sources you trust. The [skills.sh credential theft campaign](/posts/skills-sh-credential-theft-campaign-checklist/) showed what a bad one can do.

### AWS Emulator

[AWS Emulator](https://github.com/aws/aws-emulator) serves the AWS APIs on your machine so you can test without an AWS account and without calling AWS. It's for building and testing, not production or security testing. With AWS CLI 2.35.0 or later, you can hand setup to your coding agent:

```bash
aws agent-toolkit add-skill --skill-name aws-emulator --region us-east-1
```

Its Hacker News launch scored 996 points, the most of any pick.

## Local AI

### Strata: big models on consumer hardware

[Strata](https://github.com/Niko1221/Strata) runs AI models on your own computer for chat, coding and images, with no account, and works with coding tools. The README lists builds of Qwen3.8-Flash-Next, Qwen3.6-35B-A3B and Tencent's Hy4-Flash, the last one in packs sized for 64, 96 or 128 GiB of RAM with an 8 to 16 GiB graphics card. It's the 5th most-starred new repo, and its Hacker News posts collected 948 points.

### Laya: typed decisions for agents, locally

[Laya](https://github.com/NandhaKishorM/laya) is a model for one narrow job: pick an answer from a fixed set (which department gets this ticket, is this a refund request) in one forward pass on your own machine. It accepts text, images, audio and video, takes 73,728 tokens of context, returns calibrated probabilities, and can say it shouldn't decide. It installs with `pip install -U laya`, and the authors have posted a [preprint](https://doi.org/10.20944/preprints202611.0781.v1).

## What this list can't tell you

- **Stars aren't usage.** With stargazer lists hidden, I can't rule out bought stars on any repo, including the ones that passed. Activity is harder to fake than stars, but not impossible.
- **The cut-off favours older repos.** A repo made on 25 November had five days to reach 100 stars. The real November count is higher than 4,394.
- **Search misses some repos.** GitHub's search API leaves out some repos, and stars moved while the collection ran (about 30 minutes on 30 November).
- **Descriptions come from the READMEs.** I haven't run every tool. Figures like magpie's pooling or Mister Download Manager's speed are the projects' own claims.

Our main list of [the best trending GitHub repositories in 2026](/posts/best-trending-github-repositories-2026/) covers 15 repos as of December, and the [GitHub projects hub](/github-projects/) collects every repo deep dive on this site.

## FAQ

### What are the most-starred new GitHub repos of fall 2026?

Among repos created from 1 September to 30 November 2026, the top three by stars on 30 November were Ebony-Vinyl/dsh-our-free-model (91,249), storytold/photocraft (82,269) and eternity4719/HowToLiveBetter (78,073). I left out the first because it offers free access to paid models with no API key and I couldn't confirm how that access is paid for. The third is a Chinese-language life guide, not a developer tool, and it failed the activity check. That leaves PhotoCraft at the top of this list.

### How many new GitHub repos get 100 stars?

In this window, 11,223 repos created in three months reached 100 stars, about 123 a day. 862 passed 1,000 stars and 60 passed 10,000.

### How can you tell if a GitHub repo has fake stars?

You often can't anymore, because stargazer lists aren't public. Look at what's harder to fake: commits over time, real issues and pull requests from different people, an owner account older than the repo, and other sites linking to the project. A repo with 20,000 stars, five commits and no issues deserves a closer look.

### Which programming language is growing fastest on GitHub?

Among these 11,223 repos, Python leads with 2,952, but Rust (950) is close to JavaScript (1,047) and ahead of C++ (836) and Go (306). Five of my 14 picks are in Rust.

### How did you collect the data?

With GitHub's public search API, querying `created:<range> stars:>=100` in five-day windows from my home research server, then GitHub's GraphQL API for commits, issues, pull requests and owner details on the top 300. Each repo's stars are as of 30 November 2026.
