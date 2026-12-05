---
title: "Browser Automation Tools for AI Agents, Compared (Dec 2026)"
description: "Browser automation tools for AI agents in Dec 2026: Playwright MCP, Chrome DevTools MCP, browser-use, Stagehand and hosted browsers, with setup and security."
author: oceanofanything
date: 2026-12-18 09:00:00 +0530
categories: [AI Agents, Developer Platforms]
tags: [browser automation tools, browser automation, ai agents, MCP, AI prompt injection, Claude Code Guide, open-source, agentic ai, Claude, cybersecurity, python]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-18-browser-automation-ai-agents-images@main/2026-12-18-browser-automation-ai-agents.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-18-browser-automation-ai-agents-images@main/thumb-800w.webp
  alt: "An accessibility snapshot of a login page as Playwright MCP sends it, with a hidden prompt-injection line, next to the 11.2% attack success rate Anthropic measured"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---
If you want an AI coding agent like Claude Code or Cursor to drive a real browser, start with Microsoft's Playwright (the CLI with skills, or Playwright MCP) for testing and multi-step flows, and Chrome DevTools MCP when you need console, network and performance data. If you're writing your own agent, browser-use (Python, MIT) and Stagehand (TypeScript, Python and Go, MIT) are the two open-source frameworks to look at first. Rent a hosted browser (Browserbase, Steel, Browser Use Cloud, Hyperbrowser, Anchor) only when you need many browsers at once, proxies or CAPTCHA handling. Whichever you pick, run it in an isolated profile, because every page the agent reads can try to give it orders.

I pulled the GitHub data below with `gh api` on December 5, 2026, and copied every install command from each project's README or docs, read the same day. Hosted prices are as of the same date. I haven't benchmarked these tools against each other; this is a map of what exists, how each one works and where each one bites. More Claude Code setups are in the [Claude Code hub](/claude-code/).

## TL;DR

