---
title: "Best MCP Servers for Claude Code (Dec 2026) and How to Add Them"
description: "The best MCP servers for Claude Code in December 2026: 14 checked on GitHub, claude mcp add examples, .mcp.json scopes, Windows fixes and a security checklist."
author: oceanofanything
date: 2026-12-12 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [Claude Code Guide, Claude Code Configuration, MCP, Claude Code Tutorial, Claude Code for Developers, ai coding tools, AI coding workflow, github, GitHub Copilot, AI supply chain security, developer productivity]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-12-best-mcp-servers-claude-code-images@main/2026-12-12-best-mcp-servers-claude-code.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-12-best-mcp-servers-claude-code-images@main/thumb-800w.webp
  alt: "claude mcp list output: GitHub, Playwright, Context7 and Postgres connected, Sentry needing authentication and one server failing"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---
The best MCP servers for Claude Code, for most developers in December 2026, are GitHub's official server for repos and pull requests, Playwright MCP or Chrome DevTools MCP for driving a browser, Context7 for current library docs, a database server (MCP Toolbox for Databases covers Postgres, MySQL, SQL Server and SQLite), and the vendor servers for whatever you already use: Sentry, Supabase, Atlassian for Jira, Notion, Figma. You add any of them with one `claude mcp add` command, either as a local process (stdio) or as a remote URL (HTTP). Below is the table of 14 servers with GitHub data pulled on December 3, 2026, the exact commands, how the three config scopes work, what breaks on Windows, and the security checks I run before connecting anything.

