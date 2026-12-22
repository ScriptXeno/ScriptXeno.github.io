---
title: "MCP Server Statistics: More Than Half Have Zero GitHub Stars"
seo_title: "MCP Server Statistics: 55,437 GitHub Repos and the Registry"
description: "How many MCP servers exist, and how many does anyone use? We counted every repo with the mcp-server topic and all 90,004 active registry entries: stars, activity, languages, licences."
author: oceanofanything
date: 2027-01-29 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [MCP, ai agents, github, original research]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-29-mcp-server-statistics-images@main/2027-01-29-mcp-server-statistics.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-29-mcp-server-statistics-images@main/thumb-800w.webp
  alt: "A classroom reward chart pinned to a blue wall. Ten rows are labelled Server 1 to Server 10. One row is full of gold stars, four have one to three stars and five are empty"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---
Most MCP statistics count servers. A count doesn't tell you whether anyone uses them or whether they're still maintained.

So I took two full snapshots in mid-December 2026: every public GitHub repository with the topic `mcp-server` (55,437) and every entry in the [official MCP Registry](https://registry.modelcontextprotocol.io/) (90,004 active servers). Then I looked at stars, activity, languages, licences and who publishes them.

> **In short:** 53% of MCP repos on GitHub have zero stars, and the top 1% hold 86% of all the stars. Of the repos older than six months, 42% have had no push in the last six months, and 22% went quiet within a week of being created. In the registry, half of the servers listed for more than 90 days never got a second version. New servers are still arriving faster every month.
{: .prompt-tip }

## How many MCP servers are there?

It depends on what you count.

| Source, mid-December 2026 | Count |
|---|---|
| GitHub repos with the topic `mcp-server` | 55,437 |
| Active servers in the official registry | 90,004 |
| Different GitHub repos those registry entries link to | 41,029 |
| GitHub repos in either source | 80,492 |
| Active registry servers with no repository link at all | 34,941 |

The two lists overlap less than I expected. Only 28.8% of the GitHub repos are also in the registry. Even among repos with 100 stars or more, it's 30%.

So the registry is not a full list of MCP servers, and neither is GitHub. The topic is also broad. It includes apps that ship an MCP server as one feature, such as n8n.

![Line chart of new MCP servers per month from January 2025 to November 2026. GitHub repositories stay under 1,000 a month until January 2026, hold near 3,000 through the middle of 2026 and reach 9,152 in November. New registry names start at 436 in September 2025, pass GitHub in June 2026 and reach 25,089 in November](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-29-mcp-server-statistics-images@main/chart.webp){: width="1200" height="640" }

November 2026 alone brought 25,089 new names to the registry and 9,152 new repos to GitHub. A year earlier it was 163 and 590.

## Most MCP servers have no stars

| Stars | Repos | Share |
|---|---|---|
| 0 | 29,542 | 53.3% |
| 1 to 9 | 19,161 | 34.6% |
| 10 to 99 | 5,013 | 9.0% |
| 100 to 999 | 1,378 | 2.5% |
| 1,000 or more | 343 | 0.6% |

The median MCP repo has zero stars. The top 1%, 554 repos, hold 86.2% of all 3.2 million.

Stars are a weak measure. Many of these repos are weeks old, and some are personal tools that were never meant for others. But if you find a server in a directory, the odds are that nobody but the author has looked at it.

## How many are abandoned?

New repos hide this number, because a project created last month hasn't had time to go stale. So I looked at the 20,758 repos that were more than six months old.

| Stars | Repos over six months old | No push in the last six months |
|---|---|---|
| 0 | 7,037 | 49.2% |
| 1 to 9 | 8,819 | 43.9% |
| 10 to 99 | 3,571 | 33.5% |
| 100 to 999 | 1,045 | 20.1% |
| 1,000 or more | 286 | 5.9% |
| **All** | **20,758** | **42.2%** |

22% of them (4,561) had their last push within seven days of being created. They were written in a week and left.

Very few owners say so. Only 1.6% of all the repos are archived, so the "archived" banner won't warn you.

The registry shows the same pattern. Of the 30,164 servers first published more than 90 days before the snapshot, 49.8% have only ever had one version.

A quiet repo isn't always a bad one. A small server that wraps a stable API can work for years. But MCP itself keeps changing, and a server that nobody updates won't follow it.

## A few publishers fill the registry

55,425 publishers share the 90,004 active entries. 91% of them have published one server.

At the other end, one account has 4,383. The top 10 publishers hold 16.8% of the registry and the top 100 hold 23.9%. Keep that in mind when you read a headline number: a sixth of it comes from ten publishers.

## Remote or local?

| How the server is offered | Active registry servers |
|---|---|
| Remote URL only | 64.1% |
| Local package only | 28.5% |
| Both | 6.7% |
| Neither | 0.6% |

A remote server runs on someone else's machine, and your client connects to a URL. For a local one, the usual package is npm (22,399 packages), then PyPI (6,294), MCPB bundles (3,075) and container images (2,750).

Remote addresses are mostly on current transport: 64,657 use Streamable HTTP and 1,178 still list SSE, which the protocol has deprecated.

The remote-only group matters for security. With a local package you can read the code first. With a remote URL and no repository link, you can't see what runs or what it does with your data. 38.8% of active entries have no repository link.

23.7% of active servers say they need a secret, such as an API key.

## Languages and licences

| Language | Share of repos |
|---|---|
| Python | 32.6% |
| TypeScript | 23.1% |
| JavaScript | 16.3% |
| None detected | 12.1% |
| Go | 4.1% |
| Rust | 3.9% |
| C# | 1.4% |

Python is the largest single language. TypeScript and JavaScript together are bigger, at 39.4%.

MIT covers 61.8% of repos and Apache 2.0 another 9.6%. The one to watch is 16.1% with no licence at all. Without a licence you have no clear right to copy or change the code, even if it's public. For repos with 100 stars or more, that falls to 4.4%.

## How to check an MCP server before you install it

An MCP server runs with your permissions or receives your data, so it deserves the same check as any dependency.

See when a repo was last touched, and its licence, with the GitHub CLI:

```bash
gh api repos/upstash/context7 --jq '{stars: .stargazers_count, created: .created_at, pushed: .pushed_at, license: .license.spdx_id, archived}'
```

Search the official registry by name:

```bash
curl -s "https://registry.modelcontextprotocol.io/v0/servers?search=playwright&version=latest&limit=10"
```

Then ask:

1. **Who publishes it?** Prefer the vendor's own server for a vendor's product. Being in the registry shows who controls the name. It isn't a review of the code.
2. **Is it alive?** Compare the created and pushed dates. A gap of a few days on an old repo means it was written once and left.
3. **Can you read the code?** If it's remote with no repository, treat it like any other online service that will see your data.
4. **Is there a licence?** You need one if you plan to fork or bundle it.
5. **What does it ask for?** Give it a scoped token, read-only where possible.

If you'd rather start from a short list, we checked 14 in [the best MCP servers for Claude Code](/posts/best-mcp-servers-claude-code/). If you're writing a client, see [why one failed call can look like two](/posts/mcp-client-validation-count-tool-calls/).

## Data and method

- **GitHub:** every public, non-fork repository that GitHub's search API returned for `topic:mcp-server`, read on 14 December 2026. Search stops at 1,000 results, so I split the query by creation date until every slice fit. Servers without the topic are missing.
- **Registry:** all pages of the official registry's API, read on 13 and 14 December 2026. That was 349,616 versions of 91,340 names. I kept the latest version of each and dropped 1,336 marked deprecated.
- **Activity:** "no push" uses GitHub's `pushed_at`, which counts pushes to any branch. "Six months" is 180 days before the snapshot.
- **Check:** I compared 30 random repos with live GitHub nine days later. 29 matched on language, licence, archived flag and creation date. For the other, GitHub had detected a language after the snapshot.
- **Not measured:** whether the servers work, how often they're called, or whether they're safe. No server was contacted.

For the registry side, [Stingrai's census](https://www.stingrai.io/blog/mcp-server-registry-census-2026) of 9 December found 85,667 active servers and similar shares, and [Oktopost's analysis](https://www.oktopost.com/blog/mcp-registry-legacy-servers/) of September found that 54.5% of servers listed for at least 90 days had one version.

The totals and the script are on GitHub at [ScriptXeno/mcp-server-statistics](https://github.com/ScriptXeno/mcp-server-statistics).

## FAQ

### How many MCP servers are there?

In mid-December 2026 the official registry had 90,004 active servers and GitHub had 55,437 repos with the `mcp-server` topic. Together they point to about 80,500 different GitHub repos, plus 34,941 registry servers with no public repository link.

### What language are most MCP servers written in?

Python has the largest share at 32.6%. TypeScript and JavaScript together make up 39.4%.

### Is the official MCP Registry a list of safe servers?

No. It checks who owns a name, so a server really comes from that GitHub account or domain. Its [own documentation](https://modelcontextprotocol.io/registry/about) leaves security scanning to package registries and to the directories built on top of it.

### How often are MCP servers abandoned?

42.2% of MCP repos older than six months had no push in the previous six months. For repos with 1,000 stars or more it was 5.9%.