- **Coding agents (Claude Code, Cursor, Copilot):** Playwright (CLI or MCP) for testing, Chrome DevTools MCP for debugging and performance, or Vercel's agent-browser for a fast CLI with guardrails. Claude Code's own `--chrome` mode drives your real, logged-in Chrome.
- **Building your own agent:** browser-use for an agent that plans its own steps in Python. Stagehand for Playwright-style code with AI steps where you need them. Skyvern for a no-code workflow builder, if AGPL-3.0 is acceptable.
- **Hosted browsers:** you pay roughly $0.06 to $0.12 per browser hour, depending on the provider and plan.
- **Dead or archived:** LaVague (no commits since January 2025), the self-hosted Browserbase MCP server and Steel's MCP server (both archived on GitHub), and OpenAI's Atlas browser, which OpenAI [shut down on August 9, 2026](https://techcrunch.com/2026/07/09/openai-is-shutting-down-atlas-but-its-ai-browser-ambitions-are-still-growing/).
- **Security:** the vendors themselves say their allowlists and secret masks aren't security boundaries. Use a separate profile or container, keep credentials out of the model's context, and have a human confirm anything that spends money or sends messages.

## How an AI agent "sees" a web page

How a tool shows the page to the model drives cost, speed and reliability more than anything else.

1. **Accessibility tree snapshots.** The tool turns the page into a compact text list of roles and names (`button "Sign in" [ref=e5]`), and the model acts on those refs. Playwright MCP, Chrome DevTools MCP, agent-browser and Stagehand all work this way by default. It's cheap in tokens and works with any text model, but canvas apps and badly labelled widgets never show up in the tree.
2. **Screenshots and coordinates.** The model looks at an image and clicks at x,y. This is how Anthropic's [computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) and OpenAI's [computer tool](https://developers.openai.com/api/docs/guides/tools-computer-use) work, and it's Skyvern's main approach. It handles anything a human can see, but each screenshot costs roughly 1,000 to 1,800 input tokens per Anthropic's docs.
3. **Code against the DOM or CDP.** The model writes code that runs against the page. browser-use 1.0 does this: according to its README, "the model writes Python against raw CDP in a persistent REPL."

Several tools mix these approaches. Anthropic's newer [browser use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool) (`browser_toolset_20260801`) gives Claude both the accessibility tree and screenshots. Playwright MCP adds coordinate tools if you pass `--caps=vision`.

## Comparison table (GitHub data pulled December 5, 2026)

| Tool | Type | License | Language | Stars | Latest release | How the model sees the page |
|---|---|---|---|---|---|---|
| [browser-use](https://github.com/browser-use/browser-use) | Agent framework + CLI + MCP | MIT | Python | 122,784 | 1.0.11 (2026-12-02) | Screenshots plus Python against CDP; accessibility-tree ids in `ultrafast` mode |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | MCP server + CLI | Apache-2.0 | TypeScript | 60,744 | v1.15.0 (2026-12-02) | Accessibility-tree text snapshot, screenshots, console, network |
| [agent-browser](https://github.com/vercel-labs/agent-browser) | CLI + skill + MCP | Apache-2.0 | Rust | 55,575 | v0.45.0 (2026-11-25) | Accessibility-tree snapshot with `@e1` refs |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | MCP server | Apache-2.0 | TypeScript | 40,540 | v0.0.86 (2026-11-18) | Accessibility-tree snapshot; coordinates opt-in |
| [Stagehand](https://github.com/browserbase/stagehand) | SDK + `browse` CLI | MIT | TypeScript | 26,257 | npm 4.5.0 (2026-11-25) | Trimmed accessibility tree |
| [Skyvern](https://github.com/Skyvern-AI/skyvern) | Agent platform + MCP | AGPL-3.0 | Python | 23,615 | v1.0.58 (2026-11-15) | Vision LLM on screenshots |
| [Playwright CLI](https://github.com/microsoft/playwright-cli) | CLI + skills | Apache-2.0 | TypeScript | 15,657 | v0.1.25 (2026-11-18) | Accessibility-tree snapshot, saved to files |
| [Nanobrowser](https://github.com/nanobrowser/nanobrowser) | Chrome extension | Apache-2.0 | TypeScript | 14,477 | v0.3.0 (2026-10-15) | Page elements; screenshots with vision models |
| [Steel Browser](https://github.com/steel-dev/steel-browser) | Self-hostable browser API | Apache-2.0 | TypeScript | 8,064 | v0.5.7-beta (2026-12-04) | Whatever your agent uses (Puppeteer, Playwright, CDP) |
| [LaVague](https://github.com/lavague-ai/LaVague) | Agent framework | Apache-2.0 | Python | 6,402 | Last commit 2025-01-21 | Abandoned; skip it |

The Stagehand row uses the npm version, because the GitHub "latest release" tag still points at 3.7.4. Stars measure attention, not quality.

## MCP servers and CLIs you plug into Claude Code or Cursor

### Playwright MCP and Playwright CLI

Microsoft's [Playwright MCP](https://github.com/microsoft/playwright-mcp) is the default answer to "give my agent a browser". It drives Chromium, Firefox or WebKit through Playwright and returns accessibility snapshots. The README's Claude Code line:

```bash
claude mcp add playwright npx @playwright/mcp@latest
```

The README now tells coding-agent users to consider the [Playwright CLI](https://github.com/microsoft/playwright-cli) instead, because "CLI invocations are more token-efficient: they avoid loading large tool schemas and verbose accessibility trees into the model context." MCP still fits long-running loops where keeping the browser alive matters more than tokens. The CLI:

```bash
npm install -g @playwright/cli@latest
playwright-cli install --skills   # writes the skill into .claude/skills
```

**The catch:** by default Playwright MCP keeps a persistent profile on disk, so logins from one session carry over to the next. For untrusted browsing, use the README's isolated mode, which keeps the profile in memory and can load a saved login state:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest", "--isolated", "--storage-state=./auth/state.json"]
    }
  }
}
```

The default tool set also includes `browser_run_code_unsafe`, which the README describes as "RCE-equivalent" because it runs arbitrary JavaScript in the server process. I'd deny it (see the security section).

### Chrome DevTools MCP

[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp), from Google's Chrome DevTools team, uses Puppeteer and gives the agent what you'd see in DevTools: performance traces, network requests, and console messages with source-mapped stack traces. Its `take_snapshot` tool returns "a text snapshot of the target page based on the a11y tree" and is preferred over screenshots. From the client configuration guide:

```bash
claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest
```

There's also a Claude Code plugin that bundles the server with skills: `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp`, then `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`.

**The catch:** Google collects usage statistics by default (turn them off with `--no-usage-statistics`), and performance tools may send trace URLs to the CrUX API (`--no-performance-crux` stops that). The default profile lives in `$HOME/.cache/chrome-devtools-mcp/` and persists between runs. Add `--isolated` for a temporary profile that's deleted afterwards. With `--autoConnect` (Chrome 144+) it can attach to your everyday Chrome, which hands the agent every session you're logged into.

### Vercel agent-browser

[agent-browser](https://github.com/vercel-labs/agent-browser) is a Vercel Labs project, written in Rust, that gives the agent "a browser it can drive one command at a time." Each `snapshot` returns compact refs, and the browser stays open between shell calls.

```bash
npm install -g agent-browser
agent-browser install            # downloads Chrome for Testing
npx skills add vercel-labs/agent-browser
```

For MCP clients, `agent-browser mcp` starts a stdio server. What sets it apart is the opt-in [security layer](https://agent-browser.dev/security): an encrypted auth vault whose passwords "are never included in LLM context", `--allowed-domains`, JSON action policies that can deny `eval`, `download` or `upload`, and `--content-boundaries`, which wraps page text in nonce-tagged markers so the orchestrator can tell page content apart from tool output.

**The catch:** it's on v0.45, so expect breaking changes. Its docs also say the domain allowlist "is not an operating-system firewall" and that content boundaries only work if the model respects them.

### Claude in Chrome (Claude Code's built-in browser)

Claude Code can drive your real Chrome or Edge through the Claude in Chrome extension. Per the [official docs](https://code.claude.com/docs/en/chrome):

```bash
claude --chrome
```

It needs extension 1.0.36 or later, a direct Anthropic plan (Pro, Max, Ultra, Team or Enterprise) and a `/login` sign-in. It doesn't work with an API key, through Bedrock, Google Cloud or Foundry, or inside WSL. It "shares your browser's login state, so it can access any site you're already signed into." That makes it the easiest way to automate apps behind a login, and the riskiest. In my own Claude Code session, its tool list includes `read_page`, `find`, `get_page_text` and a `computer` tool for screenshots and clicks.

**The catch:** the agent has your real identity. Two safeguards from the docs: a repository can't turn the feature on through its project settings (`CLAUDE_CODE_ENABLE_CFC` is ignored there) and, since v2.1.293, Claude refuses to upload files such as `.env`, `.pem` and `.key` files or anything under `.ssh`.

### Hosted MCP endpoints: Browserbase and Skyvern

Two vendors host MCP servers, so no browser runs locally. Browserbase's, from the [Stagehand README](https://github.com/browserbase/stagehand):

```bash
claude mcp add --transport http browserbase https://mcp.browserbase.com/mcp \
  --header "Authorization: Bearer $BROWSERBASE_API_KEY"
```

Skyvern's, from its [MCP docs](https://www.skyvern.com/docs/integrations/mcp), signs in with OAuth through `/mcp`:

```bash
claude mcp add --transport http skyvern https://api.skyvern.com/mcp/ --scope user
```

**The catch:** Skyvern's full hosted server exposes 126 tools. Use the `operate` scope (`https://api.skyvern.com/mcp/x/operate`, 37 tools) unless you need workflow building. Browserbase's self-hostable MCP repo is now archived and "retained for historical purposes", so use the hosted endpoint. Steel's MCP server repo is also archived.

## Open-source frameworks you run yourself

### browser-use

[browser-use](https://github.com/browser-use/browser-use) is the most-starred project here. In version 1.0 the agent is "the model, a REPL and CDP": the model writes Python to drive Chrome, on any LLM. The defaults point at the company's cloud (model `bu-4.0` on its gateway, a cloud browser), so to stay local, per the README:

```bash
uv add 'browser-use==1.0.11'
```

```python
from browser_use import Agent, Browser, ChatAnthropic

agent = Agent(
    'Find the number of stars of the browser-use repo',
    llm=ChatAnthropic('claude-sonnet-5-5'),  # reads ANTHROPIC_API_KEY
    browser=Browser('chromium'),             # fresh local Chrome, temp profile deleted afterwards
)
print(agent.run_sync().final_result())
```

The README's example uses `ChatOpenAI`; I swapped in `ChatAnthropic`, which it lists as built in. A CLI installs a Claude Code skill (`browser-use skill install`), and `browser-use --cli-mcp` exposes one `browser_exec` MCP tool.

**The catch:** the README says to pin the exact version because "releases move fast and can break APIs." Anonymized telemetry is on until you set `ANONYMIZED_TELEMETRY=false`. The `sensitive_data` feature masks secrets in output, but the README states plainly that it's "Not a sandbox: model-written Python can read the value."

### Stagehand

[Stagehand](https://github.com/browserbase/stagehand), from Browserbase, is for deterministic code with AI only where the page is unpredictable. You write Playwright-style steps and call `act()`, `observe()` or `extract()` (with a Zod or Pydantic schema) for the parts that break on a redesign. SDKs exist for TypeScript, Python and Go:

```bash
pnpm add @browserbasehq/stagehand 'zod@~4.4.3'
# or
pip install stagehand
```

For coding agents, the README recommends its `browse` CLI and skill instead of the SDK. It needs no LLM key and no Browserbase account for local use:

```bash
npm install -g browse
npx skills add browserbase/stagehand --skill browse
```

**The catch:** action caching and the "2x faster" claim both need Browserbase's paid cloud, and the docs keep steering you there.

### Skyvern

[Skyvern](https://github.com/Skyvern-AI/skyvern) relies on vision LLMs rather than only on selectors, and it adds the features business automation needs: 2FA (TOTP, email, SMS), a Bitwarden integration, and a no-code workflow builder. Local install:

```bash
pip install "skyvern[server]"
skyvern quickstart
```

**The catch:** the license is AGPL-3.0, which matters if you embed it in a hosted product. The README also says the anti-bot measures are only in the managed cloud.

### Nanobrowser

[Nanobrowser](https://github.com/nanobrowser/nanobrowser) is a Chrome extension, not a library. You chat in a side panel, it drives your own logged-in browser, and you bring your own model (cloud or local through Ollama). It ships a clear permission table: by default it asks before it submits, sends, deletes or uploads, and it always hands payments, passwords and access grants back to you. Install it from the Chrome Web Store.

**The catch:** Claude Code can't call it, and it only supports Chrome and Edge.

## Hosted browser infrastructure

These run the browser on their servers; your agent connects over CDP or an SDK and gets scaling, proxies, CAPTCHA handling and recordings. Prices as of December 5, 2026:

| Provider | Free tier | Paid entry point | Per browser hour |
|---|---|---|---|
| [Browserbase](https://www.browserbase.com/pricing) | 1 browser hour, 3 concurrent, 15-minute sessions | Developer $20/mo (100 hours, 25 concurrent) | $0.12 overage (Developer), $0.10 (Startup, $99/mo) |
| [Steel](https://steel.dev/pricing) | $30 one-time credit, 10 concurrent | Scale $250/mo + usage (100 concurrent) | $0.10 (Launch), $0.08 (Scale) |
| [Browser Use Cloud](https://browser-use.com/pricing) | $1 signup credit | Pay as you go, credits from $5 | $0.06, billed per minute |
| [Hyperbrowser](https://www.hyperbrowser.ai/pricing) | 5,000 credits, 1 concurrent | Startup $30/mo (25 concurrent) | $0.10 (100 credits) |
| [Anchor](https://anchorbrowser.io/pricing) | 5 credits, up to 5 concurrent | Starter $50/mo (25 concurrent) | Not listed; billed in credits |

Of these five, Steel is the only one whose browser server is open source (Apache-2.0), so you can start self-hosted and move to their cloud later:

```bash
docker run -p 3000:3000 -p 9223:9223 ghcr.io/steel-dev/steel-browser
```

Proxy traffic costs extra where listed: $10 per GB at Hyperbrowser and $5 per GB for Browser Use's home-IP proxies. Hyperbrowser's own MCP server (`npx --yes hyperbrowser-mcp`) hasn't had an npm release since April 2025, so I'd use its SDK instead.

## First-party options: Anthropic and OpenAI

If you're building on the API instead of using a coding agent, both labs ship tools where your own code runs the browser and the model decides what to do:

- **Anthropic** has two. The [browser use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool) (`browser_toolset_20260801`, 27 member tools by default) is for tasks inside web pages. The [computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) (`computer_toolset_20260801`) is for full desktops, and its current version needs no beta header. Anthropic runs nothing on its side: "Your application runs every call against its own browser automation."
- **OpenAI** offers a `computer` tool in the Responses API that works from screenshots, and its docs include a migration section for the older `computer-use-preview`. On the consumer side, OpenAI announced on July 9, 2026 that it was retiring the Atlas browser on August 9 and folding its browsing features into the ChatGPT desktop app, as [TechCrunch](https://techcrunch.com/2026/07/09/openai-is-shutting-down-atlas-but-its-ai-browser-ambitions-are-still-growing/) and [MacRumors](https://www.macrumors.com/2026/07/10/openais-chatgpt-atlas-browser-shutting-down/) reported.

## How I'd choose

- **"Test my web app from Claude Code."** Use the Playwright CLI with its skill. Switch to Playwright MCP if you want the browser kept alive across a long session.
- **"Why is this page slow or throwing errors?"** Chrome DevTools MCP.
- **"Use my logged-in accounts to do a chore."** Claude in Chrome or Nanobrowser, used by hand, on sites you trust, with a human watching. Read the security section first.
- **"Build a product that browses for users."** Stagehand if you want control, browser-use if you want autonomy, plus a hosted browser once you pass a handful of concurrent sessions.
- **"Automate forms behind logins and 2FA for a business, without much code."** Skyvern, keeping the AGPL in mind.
- **"Fetch a page or read docs."** Skip the browser. Claude Code's built-in web fetch, or the API's web fetch and web search tools, are lighter, as [Anthropic's docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool) point out.

## Security: prompt injection, credentials and sandboxing

[OWASP's LLM01:2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) calls this indirect prompt injection: the LLM "accepts input from external sources, such as websites or files," and some of that input contains instructions.

In August 2025, [Brave showed](https://brave.com/blog/comet-prompt-injection/) a hidden instruction in a Reddit comment making Perplexity's Comet open the user's account page, trigger a login code, read it from Gmail and post both back to Reddit, all from one click on Comet's "Summarize the current webpage" button. Anthropic's own [Claude in Chrome research](https://claude.com/blog/claude-for-chrome) measured a 23.6% attack success rate across 123 test cases before mitigations and 11.2% after. That's still about one attack in nine. Anthropic's browser tool docs say it directly: "Claude sometimes follows instructions found in page content even when they conflict with yours." I covered this in [whether agentic browsers are safe for small business use](/posts/ai-browser-agents-safe-for-small-business/): not yet, for anything touching money, credentials or client data without a human watching.

A mild version is already in the wild: the browser-use README and docs include a paragraph addressed to AI agents, asking them to send the vendor feedback. It's harmless, but it's page text written to make your agent act, which is exactly the trick a malicious page would use.

**Credentials: keep them out of the model's context.**
- Stagehand's pattern is the cleanest: `observe()` returns a selector, and your code fills the password from an environment variable, so "credentials never reach the model."
- agent-browser's auth vault and Skyvern's Bitwarden integration do the same job at the tool level.
- Playwright MCP's `--secrets` file and browser-use's `sensitive_data` only mask values in output. Microsoft calls its version "a convenience and not a security feature."
- If a task needs a logged-in session, use a separate low-privilege account. That's Anthropic's own advice. Nanobrowser goes further and hands password and payment steps back to you.

**Sandboxing and separate profiles.**
- Never point an agent at your everyday browser profile unless you're watching it. Use `--isolated` in Playwright MCP or Chrome DevTools MCP, or `Browser('chromium')` in browser-use, which creates a throwaway profile.
- Domain allowlists help, but none of them is a security boundary. Playwright says its `--allowed-origins` "does not serve as a security boundary and does not affect redirects", and browser-use calls its domain rules "A guard for an aligned model, not a sandbox." Anthropic recommends enforcing the allowlist at the network layer and blocking loopback and private IP ranges.
- browser-use warns that its local Chrome opens "a debugging port with no authentication on 127.0.0.1", so on a shared machine other users can attach to it. Use a container there.
- For anything unattended, [Anthropic](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) and [OpenAI](https://developers.openai.com/api/docs/guides/tools-computer-use) give the same advice: a minimal-privilege VM or container, a fresh profile, and human confirmation before purchases, messages and account changes.

**Lock the tools down in Claude Code.** Claude Code [evaluates permission rules](https://code.claude.com/docs/en/permissions) in the order deny, ask, allow, and MCP tools are named `mcp__<server>__<tool>`. Here's what I'd put in `.claude/settings.json` for Playwright MCP:

```json
{
  "permissions": {
    "deny": [
      "mcp__playwright__browser_run_code_unsafe",
      "mcp__playwright__browser_evaluate"
    ],
    "ask": [
      "mcp__playwright__browser_navigate",
      "mcp__playwright__browser_file_upload"
    ]
  }
}
```

If you want finer control, such as blocking every URL outside your staging domain, a `PreToolUse` hook on `mcp__playwright__browser_navigate` can read `tool_input.url` and exit with code 2. The pattern is the same as the file-protection hook in my [Claude Code hooks examples](/posts/claude-code-hooks-examples/).

## FAQ

### What is the best browser automation tool for AI agents?

For coding agents, Playwright (CLI or MCP): Microsoft-maintained, Apache-2.0, and snapshot-based, so any text model can use it. For your own agent, browser-use (Python) or Stagehand (TypeScript, Python, Go).

### Playwright MCP vs Chrome DevTools MCP: which should I use?

Playwright MCP for multi-step flows across Chromium, Firefox and WebKit. Chrome DevTools MCP for performance traces, network requests and console errors, on Chrome only. They don't overlap much, so installing both is fine.

### Is browser-use free?

The library is MIT-licensed and free to run locally with your own model and `Browser('chromium')`. Its defaults use Browser Use Cloud, where browsers cost $0.06 per hour and its own models are billed per token, as of December 5, 2026.

### Browser-use vs Stagehand: what's the difference?

browser-use hands the model the whole task. Stagehand keeps you in charge of the script and uses AI only for single steps (`act`, `observe`, `extract`). browser-use for open-ended tasks, Stagehand for workflows you'll repeat thousands of times.

### Can Claude Code control my browser?

Yes, in two ways. `claude --chrome` uses the Claude in Chrome extension and your logged-in sessions (paid Anthropic plan required, no WSL). Or add an MCP server such as Playwright MCP or Chrome DevTools MCP, which launches a separate browser you can isolate.

### Is LaVague still maintained?

No. Its last commit was on January 21, 2025, and its last PyPI release (1.1.19) was in August 2024. Use browser-use or Stagehand instead.

Pick the lightest tool that does the job, give it a browser profile with nothing to lose, and keep a human in the loop for anything that can't be undone.
