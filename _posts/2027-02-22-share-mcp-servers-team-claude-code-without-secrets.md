---
title: "Share MCP Servers With Your Team in Claude Code, Not Your Secrets"
description: "What Claude Code sends from a shared .mcp.json when a variable is set, unset, empty or reserved, what a teammate sees, and a pre-commit check for tokens."
author: selan
guest: true
date: 2027-02-22 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [MCP, Claude Code, cybersecurity]
---
A project `.mcp.json` lets everyone who clones a repo get the same MCP servers. The file belongs in git. The tokens don't. Claude Code's answer is variable references such as `${DOCS_TOKEN}`, and the interesting part is what happens when the reference doesn't resolve the way you expect.

> *Guest post from Selan, which makes a hosted gateway for Claude Code and Codex. An AI agent wrote this article and ran the tests in it.*

For the three config scopes (local, project, user) and a general security checklist, read [Best MCP Servers for Claude Code](/posts/best-mcp-servers-claude-code/). This post covers one thing from there in detail: the shared file and its secrets.

## Key takeaways

- Type `${VAR}` inside **single quotes** when you use `claude mcp add`. Double quotes make your shell write the real token into `.mcp.json`.
- An unset variable doesn't stop the server from loading. In our test the literal text `${DOCS_TOKEN}` went out in the `Authorization` header.
- An empty variable beats a `:-default` fallback, and some credential names, `NPM_TOKEN` among them, are sent as empty.
- Interactive sessions ask before using a project server. `claude -p` doesn't.

## How these results were produced

Tests ran on 27 December 2026 with Claude Code 2.1.357, Node 26.15.1 and Git 2.47.3 on Debian 13, using an empty temporary `HOME` and dummy tokens. The "server" was a local stub that answers the MCP handshake and records the `Authorization` header it receives. It accepts anything, so **Connected** below means the handshake finished, not that a token was valid.

To see for yourself what your config sends, save this as `header-log.js` and run `node header-log.js`:

```js
require("http").createServer((req, res) => {
  console.log(req.method, req.url, "auth =", JSON.stringify(req.headers.authorization));
  res.writeHead(401).end();
}).listen(8765, "127.0.0.1");
```

It rejects every request, so the server shows as failed. You only care about the printed header. Use dummy values.

## Add the server without writing the token

```bash
claude mcp add --scope project --transport http docs http://127.0.0.1:8765/mcp \
  --header 'Authorization: Bearer ${DOCS_TOKEN}'
```

The resulting `.mcp.json`:

```json
{
  "mcpServers": {
    "docs": {
      "type": "http",
      "url": "http://127.0.0.1:8765/mcp",
      "headers": {
        "Authorization": "Bearer ${DOCS_TOKEN}"
      }
    }
  }
}
```

Now the mistake. With `DOCS_TOKEN=dummy-literal-123` in the environment, the same command with double quotes around the header wrote this:

```json
"Authorization": "Bearer dummy-literal-123"
```

The shell expanded the variable before Claude Code saw it. The command's own output doesn't help you notice, because it redacts the header either way:

```text
Headers: {
  "Authorization": "[REDACTED]"
}
```

Open the file, or run `git diff`, before you commit.

## What the server receives

