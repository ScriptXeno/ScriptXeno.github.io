---
title: "Open-Source AI Coding Agents (Dec 2026): The 9 Worth Using"
description: "The open-source AI coding agents worth using in December 2026: OpenCode, Cline, Codex CLI, Kilo Code, OpenHands, Pi and more, with local-model and MCP picks."
author: oceanofanything
date: 2026-12-28 09:00:00 +0530
categories: [AI Agents, Developer Platforms]
tags: [MCP, OpenCode, Claude Code, local llm]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-28-best-open-source-ai-coding-agents-images@main/2026-12-28-best-open-source-ai-coding-agents.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-28-best-open-source-ai-coding-agents-images@main/thumb-800w.webp
  alt: "A ledger of open-source AI coding agents with their licenses and GitHub stars, OpenCode 231,727 at the top and Roo Code struck through as shut down, beside the line: the agent is free, the model isn't"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---
The best open-source AI coding agent for most developers in December 2026 is OpenCode: it's MIT-licensed, has more GitHub stars than any other agent on this list (231,727), shipped a release on the day I checked, and works with almost any model, including local ones through Ollama. If you'd rather stay inside VS Code, pick Cline. If you already pay for ChatGPT, use Codex CLI. If you want an agent that keeps working on a server while your laptop is shut, look at OpenHands. None of them makes the tokens free: the code is open, the model is where the bill comes from.

I pulled stars, releases, licenses and languages with `gh api` on December 8, 2026, and read each project's README and official docs the same day. I didn't install or benchmark these agents for this post; for how small local models behave, I lean on [my own local LLM test](/posts/local-llm-for-coding-tested/). Prices are as of December 8, 2026. More guides on agentic coding live in the [Claude Code hub](/claude-code/).

## TL;DR

