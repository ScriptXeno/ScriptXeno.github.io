---
title: "Google Antigravity IDE: Free Tier, Models and Browser Agent"
description: "What Google Antigravity is, what the free tier includes, which Gemini and Claude models each plan gets, and how its browser agent tests your web app."
author: oceanofanything
date: 2025-11-30
last_modified_at: 2026-12-03 12:00:00 +0530
categories: [Technology, news, AI]
tags: [Antigravity, Google, AI IDE, Gemini 3 Pro, Claude Sonnet 4.5, GPT-OSS, VS Code fork, vibe coding, browser automation, frontend development ]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-11-30-google-antigravity-images@main/2025-11-30-google-antigravity.webp
  alt: Google Antigravity the AI-first VS Code fork that brings vibe coding to the browser
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==

---

## **Google Antigravity: The AI-First VS Code Fork Bringing Vibe Coding & Browser-Controlled Frontend Development**

> **Update (December 3, 2026):** This post was written at launch in November 2025, and a few things have changed. There is no "free preview" any more: individuals get a free agent quota that refreshes weekly, while Google AI Pro and Ultra subscribers get larger quotas that refresh every five hours, and businesses buy seats through Google Cloud ([Antigravity pricing](https://antigravity.google/pricing)). The model lineup has moved on too. Per that page, the free plan now includes Gemini 4 Hydrogen, Claude Sonnet 5.5 and Opus 5.5 need a paid, non-trial Pro or Ultra subscription, and older models such as Gemini 3.8 Flash and the Claude 4.6 models no longer appear on the consumer plans (Gemini 3.8 Flash is still listed for Google Cloud business customers). At Google I/O on May 19, 2026, Google also launched Antigravity 2.0, a standalone desktop app for running several agents at once, plus a new CLI and an SDK ([TechCrunch](https://techcrunch.com/2026/05/19/google-launches-antigravity-2-0-with-an-updated-desktop-app-and-cli-tool-at-io-2026/)). Antigravity CLI replaces Gemini CLI for consumers: since June 18, 2026, Gemini CLI and the Gemini Code Assist IDE extensions no longer serve requests for Google AI Pro and Ultra subscribers or for the free Gemini Code Assist for individuals tier, so there is no free Gemini CLI any more. Gemini CLI still works with paid Gemini API keys and for organizations on Gemini Code Assist Standard or Enterprise ([Google Developers Blog](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli)). Model names further down describe the launch lineup.
{: .prompt-info }

The developer ecosystem is shifting fast, but **Google's new Antigravity IDE** marks one of the biggest transformations in coding workflows since the arrival of large language models. Widely understood to be a **VS Code fork** (Google hasn't said what it is built on, see [Visual Studio Magazine](https://visualstudiomagazine.com/articles/2025/11/21/googles-antigravity-ide-sparks-forking-debate.aspx)), Antigravity is more than "an editor with an AI sidebar." It's an **agent-first development environment** that treats AI as a core collaborator, not an accessory.

With access to Gemini and Claude models (at launch: **Gemini 3 Pro, Claude Sonnet 4.5, and GPT-OSS**), plus **vibe coding**, inline natural-language commands, browser automation, and artifact-based verification, Antigravity offers a glimpse into what modern software building can look like.

At launch it was **free during the preview period**. Today there is still a free tier with a weekly quota, and paid Google AI plans raise the limits.

This article explores how Antigravity works, why developers are excited, and why frontend engineers may experience the biggest productivity leap, thanks to native browser integration powered by a Chrome extension.

---

## **What Exactly Is Google Antigravity?**

Antigravity is an **AI-driven, agent-first IDE** built on top of the open-source codebase used by Visual Studio Code. Instead of simply suggesting code, it uses intelligent agents to:

* Plan tasks
* Update code
* Run commands
* Execute tests
* Operate a real browser
* Produce artifacts like diffs, screenshots, and recordings

This transforms the development experience into a **mission-control workflow**, where developers guide high-level outcomes and the agent handles the underlying steps.

#### **Official previews highlight several core pillars:**

* **AI Agents as first-class citizens**
* **Multi-model selection** (Gemini and Claude models; see the update above for the current list)
* **Vibe coding** for inline conversational editing
* **Browser subagent** for real-time UI validation
* **Artifacts** (screenshots, videos, diffs) for trustworthy results
* **Terminal & tool integration** for full-stack workflows

> This isn't "AI inside an editor."
>
> It's "an editor built around AI."

---

## **Multi-Model Support: A Developer's Dream**

Antigravity allows devs to switch between agent models depending on the task:

#### **Model families at launch (November 2025):**

* **Gemini 3 Pro** (Google's flagship reasoning model at the time)
* **Claude Sonnet 4.5** (strong reasoning + polished text output)
* **GPT-OSS** (OpenAI's open-weight models)

The lineup has changed since then. As of December 3, 2026, the current models per plan are listed on the [official pricing page](https://antigravity.google/pricing).

This flexibility is ideal because:

* Some tasks need deep reasoning (Gemini)
* Some need creativity or better coding patterns (Claude)
* Some require open-source compliance or local constraints (GPT-OSS)

Each model powers Antigravity's system of **task planning, editing, and verification**.

---

## **Vibe Coding: Natural Language Becomes the New Input Method**

One of Antigravity's most hyped features is **vibe coding**, a hybrid interaction model that lets developers:

* Highlight code
* Type a natural language request
* Or perform inline transformations using AI
* Or use command-style prompts that act like "verbal shortcuts"

Example:

> "Refactor this component, improve accessibility, and write tests."

Antigravity doesn't just *suggest* the changes. It produces a **plan**, updates the code, runs tests, and creates **artifacts** for the developer to validate.

This reduces repetitive manual work and keeps developers in the flow.

---

## **Browser Integration: The Game-Changer for Frontend Developers**

One of Antigravity's most transformative abilities is its **browser subagent**, enabled through a dedicated **Chrome extension**.

#### With it, the AI can:

* Launch your web app
* Click through UI flows
* Check layout rendering
* Record video walkthroughs
* Capture screenshots
* Detect errors or layout shifts
* Validate responsiveness
* Confirm bug fixes visually

This gives agents **real visibility into what's happening in the browser**, not just the code. For frontend developers, this is massive.

#### **Why it's revolutionary:**

* You can ask:
  "Fix the mobile navbar; it's overlapping the logo,"
  and the agent will **see the issue**, generate a fix, reload the browser, and confirm it's resolved.

* You can request visual demos, and the agent can **record the entire flow**.

* It removes countless context-switching steps:
  editor → browser → devtools → terminal → code → repeat.

This hands-on browser automation is a **first for mainstream IDEs**, and it could become the new normal. Browser agents do carry real risks, though, which we cover in [whether AI browser agents are safe yet](/posts/ai-browser-agents-safe-for-small-business/).

---

## **The Role of Artifacts: Build with Trust**

Instead of returning only text or code suggestions, Antigravity agents return **evidence**:

* Code diffs
* Execution plans
* Terminal logs
* Screenshots
* Video recordings

This "trust through artifacts" approach ensures:

* No hidden operations
* Easy validation of changes
* Better collaboration
* Reproducible bug reports
* Review-friendly workflows

Developers get full traceability, reducing risk and improving quality.

---

## **Terminal Access & Tooling Integration**

Antigravity agents can:

* Run terminal commands
* Install dependencies
* Execute builds
* Run tests
* Bootstrap new projects
* Migrate files

This is essential for tasks like:

* Setting up new frameworks (Next.js, React, Svelte, Angular)
* Running E2E tests
* Creating API stubs
* Managing CI/CD steps

The workflow feels like pairing with a senior engineer who executes tasks quickly and transparently.

---

## **Free Tier and Paid Plans: What You Actually Get**

The free preview from launch has been replaced by plan-based quotas. Per Google's [pricing page](https://antigravity.google/pricing), as of December 3, 2026:

* **Individuals ($0):** a baseline agent quota that refreshes weekly, with Gemini 4 Hydrogen, across the app, CLI, IDE extensions and Python SDK.
* **Google AI Pro:** a higher quota that refreshes every five hours, more Gemini 4 models, Claude Sonnet 5.5 and Opus 5.5 (non-trial subscriptions only), and optional AI credit overages.
* **Google AI Ultra:** the highest quota, refreshed every five hours, with full access to the partner models.
* **Business (Google Cloud):** seat plans from $30 per seat per month, or pay-as-you-go with no seat fee.

The free tier is enough to try real agent tasks, but heavy daily use will hit the weekly quota. For other no-cost options, see our list of [free AI coding tools for solo developers](/posts/best-free-ai-coding-tools-2026-solo-developers/).

---

## **Why Antigravity Could Reshape Frontend Engineering**

#### **1. Agents can see and interact with the UI**

This is something static code LLMs cannot match.

#### **2. Faster debugging and QA cycles**

By automating browser walkthroughs and UI validation.

#### **3. Shorter dev → test → deploy loops**

Because the browser, terminal, and editor all work in sync.

#### **4. Easier cross-browser testing**

Agents capture artifacts that help you validate changes across environments.

#### **5. High-level requests become implementable tasks**

Developers can focus on design, architecture, and supervision.

---

## **Getting Started**

To begin using Antigravity, you'll need to:

1. Install the Antigravity client (Mac/Windows/Linux)
2. Log into your Google account
3. Select your preferred model (the list depends on your plan)
4. Install the **Antigravity Chrome extension**
5. Create a workspace and start your first agent task

Once set up, you can start building with:

* Vibe coding
* Agent planning
* Browser walkthroughs
* Screenshot-based validation
* Code diffs & approvals

---

## **Sources**

* [Google Antigravity plans and models (official pricing page)](https://antigravity.google/pricing)
* [TechCrunch: Google launches Antigravity 2.0 with an updated desktop app and CLI tool at I/O 2026](https://techcrunch.com/2026/05/19/google-launches-antigravity-2-0-with-an-updated-desktop-app-and-cli-tool-at-io-2026/)
* [Visual Studio Magazine: Google's Antigravity IDE sparks forking debate](https://visualstudiomagazine.com/articles/2025/11/21/googles-antigravity-ide-sparks-forking-debate.aspx)

---

## **Final Thoughts**

Google Antigravity is one of the most ambitious AI development tools to date. By fusing **VS Code familiarity** with **agentic intelligence**, **multi-model capabilities**, and **browser integration**, it cements itself as a potential turning point for developers, especially frontend engineers.

As AI continues to evolve, [tools like Antigravity may redefine coding](/posts/best-ai-coding-assistants-2026-tested-and-ranked/) from a manual process into a **collaborative, agent-driven creation workflow**.
