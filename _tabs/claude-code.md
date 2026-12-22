---
title: "Claude Code & AI Coding Agents"
layout: page
permalink: /claude-code/
author: oceanofanything
description: "Hands-on guides to Claude Code, OpenCode, Cursor and Copilot: setup, real costs, limits and head-to-head comparisons."
icon: fas fa-code
order: 1
toc: false
---

This hub collects ScriptXeno's guides to AI coding agents: Claude Code, OpenCode, Cursor and GitHub Copilot, plus Kimi Code CLI and OpenClaw where they come up in comparisons. It is written for solo developers and small teams working out what to pay for, how to cut the bill, and what to check before giving an agent access to a real machine. Prices and plan limits changed several times in 2026, so every post states the date its numbers were checked. Use that date before relying on a figure.

## Start here

- [Best Free AI Coding Tools in 2026 for Solo Developers](/posts/best-free-ai-coding-tools-2026-solo-developers/): the tools with genuine no-credit-card free tiers as of August 2026, and why OpenCode with Opencode Zen's free models is the pick for agentic sessions.
- [How to Use Claude Code with Opencode Zen](/posts/claude-code-unlimited-opencode-zen/): step-by-step setup for running Claude Code against Opencode Zen models on Windows, macOS and Linux, including how to find the real model names.
- [Claude Code + Opencode Zen Cost Calculator](/posts/claude-code-opencode-zen-cost-calculator/): light, medium and heavy usage priced from Anthropic's published token rates, so you can see when Claude Max's flat fee starts to win.
- [Cursor vs Claude Code](/posts/cursor-vs-claude-code-comparison/): a terminal-first agent against a VS Code fork, compared on pricing changes, model access, survey data and security incidents, with a source for every number.
- [The Runaway AI Agent Bill](/posts/ai-agent-runaway-cost-controls-checklist/): a pre-flight checklist for capping spend before you leave an agent running unattended.

## Common questions

- **Is Claude Code free?** No. It needs a paid Claude plan. The closest free route is OpenCode with its own free models. Those models [no longer work from Claude Code](https://opencode.ai/docs/console/harnesses/), have usage limits, and in some cases use what you send to improve the model.
- **Claude Code or OpenCode?** Claude Code is the least setup between you and a working agent if you are happy paying Anthropic. OpenCode is open source, connects to more than 200 model providers, and can run at $0 on free or local models. OpenClaw does a different job (unattended email, messaging and browser automation), as [this comparison](/posts/github-copilot-vs-claude-code-vs-opencode/#where-openclaw-fits-and-where-it-doesnt) explains.
- **What should a small team buy?** If the team already works in GitHub pull requests, Copilot Business at $19 a seat is the safest default. Claude Code earns its higher price on heavy multi-file refactoring. See [Copilot vs Claude Code vs OpenCode](/posts/github-copilot-vs-claude-code-vs-opencode/).
- **What do I set up first?** A hard spend limit at the account or API key level, before the first unattended run. Then vet every agent skill before installing it; the [skills.sh credential theft checklist](/posts/skills-sh-credential-theft-campaign-checklist/) shows what to look for.

## All guides in this hub

{% include hub-list.html hub="claude-code" %}