- Best overall: [OpenCode](https://github.com/anomalyco/opencode) (MIT). Terminal and desktop app, any provider, finds a local Ollama, LM Studio or vLLM server by itself.
- Best in VS Code: [Cline](https://github.com/cline/cline) (Apache-2.0), with [Kilo Code](https://github.com/Kilo-Org/kilocode) (MIT) as the pick if you also want an open-source JetBrains plugin and 500+ models at provider prices.
- Best with a ChatGPT plan: [Codex CLI](https://github.com/openai/codex) (Apache-2.0). `codex --oss` runs it on Ollama or LM Studio instead.
- Best for long, unattended tasks: [OpenHands](https://github.com/OpenHands/OpenHands) (MIT), now a self-hosted "Agent Canvas" that runs agents in Docker sandboxes, on a schedule or from webhooks.
- Newcomers worth knowing: [Pi](https://github.com/earendil-works/pi) (MIT, 126,165 stars, a minimal harness you extend yourself) and [Codewhale](https://github.com/codewhale-hq/Codewhale) (MIT, Rust, created January 2026).
- Gone or changed: Roo Code shut down on May 15, 2026. Continue's repo is no longer maintained. Aider hasn't tagged a release since August 2025. Gemini CLI now targets enterprise Code Assist customers. Crush isn't OSI open source.
- Cost: the agent is free; you pay for the model through an API key, a subscription, or your own GPU.

## How AI coding agents work

A coding agent is a loop around a language model. The agent sends the model your request plus a list of tools (read a file, edit a file, run a shell command, call an MCP server). The model answers with a tool call, the agent runs it, feeds the output back, and the loop repeats until the model says it's done or you stop it. The model decides what to do; the agent (people also call it the harness) decides which tools exist, what needs your approval, and how much of your repo fits into context. That's why the same agent can be excellent with one model and useless with another.

## The open-source AI coding agents compared

GitHub data pulled with `gh api` on December 8, 2026. "Local models" and "MCP" come from each project's README or docs, linked in the sections below.

| Agent | Interfaces | License | Stars | Latest release | Language | Local models | MCP |
|---|---|---|---|---|---|---|---|
| OpenCode | Terminal, desktop app (beta) | MIT | 231,727 | v2.4.6, Dec 8, 2026 | TypeScript | Ollama, LM Studio, vLLM (auto-detected) | Yes |
| Codex CLI | Terminal, IDE extension, desktop app | Apache-2.0 | 137,601 | rust-v0.174.0, Dec 4, 2026 | Rust | `--oss` with Ollama or LM Studio | Yes |
| Pi | Terminal, SDK, RPC | MIT | 126,165 | v1.8.0, Dec 3, 2026 | TypeScript | llama.cpp router, Ollama via config | Yes |
| OpenHands | Web UI (Agent Canvas), Docker | MIT | 95,122 | v1.50.0, Dec 7, 2026 | TypeScript | LM Studio, Ollama | Yes |
| Cline | VS Code, JetBrains, CLI, desktop app | Apache-2.0 | 72,114 | v4.1.28, Nov 26, 2026 | TypeScript | Ollama, LM Studio | Yes |
| Goose | Desktop app, CLI | Apache-2.0 | 57,425 | v1.62.0, Dec 4, 2026 | Rust | Loads local models in-process | Yes |
| Codewhale | Terminal, local web UI, ACP | MIT | 41,223 | v0.10.4, Nov 23, 2026 | Rust | Ollama, vLLM, SGLang | Yes |
| Qwen Code | Terminal, IDE plugins, desktop, web | Apache-2.0 | 31,200 | v0.29.6, Dec 7, 2026 | TypeScript | Ollama, vLLM | Yes |
| Kilo Code | VS Code, JetBrains, CLI | MIT | 28,241 | v7.8.40, Nov 27, 2026 | TypeScript | Ollama | Yes (marketplace) |

Stars measure attention, not quality. Kilo Code's CLI is a fork of OpenCode, so the two share a lot of code.

## OpenCode: the default pick

[OpenCode](https://github.com/anomalyco/opencode) calls itself "The open source AI coding agent", and on the numbers it's the clear leader: the most stars, an MIT license, and 14 GitHub releases in the 30 days to December 8, 2026 (v2.4.6 landed that morning). The repo moved from `sst/opencode` to `anomalyco/opencode`; the old address redirects. Press `Tab` to switch between its build agent (full access) and plan agent, which denies file edits and asks before running bash commands.

Install, per the README:

```bash
curl -fsSL https://opencode.ai/v2/install | bash
# or
npm i -g @opencode/cli@latest
```

Local models are where OpenCode is easiest. The [providers docs](https://opencode.ai/docs/providers/) say it probes `http://127.0.0.1:11434`, discovers Ollama models and adds them to `/models` "without an account connection", and it has built-in discovery for LM Studio and vLLM too. [MCP servers](https://opencode.ai/docs/mcp-servers/) work locally over stdio or remotely over Streamable HTTP.

The catch: OpenCode's free hosted models come with strings. The [Console docs](https://opencode.ai/docs/console/) list free models such as Big Pickle and DeepSeek V4.1 Flash Free, but most are free "for a limited time", and several retain your prompts or use them to improve the model. They also work only inside OpenCode: the [harness docs](https://opencode.ai/docs/console/harnesses) say other harnesses "receive HTTP `403` for those models, even with a Console API key." If you want predictable access, OpenCode Go costs $10 a month, with a 5-hour limit set at 20% of the monthly allowance ([Go docs](https://opencode.ai/docs/go/)). Change its defaults too: version 2 runs shell commands and opens files outside your project without asking, and my [OpenCode 2 guide](/posts/opencode-open-source-ai-agent/) has a config that stops that. For OpenCode next to paid tools, see [GitHub Copilot vs Claude Code vs OpenCode](/posts/github-copilot-vs-claude-code-vs-opencode/).

## Cline: the best open-source agent for VS Code

[Cline](https://github.com/cline/cline) describes itself as "The open source coding agent in your IDE, terminal, & desktop!" Every file edit shows up as a diff you can review, every command and edit needs your approval unless you turn on auto-approve, and checkpoints let you undo the agent's work. A Plan mode explores and asks questions before Act mode touches anything.

The README lists Anthropic, OpenAI, Google, OpenRouter, Bedrock, Azure, Vertex, Groq, Cerebras, "Ollama / LM Studio" and any OpenAI-compatible API. MCP servers are first-class; in the CLI you manage them with `cline mcp`. The CLI also does headless runs, cron-scheduled agents and chat connectors for Slack and Telegram:

```bash
npm i -g cline
cline "Run tests and fix any failures"
```

The catch: Cline is not open source everywhere. Its own README says "Currently we are not open-sourcing JetBrains plugins", so the JetBrains version is closed. On billing, the [model docs](https://docs.cline.bot/getting-started/selecting-your-model) recommend Cline's own credits or ClinePass at a "Flat $9.99/month subscription", but you can bring your own keys or run local models at "zero per-request costs."

## Kilo Code: VS Code and JetBrains, with 500+ models at cost

[Kilo Code](https://github.com/Kilo-Org/kilocode) is MIT-licensed and runs in VS Code, JetBrains and the terminal. Its CLI is a fork of OpenCode, and the JetBrains plugin lives in the same open repo, which makes Kilo the fully open choice if your team is split between the two IDEs. It ships Code, Plan, Ask and Debug agents and a marketplace for agents, skills and MCP servers.

```bash
npm install -g @kilocode/cli
kilo run --auto "run tests and fix any failures"
```

The `--auto` flag "auto-approves permission prompts unless a rule explicitly denies the action", which is what you want in CI and what you don't want on your laptop. The [pricing page](https://kilo.ai/pricing) says the platform is "Free for individuals", the gateway charges "exact provider rates with no markup", and an "Auto Free" option "routes to free models through Kilo Gateway where available." It does list a 5% credit purchase processing fee.

The catch: Kilo's own [Ollama guide](https://github.com/Kilo-Org/kilocode/blob/main/packages/kilo-docs/pages/ai-providers/ollama.md) is blunt about local models: they are "much more likely to get stuck in loops, fail to use tools properly or produce syntax errors in code", and it asks for 24 GB of VRAM or 32 GB of unified memory to run its recommended `qwen3-coder:30b` at decent speed.

## Codex CLI: best if you already pay for ChatGPT

[Codex CLI](https://github.com/openai/codex) is OpenAI's terminal agent, written in Rust and licensed Apache-2.0. It also has an IDE extension for VS Code, Cursor and Windsurf, and a desktop app (`codex app`).

```bash
npm install -g @openai/codex
codex
```

Sign in with ChatGPT and usage comes out of your plan: the [Codex pricing page](https://learn.chatgpt.com/docs/pricing) lists Free ($0), Go ($8), Plus ($20) and Pro (from $100) a month; Free is pitched as a way to "Explore Codex capabilities on quick coding tasks" with no published allowance. With an API key, "API-key sessions use separate API pricing." For local models, the [advanced config docs](https://learn.chatgpt.com/docs/config-file/config-advanced) say Codex can run against a local open-source provider such as Ollama or LM Studio when you pass `--oss`. MCP servers are added with `codex mcp add` and can be stdio or Streamable HTTP ([MCP docs](https://learn.chatgpt.com/docs/extend/mcp)).

The catch: the open-source repo is the local agent. Codex Web, OpenAI's cloud agent, is a separate hosted product, and the docs and defaults revolve around OpenAI models and ChatGPT sign-in. If you mainly want Claude or a mix of providers, OpenCode or Cline fit better.

## OpenHands: for autonomous, long-running work

[OpenHands](https://github.com/OpenHands/OpenHands) is no longer just an agent. Its README now introduces "Agent Canvas", "the self-hosted developer control center for coding agents and automations." It runs the OpenHands agent by default, but can also drive Claude Code, Codex, Gemini CLI, Pi, OpenCode or any Agent Client Protocol (ACP) agent, locally, in Docker, on VMs or on OpenHands Cloud. Automations run on a schedule or on webhooks from Slack, GitHub and Linear.

Two install routes from the README. The first runs the agent server directly on your machine, and the README warns that "the agent will have full access to your filesystem!":

```bash
npm install -g @openhands/agent-canvas   # needs Node.js 24+ and uv
agent-canvas
```

The second runs it in Docker, which is the one I'd use:

```bash
docker run -it --rm -p 127.0.0.1:8000:8000 \
  -e AGENT_CANVAS_ALLOW_LAN_SESSION_KEY=true \
  -v openhands-state:/home/openhands/.openhands \
  -v "${PROJECTS_PATH}:/projects" \
  ghcr.io/openhands/agent-canvas:1.50.0
```

[MCP support](https://docs.openhands.dev/openhands/usage/settings/mcp-settings) covers SSE, Streamable HTTP and stdio.

The catch: local models need real hardware. The [local LLM docs](https://docs.openhands.dev/openhands/usage/llms/local-llms) recommend Qwen3.6-35B-A3B and a GPU with "at least 24GB of VRAM" or an Apple Silicon Mac with 64 GB, and say Ollama needs a context of at least 22,000 tokens. For a single terminal agent, it's overkill.

## Goose: a general agent built around MCP

[Goose](https://github.com/aaif-goose/goose) moved from `block/goose` to `aaif-goose/goose` and is now part of the Agentic AI Foundation at the Linux Foundation. It's Apache-2.0, written in Rust, and covers "coding, research, writing, automation, and data analysis", with a desktop app for macOS, Linux and Windows and a CLI:

```bash
curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash
```

It connects tools and data through MCP, talks to "over 85 providers", and it can "Load local models directly inside goose, without a separate model server", so you don't need Ollama running at all.

The catch: it's a generalist, and the repo now leads with oi-kit, an alpha Rust toolkit for building your own agents. If all you do is code, OpenCode or Cline is the more focused choice.

## Pi: the minimal harness that took off

[Pi](https://github.com/earendil-works/pi) is the strongest newcomer of the year by attention: created in August 2025, 126,165 stars by December 8, 2026, MIT licensed. It's "a minimal, extensible agent harness that you can make your own", and its README points to OpenClaw as a real-world integration. It "skips features like sub-agents and plan mode" on purpose; you add them with extensions, skills and Pi packages, or ask Pi to build them.

```bash
npm install -g --ignore-scripts @earendil-works/pi-coding-agent   # Node.js 22.19+
pi
```

It has [MCP support](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/mcp.md) over stdio and Streamable HTTP (`pi mcp add ...`), and its [models docs](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/models.md) cover a llama.cpp router plus Ollama, LM Studio and vLLM through `models.json`.

The catch, in the README's own words: "Pi does not include a built-in permission system for restricting filesystem, process, network, or credential access." It runs with your user's permissions, and the docs give Docker and micro-VM patterns if you want a boundary. Also, issues and PRs from new contributors are auto-closed by default and reviewed later.

## Qwen Code: open agent, paid sign-in

[Qwen Code](https://github.com/QwenLM/qwen-code) is Alibaba's Apache-2.0 terminal agent, with IDE plugins, a desktop app, a web UI and chat integrations. It speaks OpenAI, Anthropic, Gemini and Qwen APIs, and works with "local model (Ollama / vLLM)". Skills, sub-agents and MCP work from the first session.

```bash
npm install -g @qwen-code/qwen-code@latest   # Node.js 22+
qwen
```

The catch: the free Qwen OAuth tier that made it popular is gone. The [authentication guide](https://qwenlm.github.io/qwen-code-docs/en/users/configuration/auth/) now requires "a Qwen account with an active Plus or Pro subscription" for Qwen OAuth; otherwise you bring an API key or a local model. A separate Qwen Code 1.0 Preview brings in agent harness features from Alibaba's Qoder.

## Codewhale: a Rust newcomer with receipts

[Codewhale](https://github.com/codewhale-hq/Codewhale) was created in January 2026 and had 41,223 stars by December 8. It's MIT-licensed Rust, with a terminal app, a headless `codewhale exec` for CI, a local web client and an ACP server for editors like Zed. DeepSeek is the default provider, but it lists 50+ providers plus Ollama, vLLM and SGLang, and the README says that "if no key is configured and a local Ollama server responds, Codewhale offers its models on your first message."

```bash
npm install -g codewhale
codewhale
```

What sets it apart is `/receipts`, a record of changed files, commands, MCP calls and approvals for each session, and `/undo` to revert the last turn.

The catch: it's pre-1.0 (v0.10.4), the VS Code extension is community-maintained, and a project this young hasn't had time to prove it will be around in two years.

## Open-source agents that died, stalled or changed

These still turn up on "best open source AI coding agent" lists, so here's where each stands on December 8, 2026:

- Roo Code is dead. The repo is archived and its README says "The Roo Code Extension was shut down on May 15th." It points users to [Zoo Code](https://github.com/Zoo-Code-Org/Zoo-Code), a community fork (Apache-2.0, 2,177 stars, v3.100.0 on December 5, 2026), and to Cline.
- Continue is finished. Its README says the repo "is no longer actively maintained and is read-only for all users", after a final 2.0.0 release (the last tagged release is from June 19, 2026). It still installs, but nobody is fixing it.
- Aider (Apache-2.0, 50,398 stars) is one of the oldest agents here and still works, but its last tagged release is v0.86.0 from August 9, 2025, and the last commit on the main branch is from May 22, 2026. I found no MCP support in its docs. If you use it with Ollama, its [Ollama docs](https://aider.chat/docs/llms/ollama.html) warn that Ollama "silently discards context that exceeds the window."
- Gemini CLI (Apache-2.0, 109,763 stars) is maintained, but its README now says "No free tier or Google AI plans": free and Google AI Pro users moved to Antigravity CLI on June 18, 2026, and Gemini CLI targets Gemini Code Assist Standard and Enterprise customers. It also only talks to Gemini models.
- Crush from Charm (29,302 stars) is a good terminal agent, but its license is FSL-1.1-MIT, the Functional Source License with an MIT future license. That's source-available, not OSI open source, so it's outside this list.
- Open Interpreter (Apache-2.0, 69,040 stars) is now "a coding agent optimized for low-cost models", forked from Codex, at release 0.0.71.
- Kimi Code CLI (MIT, 8,385 stars), Moonshot's terminal agent, is open source but far smaller than the nine above.

## Open source doesn't mean free tokens

Every agent above is free to download. The model isn't, and that's where the money goes. You have four ways to pay:

1. Your own hardware. Local models cost nothing per request, but the bar is higher than most guides admit. In [my local LLM test](/posts/local-llm-for-coding-tested/), the best small model passed 8 of 12 coding tasks against 12 of 12 for Claude Haiku and Sonnet, and on a 4 GB laptop GPU a 3B model dropped from 67 to 23 tokens per second once I set the 64k context that Ollama recommends for coding agents. OpenHands and Kilo both point to 24 GB of VRAM for real agent work.
2. API keys at provider rates. You pay per token. In that same test, 12 short headless Claude Code calls cost $0.12 on Haiku and $2.26 on Sonnet, because every call carries the agent's system prompt and tool definitions. Gateways like Kilo's pass provider prices through with no markup.
3. A subscription. ChatGPT plans cover Codex CLI (Go is $8 a month, Plus $20), OpenCode Go is $10, ClinePass is $9.99, and Qwen OAuth needs a Qwen Plus or Pro subscription.
4. Free hosted models. OpenCode, Kilo's Auto Free and Cline all offer some, but they're rate-limited, time-limited, or paid for with your data. Read the data terms before you paste in a client's code.

So "free unlimited AI coding agent" only really exists in one form: an open-source agent on a local model, on hardware you already own. Everything else has a meter somewhere. My [free AI coding tools guide](/posts/best-free-ai-coding-tools-2026-solo-developers/) tracks which free tiers still exist.

## Which open-source coding agent I'd pick

- Free, with local models: OpenCode. It finds Ollama, LM Studio or vLLM on its own and needs no account. Runner-up: Codex CLI with `--oss`. Set the context window to at least 64k and expect a 24 GB GPU to be the comfortable minimum.
- With Claude or GPT API keys: OpenCode in the terminal, Cline in the editor. Both take nearly any provider, so you can switch models without switching tools.
- With a ChatGPT subscription: Codex CLI. Your plan already covers it.
- VS Code users: Cline. Choose Kilo Code instead if half your team is on JetBrains, since Kilo's JetBrains plugin is open source and Cline's isn't.
- Autonomous or long tasks: OpenHands Agent Canvas in Docker, on a server, with schedules or webhooks. For CI jobs inside an existing pipeline, `kilo run --auto` or `cline` headless are lighter.
- You want to build your own workflow: Pi. Minimal on purpose, and you'll need to sandbox it yourself.

## Security gotchas before you let one loose

- Know the permission model. Cline and Codewhale ask before mutating commands by default, OpenCode allows almost everything unless you add rules (its plan agent denies edits), Pi has no permission system at all, and flags like `--auto` approve almost everything. Run the permissive modes in a container or a throwaway VM.
- Mount only what the agent needs. OpenHands' Docker setup gives the agent every project under `PROJECTS_PATH`; point it at a dedicated folder, not your home directory.
- Keep MCP servers few and trusted. OpenCode's docs note that "MCP tools consume model context", and every server is code you're running. My [MCP servers guide](/posts/best-mcp-servers-claude-code/) has a checklist.
- Review the diff like a stranger wrote it. Small local models write plausible code that misses edge cases, and big models still get things wrong. An [AI code review tool](/posts/ai-code-review-tools/) or a human reviewer belongs between the agent and `main`.

## FAQ

### What is the best open source AI coding agent?

For most developers in December 2026, OpenCode: MIT license, 231,727 GitHub stars, 14 releases in the last 30 days, and support for almost any model including local ones. Cline is the best open-source option inside VS Code, and Codex CLI is the best fit if you have a ChatGPT plan.

### Is there a free unlimited AI coding agent?

Only if you supply the model yourself. An open-source agent like OpenCode, Cline or Codex CLI pointed at a local Ollama model has no usage cap, but you need a strong GPU (24 GB of VRAM is the comfortable minimum for agent work) and you'll get lower quality than hosted frontier models. Free hosted models in OpenCode, Kilo and Cline all have limits.

### Is Cline open source?

Yes. The Cline VS Code extension, CLI, SDK and desktop app are Apache-2.0 on [GitHub](https://github.com/cline/cline). The JetBrains plugin is the exception: Cline's README says it is not open-sourcing its JetBrains plugins.

### What happened to Roo Code?

Roo Code was shut down on May 15, 2026, and its GitHub repo is archived. The README recommends Zoo Code, a community fork, or Cline, the project Roo Code was originally forked from.

### Can I use an open-source coding agent with Ollama?

Yes. OpenCode detects a local Ollama server automatically, Codex CLI uses it with `--oss`, and Cline, Kilo Code, Qwen Code, Codewhale, Pi and OpenHands can all be pointed at it. Raise Ollama's context window first: its default is small, and agents need tens of thousands of tokens of context.

### Is OpenCode better than Claude Code?

Claude Code is proprietary and built for Anthropic's models; OpenCode is MIT-licensed and runs nearly any model. If you want to switch providers or run locally, OpenCode wins. If you're happy on Claude, Claude Code is simpler.

Pick one agent, give it a week on a real repo, and judge it on the diffs it produces, not on its star count.