The Claude Code facts here come from the official [MCP page](https://code.claude.com/docs/en/mcp), the [permissions page](https://code.claude.com/docs/en/permissions) and the [security page](https://code.claude.com/docs/en/security), read on December 3, 2026. Claude Code ships changes weekly, so if a flag here doesn't match your version, the docs win. More setups live in the [Claude Code hub](/claude-code/).

## TL;DR

- Remote server: `claude mcp add --transport http <name> <url>`, then run `/mcp` inside Claude Code to sign in with OAuth. Local server: `claude mcp add <name> -- <command> [args...]`. The `--` matters.
- SSE transport is deprecated. Use HTTP where the server offers it.
- Three scopes: `local` (default, just you, this project), `project` (a `.mcp.json` in the repo, shared with the team), `user` (you, every project). Local wins over project, project over user.
- Start with five: GitHub, Playwright or Chrome DevTools, Context7, one database server in read-only mode, and the vendor server for your error tracker or ticket system.
- MCP servers run with your permissions and their output goes straight into Claude's context. Prefer vendor-maintained servers, read-only modes and scoped tokens.

## MCP explained in three paragraphs

The [Model Context Protocol](https://modelcontextprotocol.io/docs/learn/architecture) is an open standard for connecting AI applications to outside tools and data. The AI application (Claude Code, Claude Desktop, VS Code) is the host. For each server you configure, the host runs one client that holds a connection to that server. Messages are JSON-RPC 2.0, and the current spec version is dated 2026-07-28.

A server exposes three kinds of things: tools (functions the model can call, like "run this SQL" or "open this URL"), resources (data the model can read, like a file or a schema) and prompts (reusable templates). It reaches the host over one of two transports. Stdio runs the server as a local process on your machine. Streamable HTTP talks to a server somewhere else, and that's what vendors like Sentry, Notion and Atlassian host for you.

So an MCP server is a small adapter that wraps an API, a database or a browser in a standard shape. Install it once and it works in Claude Code, Cursor, VS Code with Copilot, Codex and the rest.

| | What it is | Who decides when it runs | Best for |
|---|---|---|---|
| API | An HTTP interface your code calls directly | Your code | Apps and scripts with fixed logic |
| MCP server | An adapter that exposes tools and data to any AI client | The model picks the tool; you approve it | Letting an agent act on live systems |
| RAG | Retrieval of relevant text chunks into the prompt | Your pipeline, before the model answers | Answering from a large document set |
| Skill | A folder with a `SKILL.md` of instructions and scripts | Claude, when your task matches its description | Teaching Claude a workflow or house rules |

MCP doesn't replace an API. Most servers call one underneath. It doesn't replace RAG either: a docs server like Context7 is retrieval exposed as a tool. And skills vs MCP is "how to do it" vs "access to the thing". A skill can tell Claude how your team triages Sentry issues; the Sentry MCP server is what lets it read them. I go deeper on that split in the [Claude Code skills guide](/posts/claude-code-skills-guide/).

## How to add an MCP server in Claude Code

### Remote servers over HTTP

The docs recommend HTTP for remote servers. The basic form, using Notion's hosted server:

```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

Then run `/mcp` inside Claude Code, pick the server and sign in. Claude Code stores the OAuth tokens and refreshes them. From the shell you can do the same with `claude mcp login <name>` (add `--no-browser` to get the URL instead of a browser window).

Servers that want an API key instead of OAuth take a header:

```bash
claude mcp add --transport http context7 https://mcp.context7.com/mcp \
  --header "Authorization: Bearer YOUR_API_KEY"
```

`--transport sse` still exists, but the docs mark SSE as deprecated, and on v2.1.265 or later `--transport http` falls back to SSE by itself if the server doesn't accept HTTP.

### Local servers over stdio

Local servers run as a process on your machine. The syntax is `claude mcp add [options] <name> -- <command> [args...]`. Everything after `--` goes to the server untouched, which is what stops Claude Code from reading the server's own flags (like `-y` or `--port`) as its own.

```bash
claude mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem ~/projects/my-app
claude mcp add --env AIRTABLE_API_KEY=YOUR_KEY --transport stdio airtable -- npx -y airtable-mcp-server
```

The second line is the docs' own example. Note the `--transport stdio` between `--env` and the name: `--env` accepts several `KEY=value` pairs, so if the name comes straight after it, the CLI reads the name as another pair.

### Scopes and the .mcp.json file

| Scope | Flag | Stored in | Who gets it |
|---|---|---|---|
| Local (default) | `--scope local` | `~/.claude.json`, under the project's path | You, in this project |
| Project | `--scope project` | `.mcp.json` in the repo root | Everyone who clones the repo |
| User | `--scope user` | `~/.claude.json` | You, in every project |

If the same name exists in more than one scope, Claude Code uses the whole entry from the highest one (local, then project, then user, then plugin servers, then claude.ai connectors) and doesn't merge fields. Here's a project `.mcp.json` of the kind I'd commit:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    },
    "sentry": {
      "type": "http",
      "url": "https://mcp.sentry.dev/mcp"
    },
    "postgres": {
      "command": "uvx",
      "args": ["postgres-mcp", "--access-mode=restricted"],
      "env": { "DATABASE_URI": "${DATABASE_URI}" },
      "timeout": 120000
    }
  }
}
```

Three things worth knowing about that file. `${VAR}` and `${VAR:-default}` expand from your environment in `command`, `args`, `env`, `url` and `headers`, so secrets stay out of git. An entry with a `url` but no `type` is read as stdio and fails, so always set `"type": "http"`. And Claude Code asks for approval before it uses servers from a `.mcp.json` in an interactive session; `claude mcp reset-project-choices` clears those answers. In `claude -p` runs and Agent SDK sessions there's no prompt, so project servers load without asking unless you list them in `disabledMcpjsonServers` or start with `--strict-mcp-config`.

### Managing servers, permissions and limits

`claude mcp list` shows every server with a status (`✔ Connected`, `! Needs authentication`, `✘ Failed to connect`). `claude mcp get <name>`, `claude mcp remove <name>` and `claude mcp add-json <name> '<json>'` do what they say. Inside a session, `/mcp` shows the same and `/mcp reconnect all` retries the failures (v2.1.284 or later).

Tool calls go through the normal permission system. Rules name tools as `mcp__<server>__<tool>`, and `mcp__<server>__*` covers a whole server:

```json
{
  "permissions": {
    "allow": ["mcp__context7__*"],
    "ask": ["mcp__github__*"]
  }
}
```

A bare `mcp__*` allow rule is skipped on purpose: allow globs only work after a literal server name. Deny and ask rules can use `mcp__*`.

A few limits from the docs that explain odd behaviour. Tool search is on by default, so only tool names and server instructions load at session start, and adding servers costs little context until Claude uses them. Claude Code warns when one tool result passes 10,000 tokens and caps it at 25,000 by default (raise it with `MAX_MCP_OUTPUT_TOKENS`). A text result over 50,000 characters gets saved to a file instead of pasted into context. `MCP_TIMEOUT` sets the startup timeout, and a per-server `timeout` in milliseconds or `MCP_TOOL_TIMEOUT` limits tool calls.

## The best MCP servers for Claude Code, December 2026

I picked these for developers: they're vendor-maintained or widely used, they're active, and each README gives a Claude Code or generic MCP setup. "Official" means the company behind the product maintains it. Install commands are copied from each README where one exists for Claude Code; where the README only gives a URL or a JSON block, I've put it into the docs' syntax and marked it with an asterisk.

| Server | What it does | Install in Claude Code | Auth | Official? |
|---|---|---|---|---|
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | Repos, issues, PRs, Actions, code search | `claude mcp add-json github '{"type":"http","url":"https://api.githubcopilot.com/mcp","headers":{"Authorization":"Bearer YOUR_GITHUB_PAT"}}'` | PAT, or OAuth with the Docker image | Yes (GitHub) |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Drives a browser through the accessibility tree | `claude mcp add playwright npx @playwright/mcp@latest` | None | Yes (Microsoft) |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Controls Chrome, reads console, network, performance traces | `claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest` | None | Yes (Chrome DevTools team) |
| [Reference servers](https://github.com/modelcontextprotocol/servers) | Filesystem, Fetch, Git, Memory, Time | `claude mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem <dir>`* | None | Yes (MCP project), but demos |
| [Context7](https://github.com/upstash/context7) | Current, version-specific library docs | `npx ctx7 setup --claude` | Free API key recommended | Yes (Upstash) |
| [Sentry MCP](https://github.com/getsentry/toolkit) | Issues, errors, traces from Sentry | `claude mcp add sentry -- sentry mcp` (via Sentry CLI) | Sentry login or OAuth | Yes (Sentry) |
| [Supabase MCP](https://github.com/supabase/mcp) | Tables, SQL, migrations, logs, docs | `claude mcp add --transport http supabase "https://mcp.supabase.com/mcp?project_ref=<ref>&read_only=true"`* | OAuth | Yes (Supabase) |
| [Atlassian Rovo MCP](https://github.com/atlassian/atlassian-mcp-server) | Jira and Confluence, cloud | `claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp` | OAuth via `/mcp` | Yes (Atlassian) |
| [mcp-atlassian](https://github.com/sooperset/mcp-atlassian) | Jira and Confluence, cloud and Server/Data Center | `uvx mcp-atlassian` with `JIRA_*` env vars* | API token or PAT | Community |
| [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) | Postgres, MySQL, SQL Server, SQLite, BigQuery and more | `claude mcp add sqlserver --env MSSQL_HOST=... -- npx -y @toolbox-sdk/server --prebuilt=mssql --stdio`* | Database credentials | Yes (Google) |
| [Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp) | Postgres with index tuning and health checks | `claude mcp add postgres --env DATABASE_URI=... -- uvx postgres-mcp --access-mode=restricted`* | Connection string | Community (Crystal DBA) |
| [Notion MCP](https://github.com/makenotion/notion-mcp-server) | Search, read and edit Notion pages | `claude mcp add --transport http notion https://mcp.notion.com/mcp` (from the Claude Code docs) | OAuth | Yes (Notion) |
| [Figma MCP server](https://github.com/figma/mcp-server-guide) | Design context from Figma frames | `claude mcp add --transport http figma https://mcp.figma.com/mcp` | Figma sign-in | Yes (Figma) |
| [Framelink MCP for Figma](https://github.com/GLips/Figma-Context-MCP) | Figma layout data via the REST API | `npx -y figma-developer-mcp --figma-api-key=... --stdio`* | Figma API key | Community |

And the GitHub data, pulled with `gh api` on December 3, 2026. "Last commit" is the default branch.

| Repo | Stars | Last commit | Latest release | License |
|---|---|---|---|---|
| modelcontextprotocol/servers | 92,489 | 2026-11-27 | v2.6.0 (2026-11-27) | MIT for existing code, Apache 2.0 for new contributions |
| upstash/context7 | 65,830 | 2026-12-03 | context7-mcp 4.9.3 (2026-12-03) | MIT |
| ChromeDevTools/chrome-devtools-mcp | 60,340 | 2026-12-03 | v1.15.0 (2026-12-02) | Apache-2.0 |
| microsoft/playwright-mcp | 40,474 | 2026-12-01 | v0.0.86 (2026-11-18) | Apache-2.0 |
| github/github-mcp-server | 34,938 | 2026-12-03 | v2.3.0 (2026-11-24) | MIT |
| googleapis/mcp-toolbox | 17,050 | 2026-12-03 | v1.18.0 (2026-11-20) | Apache-2.0 |
| GLips/Figma-Context-MCP | 16,376 | 2026-06-24 | v0.13.2 (2026-06-18) | MIT |
| sooperset/mcp-atlassian | 6,185 | 2026-11-23 | v0.24.8 (2026-11-23) | MIT |
| makenotion/notion-mcp-server | 4,738 | 2026-10-29 | v2.1.0 (2026-01-31) | MIT |
| crystaldba/postgres-mcp | 3,516 | 2026-11-30 | v0.3.0 (2025-05-16) | MIT |
| supabase/mcp | 3,032 | 2026-12-03 | v0.21.0 (2026-11-26) | Apache-2.0 |
| figma/mcp-server-guide | 2,263 | 2026-12-03 | No GitHub releases | No license file (it's a guide; the server is hosted) |
| atlassian/atlassian-mcp-server | 1,204 | 2026-11-30 | No GitHub releases | Apache-2.0 |
| getsentry/toolkit | 985 | 2026-12-03 | http@1.0.0 (2026-11-27) | FSL-1.1-Apache-2.0 |

Stars measure attention, not quality. Sentry, Atlassian and Figma host their servers, so the repo is a side door and the star count stays low.

### Code and repos

GitHub's server is the one I'd add first. Its Claude Code guide uses `claude mcp add-json` with a personal access token in the header, and says that on Windows `add-json` can fail with `Invalid input`, in which case the older `claude mcp add --transport http` form works. Use a fine-grained token limited to the repos you want Claude to touch. The old `@modelcontextprotocol/server-github` package is archived; don't follow tutorials that still use it.

### Browsers and testing

Playwright MCP and Chrome DevTools MCP overlap. Playwright works from the page's accessibility tree and handles multi-step flows across browsers. Chrome DevTools MCP gives Claude the DevTools view: console messages, network requests, performance traces. For "click through checkout and tell me what broke", I'd start with Playwright. For "why is this page slow", Chrome DevTools. The old Puppeteer reference server is archived.

### Databases

For "mcp server for sql server", the quickest route I found is Google's MCP Toolbox for Databases. Its `--prebuilt=mssql` mode reads `MSSQL_HOST`, `MSSQL_PORT`, `MSSQL_DATABASE`, `MSSQL_USER` and `MSSQL_PASSWORD`, and the same package has prebuilt configs for `postgres`, `mysql`, `sqlite` and dozens more. The prebuilt mssql config includes an `execute_sql` tool, so give it a database login that can only read. For Postgres specifically, Postgres MCP Pro has a `--access-mode=restricted` flag that limits it to read-only transactions; its README examples default to unrestricted, so change that. The original Postgres and SQLite reference servers sit in the archived repo.

Supabase's hosted server takes `read_only=true` and `project_ref` in the URL. Use both. Scoping to one project also hides the account-level tools.

### Project tools: Jira, Confluence, Notion, Figma

For "mcp server for jira", Atlassian's own Rovo server is the default on Atlassian Cloud. Its README says v2 at `https://mcp.atlassian.com/v2/mcp` is the recommended endpoint for new setups, and it gives the Claude Code command shown above. If you run Jira Server or Data Center, the community `mcp-atlassian` supports those with a personal access token. Notion now says its local server repo is no longer actively maintained and points everyone to the remote one. Figma's official server is remote too; Framelink is the community option that works from a Figma API key.

### Docs and search

Context7 fixes the "the model wrote code for last year's API" problem by pulling version-specific docs into context. Its setup command installs either an MCP server or a skill plus CLI, your choice. The reference Fetch server (`uvx mcp-server-fetch`) turns any URL into Markdown, which matters less in Claude Code because it already has a built-in web fetch tool.

## What my own setup shows

I ran `claude mcp list` on my Windows 10 machine on December 3, 2026. It listed about 50 entries, and only a minority of them were things I added by hand:

- Six I added at user scope: an SEO and Google APIs server over HTTP, a CDN provider's API server, a GA4 analytics server (stdio, Node), a Google Workspace server run with `uvx`, a product analytics server, and my CRM server over HTTP with an auth header.
- One project-scoped server in this blog's repo: the custom stdio publishing server I wrote up in [how I run this blog with Claude Code](/posts/how-i-run-this-blog-claude-code-mcp-server/).
- Plugin servers: a desktop and terminal control server launched with `npx`, Sentry from its plugin, and seven servers from a legal-tools plugin.
- 36 claude.ai connectors, which Claude Code pulls in automatically when you log in with a claude.ai account. Eleven were connected; the other 25 said `! Needs authentication`.

The failures taught me more than the working ones:

- Two plugin servers failed with "Incompatible auth server: does not support dynamic client registration". The docs' fix is to register an OAuth app with the vendor and add the server with `--client-id`, `--client-secret` and `--callback-port`.
- Two failed with "MCP endpoint not found". The plugin shipped URLs that no longer answer. Nothing to fix on my side except turning them off in `/mcp`.
- One local-scope HTTP server returned `ECONNREFUSED`. It's a bridge to a desktop CAD app and only listens while that app is open, which is normal for that kind of server.
- The Google Workspace server is pinned to an exact version and started with `--tools gmail`, so Claude only sees the mail tools I use, not the whole suite. Pinning and trimming is the cheapest hardening there is.

If you don't use claude.ai connectors in the terminal, `"disableClaudeAiConnectors": true` in settings (or `ENABLE_CLAUDEAI_MCP_SERVERS=false` for one shell) turns them off.

If you'd rather build than install, the site's own [MailGrab v2 ships an MCP server](/posts/mailgrab-v2-mcp-server-ai-coding-agents/) so Claude Code can crawl a site directly. It's a reasonable example of how small a useful server can be.

## Windows notes

- The current MCP page has no Windows-specific `npx` instructions, and on my machine a plugin server launched as plain `npx -y <package>` connects fine. If a stdio server that uses `npx` won't start on native Windows, try `claude mcp add <name> -- cmd /c npx -y <package>`, which lets `cmd.exe` resolve `npx.cmd`.
- PowerShell mangles JSON quoting. GitHub's install guide shows a PowerShell version of its `add-json` command with backtick-escaped quotes, and suggests the plain `claude mcp add --transport http` form if `add-json` returns `Invalid input`.
- `claude mcp add-from-claude-desktop` only works on macOS and WSL, so on native Windows you re-add Claude Desktop servers by hand.
- When Claude Code stops a stdio server on Windows, it closes stdin and kills the process tree if it's still running 300 ms later. A server that needs longer to flush state on shutdown may lose it.

Windows is also where [hooks](/posts/claude-code-hooks-examples/) trip people up, for similar shell reasons.

## Security checklist

The security docs say it plainly: Anthropic reviews connectors before listing them in its directory, "but does not security-audit or manage any MCP server." The MCP page adds that servers fetching outside content can expose you to prompt injection. My checklist:

1. Prefer the vendor's own server. GitHub, Sentry, Supabase, Atlassian, Notion and Figma all maintain one. A community wrapper around the same API adds a maintainer you have to trust with your token.
2. Read the code or config before adding a stdio server. It runs as you, with access to your files and environment. The same goes for any `.mcp.json` in a repo you cloned, and for the `.mcp.json` inside a plugin.
3. Treat tool output as untrusted input. A browser server reading a web page, a GitHub server reading an issue body, a Jira server reading a ticket: any of that text can contain instructions aimed at Claude. Keep write tools on `ask`.
4. Use read-only modes and scoped tokens: `--access-mode=restricted`, `read_only=true`, a read-only database login, a fine-grained GitHub token for one repo.
5. Pin versions. `@latest` in an `npx` command means a new release runs the next time the server starts. Pin a version for anything with credentials.
6. Keep secrets out of `.mcp.json`. Use `${VAR}` expansion and set the variables in your shell or a secrets manager.
7. Trim what loads. Remove servers you don't use, and turn off claude.ai connectors in the terminal if you only use them in chat.

The same supply-chain logic applies to skills and plugins; the [skills.sh credential theft checklist](/posts/skills-sh-credential-theft-campaign-checklist/) covers what a malicious package looks like on disk.

## FAQ

### What are the best MCP servers for Claude Code?

GitHub MCP Server, Playwright MCP or Chrome DevTools MCP, Context7, a read-only database server, and the official server for your error tracker or ticket system. Add others when a task needs them.

### How do I configure an MCP server in Claude Code?

Run `claude mcp add --transport http <name> <url>` for a remote server or `claude mcp add <name> -- <command> [args...]` for a local one, then check it with `claude mcp list`. Add `--scope project` to write it to a shared `.mcp.json`, or `--scope user` to use it in every project. Remote servers that use OAuth need one sign-in through `/mcp`.

### Is there a free, open-source MCP server list?

The official [MCP Registry](https://registry.modelcontextprotocol.io/) lists published servers, and the [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) repo holds the open-source reference servers. Every server in my table is free to run; the hosted ones need an account with the vendor, and some of those accounts are paid.

### What is the difference between an MCP server and an API?

An API is an interface your code calls directly. An MCP server usually wraps one, describing its operations as tools with names, descriptions and input schemas, so an AI client can find them and call them without custom integration code. You write against an API; the model chooses MCP tools at run time and you approve the calls.

### Is there an MCP server for Jira or SQL Server?

For Jira on Atlassian Cloud, use Atlassian's official Rovo MCP server (`claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp`). For Jira Server or Data Center, the community `mcp-atlassian` works with a personal access token. For SQL Server, Google's MCP Toolbox for Databases has a prebuilt `mssql` mode; give it a read-only login.

### Does the GitHub MCP server work with GitHub Copilot?

Yes. The server's README has one-click installs for VS Code and Visual Studio, where Copilot users add it, and the hosted endpoint lives at `api.githubcopilot.com/mcp`. The same endpoint works in Claude Code with a personal access token, and MCP servers generally aren't tied to one client: the same ones work if you run OpenCode or a [local model for coding](/posts/local-llm-for-coding-tested/).

## Method note

Claude Code behaviour was checked against the [MCP](https://code.claude.com/docs/en/mcp), [permissions](https://code.claude.com/docs/en/permissions) and [security](https://code.claude.com/docs/en/security) docs and the [MCP architecture overview](https://modelcontextprotocol.io/docs/learn/architecture) on December 3, 2026. Stars, last commit, latest release and license come from the GitHub API on the same day. Install commands are from each repo's README; rows marked with an asterisk are my translation of the README's URL or JSON into the documented `claude mcp add` syntax. I didn't install and test all 14 servers for this post. The first-hand section reports what `claude mcp list` showed on my own machine, with account names, URLs and hostnames left out.