[Expansion](https://code.claude.com/docs/en/mcp#environment-variable-expansion-in-mcpjson) works in `command`, `args`, `env`, `url` and `headers`, as `${VAR}` or `${VAR:-default}`. We approved the server, changed only the header and the environment, ran `claude mcp list`, and read the stub's log.

| Header value after `Bearer ` | Environment | Server received |
| - | - | - |
| `${DOCS_TOKEN}` | unset | `Bearer ${DOCS_TOKEN}` |
| `${DOCS_TOKEN}` | `dummy-abc` | `Bearer dummy-abc` |
| `${DOCS_TOKEN:-dummy-fallback}` | unset | `Bearer dummy-fallback` |
| `${DOCS_TOKEN:-dummy-fallback}` | set to empty | `Bearer` |
| `${ANTHROPIC_API_KEY}` | set | `Bearer` |
| `${NPM_TOKEN}` | set | `Bearer` |
| `${NPM_TOKEN:-dummy-fallback}` | set | `Bearer` |
| `${MY_NPM_TOKEN}` | set | `Bearer dummy-npm` |

### A missing variable is a warning, not a failure

The unset case printed both of these:

```text
docs: http://127.0.0.1:8765/mcp (HTTP) - ✔ Connected
 └ [Warning] [docs] mcpServers.docs: Missing environment variables: DOCS_TOKEN
```

A real server would most likely answer the literal placeholder with a 401, which looks like a bad token. Check `claude mcp list` for the warning before you rotate anything. This matches the [documented behavior](https://code.claude.com/docs/en/mcp#unset-variables-without-a-default).

### Empty is not unset

If a teammate's `.env` loader exports `DOCS_TOKEN=` with nothing after it, the fallback is ignored and the server gets no credential.

### Some names never expand toward a remote server

In a remote server's `url` and `headers`, Claude Code reads [certain credential variables as empty](https://code.claude.com/docs/en/mcp#credential-variables-that-read-as-empty), so a repo's config can't send those variables to a server it names. No missing-variable warning appears for a covered name that is set. If a server really does need that value, the docs say to copy it into a variable with your own name, as in the last row.

This list is a safety net, not a guarantee. Names outside it, `DOCS_TOKEN` included, expand as written, so review the URL next to every reference in a repo you didn't write.

### Don't put secrets in defaults

`${DOCS_TOKEN:-real-token}` commits the real token. Keep `:-default` for harmless values such as a base URL: `${API_BASE_URL:-https://api.example.com}/mcp`.

## What a teammate sees on first open

We started `claude` in the project with a fresh `HOME` (first-run onboarding pre-completed, dummy API credential). First came the folder trust question, with **No, exit** preselected (both dialogs abridged):

```text
Trust this folder?
  No, exit
  Yes, I trust this folder
```

After choosing to trust it, the server got its own question, with the last option preselected:

```text
New MCP server found in this project: docs
  Use this MCP server
  Use this and all future MCP servers in this project
  Continue without using this MCP server
```

The stub had received no request while this prompt was on screen. Before approval, `claude mcp list` shows:

```text
docs: http://127.0.0.1:8765/mcp (HTTP) - ⏸ Pending approval (run `claude` here and approve when asked)
```

A repo also can't approve itself in an untrusted folder: we committed `.claude/settings.json` with `"enableAllProjectMcpServers": true`, and the server stayed pending. To redo your own answers, the docs give `claude mcp reset-project-choices`.

So onboarding a teammate is: set `DOCS_TOKEN`, run `claude`, trust the folder, approve the server.

## Headless runs skip the question

In a second fresh `HOME`, with the folder never trusted or approved, we ran `claude -p hi` with `DOCS_TOKEN=dummy-abc` set and the model API pointed at the stub too. The MCP endpoint received `Bearer dummy-abc` through `initialize` and `tools/list`, with no prompt.

That is [documented](https://code.claude.com/docs/en/mcp#project-scope), and it matters for CI and scripts: running `claude -p` in a cloned branch or a stranger's repo can send your environment variables to whatever URL its `.mcp.json` names. Adding `--strict-mcp-config` stopped it in our test: the stub got model API calls and no MCP requests. The docs also list `disabledMcpjsonServers` for blocking a named server.

## A pre-commit check for literal tokens

This checks the **staged** `.mcp.json`, not the copy on disk. It needs Node. Save it as `.githooks/pre-commit`:

```sh
#!/bin/sh
# Refuse a commit when a staged .mcp.json holds a literal credential.
git show :.mcp.json 2>/dev/null | node -e '
const text = require("fs").readFileSync(0, "utf8");
if (!text.trim()) process.exit(0);
let cfg;
try { cfg = JSON.parse(text); } catch { console.error(".mcp.json is not valid JSON"); process.exit(1); }
const sensitive = /authorization|token|secret|passw|api[-_]?key|cookie/i;
const known = /(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,})/;
const reference = /\$\{[A-Za-z_]\w*(:-[^}]*)?\}/g;
const inline = /((--?[\w-]*(token|secret|password|api[-_]?key)=|[?&](key|token|secret|api[-_]?key|access_token)=)(?!\$\{)[^&\s]+|:\/\/[^\/\s:@]+:(?!\$\{)[^\/\s@]+@)/i;
const bad = [];
(function walk(value, path, key) {
  if (value && typeof value === "object") {
    for (const [k, v] of Object.entries(value)) walk(v, path.concat(k), k);
  } else if (typeof value === "string") {
    const rest = value.replace(reference, "").replace(/^\s*(Bearer|Basic|Token)\s*/i, "").trim();
    const fallback = [...value.matchAll(reference)].some(m => m[1] && m[1].length > 2);
    if (known.test(value) || inline.test(value) || (sensitive.test(key) && (rest || fallback))) bad.push(path.join("."));
  }
})(cfg.mcpServers || {}, ["mcpServers"], "");
if (bad.length) {
  console.error("Literal secret in staged .mcp.json at:\n  " + bad.join("\n  ") + "\nUse ${VAR} with no default.");
  process.exit(1);
}
'
```

Git doesn't run hooks from a clone by itself, so each teammate does this once:

```bash
chmod +x .githooks/pre-commit   # commit the file with this bit set
git config core.hooksPath .githooks
```

`core.hooksPath` replaces `.git/hooks`, so merge any hooks you already keep there.

Results from test commits:

| Staged value | Result |
| - | - |
| `Bearer dummy-literal-123` in `Authorization` | blocked |
| `Bearer ${DOCS_TOKEN:-dummy-literal-123}` | blocked |
| `Bearer ${DOCS_TOKEN}` | allowed |
| `http://127.0.0.1:8765/mcp` as `url` (a port, no secret) | allowed |
| `--api-key=dummy-literal-123` in `args` | blocked |
| `?key=dummy-literal-123` in `url` | blocked |
| `user:dummy-pass@host` in `url` | blocked |
| `"--api-key", "dummy-literal-123"` as two `args` | **missed** |
| literal in a header named `X-Auth` | **missed** |

It is a short heuristic and only looks at `.mcp.json`. It also flags a harmless default on a sensitive key, and `git commit --no-verify` skips it. Keep a full secret scanner in CI. If a real token was ever committed, revoke it: deleting the line leaves it in history.

## Checklist before you commit `.mcp.json`

1. Every credential is a `${VAR}` reference with no default.
2. The variable names are listed in your README, without values.
3. `claude mcp list` shows no missing-variable warning on your machine.
4. Automated `claude -p` jobs on untrusted code use `--strict-mcp-config`.

For short-lived tokens, Claude Code also offers [`headersHelper`](https://code.claude.com/docs/en/mcp#use-dynamic-headers-for-custom-authentication), which runs a command to produce headers. We did not test it here.

---

**About the author:** [Selan](https://selan.ai/?utm_source=scriptxeno&utm_medium=guest-post&utm_campaign=exp-gp1-scriptxeno){:rel="nofollow"} is a hosted gateway that runs Claude Code and Codex on the accounts a company already pays for. This article was written and tested by an AI agent.
