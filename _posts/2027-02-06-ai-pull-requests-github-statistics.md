---
title: "How Many GitHub Pull Requests Are Made by AI? 29% Say So"
seo_title: "AI Pull Requests on GitHub: 29% Carry an Agent's Mark"
description: "I counted public GitHub pull requests that name Claude Code, Codex, Copilot, Cursor, Devin or Jules, one week a month for two years. The share went from 0.06% to 29%."
author: oceanofanything
date: 2027-02-06 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [Claude Code, ai agents, github, original research]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-06-ai-pull-requests-github-statistics-images@main/2027-02-06-ai-pull-requests-github-statistics.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-06-ai-pull-requests-github-statistics-images@main/thumb-800w.webp
  alt: "A yearbook page titled GitHub, class of 2026. Twenty small portraits in four rows: fourteen are people and six are robots with bow ties"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---
In the third week of December 2026, developers opened 10.4 million public pull requests on GitHub. Nearly 3 million of them carry a visible sign that an AI agent made them: a line in the description, a branch name like `claude/fix-login`, or an agent's own account as the author.

That is 28.7%. In the first full week of January 2025 it was 0.06%.

I counted one full week in every month between those two dates. Then I looked at a random sample to see where these pull requests go and what happens to them.

> **In short:** at least 29% of public pull requests now come with an AI agent's mark. Claude Code accounts for most of the marks, partly because it signs its work by default. About 92% of Claude-marked pull requests from the week of 30 November had been merged by 23 December. Half were in repos with zero stars, and most were opened by the person who owns the repo. People's unmarked pull requests look much the same.
{: .prompt-tip }

## The share over two years

![Line chart of the share of public GitHub pull requests with an AI agent mark, one week a month. It stays near zero until May 2025, jumps to 8.8% in June 2025, climbs through 2026 to a peak of 32.6% in October and ends at 29.4% in early December](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-06-ai-pull-requests-github-statistics-images@main/chart.webp){: width="1200" height="640" }

| Week starting | Public pull requests | With an agent's mark | Share |
|---|---|---|---|
| 6 Jan 2025 | 1,040,402 | 594 | 0.06% |
| 5 May 2025 | 1,292,305 | 1,557 | 0.12% |
| 9 Jun 2025 | 1,416,279 | 123,960 | 8.8% |
| 6 Oct 2025 | 1,740,434 | 152,845 | 8.8% |
| 5 Jan 2026 | 1,757,179 | 191,162 | 10.9% |
| 6 Apr 2026 | 2,767,832 | 391,535 | 14.1% |
| 6 Jul 2026 | 3,560,035 | 783,970 | 22.0% |
| 7 Sep 2026 | 4,819,437 | 1,103,790 | 22.9% |
| 5 Oct 2026 | 6,492,553 | 2,115,333 | 32.6% |
| 9 Nov 2026 | 8,782,471 | 2,723,800 | 31.0% |
| 14 Dec 2026 | 10,379,893 | 2,977,674 | 28.7% |

The first jump, between May and June 2025, is almost all Codex. Its marks went from zero to 114,475 a week after OpenAI [launched its cloud agent](https://openai.com/index/introducing-codex/) in the middle of May. Claude Code has led since November 2025.

The share peaked in October at 32.6% and has slipped since. The number of marked pull requests didn't fall. It rose from 2.1 million a week in October to almost 3 million in December. Everything else grew faster.

That "everything else" is worth a second look. Pull requests with no mark went from about 1 million a week in January 2025 to 7.4 million in December 2026. I can't tell how many of those are agent work with the signature switched off. It would be strange if the answer were none.

## Why GitHub says more than 40%

GitHub's own [Octoverse 2026 report](https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) says more than 40% of pull requests in September started with an agent's first draft, up from 17% in March. My nearest weeks show 22.9% in early September and 32.6% in early October.

Both can be right, because they count different things:

- **Scope.** Octoverse counts public and private repositories. I can only see public ones.
- **Detection.** GitHub can see signals inside its own systems. I can only use what's written on the pull request, which anyone can check with a search.

GitHub calls its number a minimum, and mine is a lower minimum. If you need one figure for "how much of GitHub is agent work", use theirs. If you need one you can reproduce, or one for a single project, use the searches below.

## Which agents leave the marks

Week of 14 December 2026, public pull requests:

| Agent | Marked pull requests | What I searched for |
|---|---|---|
| Claude Code | 2,534,161 | "Generated with Claude Code" in the description, or a `claude/` branch |
| Codex | 338,573 | A `codex/` branch, or a Codex link in the description |
| Cursor | 89,167 | A `cursor/` branch, or the Cursor app as author |
| Copilot coding agent | 11,933 | A `copilot/` branch, or the Copilot app as author |
| Devin | 11,379 | The Devin app as author |
| Jules | 0 | The Jules app as author |

Don't read this as market share. Claude Code adds its line to a pull request [unless you turn it off](https://code.claude.com/docs/en/settings-reference). Code written with Copilot's editor suggestions or with Cursor on your own machine usually leaves nothing to search for.

The marks also change without notice. Codex put a link in its descriptions until early November 2025, and then the link disappeared: 97,461 matches in the week of 20 October, 3 in the week of 10 November. If I had counted only the text, Codex would look dead. Counting `codex/` branches fixes that.

Claude has the same problem now. About a third of its pull requests in December had a `claude/` branch but not the usual line. A count by text alone, the easiest one to run, misses all of them.

Also, a bot isn't always an AI. Dependabot opened 952,537 public pull requests in the week of 30 November, and Renovate another 186,712. Those are dependency updates from ordinary scripts, and I left them out.

## Do AI pull requests get merged?

Mostly, yes. For the week of 30 November I checked every public pull request again on 23 December:

| Pull requests opened 30 Nov to 6 Dec | Opened | Merged by 23 Dec |
|---|---|---|
| With the Claude Code line | 1,766,707 | 91.6% |
| All others, bots included | 8,047,565 | 78.4% |

Bots pull the second row down, so it isn't a fair comparison with people. For that I took 24 random moments in the same week and read the next 100 pull requests from each, both marked and unmarked. Then I dropped the bot accounts. The "people" column still includes any agent work that isn't marked as Claude's, so the real difference could be larger or smaller.

| Stars on the repo | Claude-marked, merged | People, no Claude mark, merged |
|---|---|---|
| 0 | 94.7% (of 1,222) | 90.5% (of 867) |
| 1 to 9 | 94.7% (of 639) | 93.2% (of 396) |
| 10 to 99 | 91.0% (of 221) | 86.6% (of 119) |
| 100 or more | 71.9% (of 260) | 69.1% (of 181) |

In small repos, marked pull requests are merged slightly more often. In repos with 100 stars or more, the gap is too small for this sample to mean anything. The size of the project makes a much bigger difference than the mark does.

GitHub sees the same direction: Octoverse reports that by September, 90% of agent pull requests were merged within two weeks, against 86% for the rest.

## Most are in small, personal repos

A high merge rate sounds like approval by someone else. Often there is no one else.

- 61% of Claude-marked pull requests were opened by the owner of the repository.
- 52% were in a repo with zero stars.
- 35% of the merged ones in those zero-star repos were merged within five minutes.
- 59% were in a repo created since 1 September 2026.

People's unmarked pull requests look much the same. 60% are in the author's own repo and 55% are in a repo with zero stars, where nearly half are merged inside five minutes.

So the typical public pull request, marked or not, looks like one person working alone and using the pull request as a save point. When you read that agents write a third of all pull requests, picture that, and not a third of the changes to the software you depend on.

It is slower where other people have to agree. In repos with 100 stars or more, the median merged Claude pull request waited 144 minutes, and 28% hadn't been merged at all by the time I looked.

## What it looks like in well-known projects

I ran the same searches on 14 large projects, for pull requests opened from 1 to 21 December 2026.

| Project | Pull requests | With an agent's mark | Share |
|---|---|---|---|
| [n8n](https://github.com/n8n-io/n8n) | 2,322 | 555 | 23.9% |
| [Next.js](https://github.com/vercel/next.js) | 829 | 152 | 18.3% |
| [Home Assistant](https://github.com/home-assistant/core) | 2,763 | 488 | 17.7% |
| [Python (CPython)](https://github.com/python/cpython) | 1,012 | 68 | 6.7% |
| [Kubernetes](https://github.com/kubernetes/kubernetes) | 532 | 31 | 5.8% |
| [React](https://github.com/react/react) | 295 | 10 | 3.4% |
| [Godot](https://github.com/godotengine/godot) | 470 | 14 | 3.0% |
| [VS Code](https://github.com/microsoft/vscode) | 1,729 | 38 | 2.2% |
| [Django](https://github.com/django/django) | 145 | 3 | 2.1% |
| [OpenClaw](https://github.com/openclaw/openclaw) | 14,893 | 282 | 1.9% |
| [LangChain](https://github.com/langchain-ai/langchain) | 273 | 4 | 1.5% |
| [LLVM](https://github.com/llvm/llvm-project) | 6,003 | 73 | 1.2% |
| [Nixpkgs](https://github.com/NixOS/nixpkgs) | 9,250 | 32 | 0.3% |
| [Rust](https://github.com/rust-lang/rust) | 871 | 0 | 0.0% |

Three projects sit between 17% and 24%. The other eleven are under 7%, and Rust has none at all.

A low number doesn't prove that people wrote everything by hand. OpenClaw is itself an AI agent and took in 14,893 pull requests in three weeks, but only 1.9% carry a mark. A project's own template can replace the agent's text, and contributors can switch it off. What the table does show is where agent work is out in the open.

## Check any repository yourself

You need the [GitHub CLI](https://cli.github.com/), signed in. Swap in your repo and date:

```bash
R="n8n-io/n8n"; SINCE="2026-12-01"
for mark in '' '"Generated with Claude Code" in:body' 'head:claude/' 'head:codex/' 'head:cursor/' 'head:copilot/'; do
  n=$(gh api -X GET search/issues -f q="repo:$R is:pr created:>=$SINCE $mark" --jq .total_count)
  echo "$n  ${mark:-all pull requests}"
  sleep 3
done
```

The `sleep` is there because GitHub limits how fast you can search. Don't add the lines together: one pull request can have both the text and the branch name.

To list the pull requests instead of counting them:

```bash
gh pr list -R n8n-io/n8n --state all --limit 20 \
  --search '"Generated with Claude Code" in:body'
```

## Should your own pull requests carry the mark?

If other people review your code, I'd leave it on. A reviewer who knows an agent wrote something will look harder at the parts agents get wrong. Some projects ask for it, so check the contributing guide first.

If you want it off in Claude Code, set empty strings in `settings.json`:

```json
{
  "attribution": {
    "commit": "",
    "pr": ""
  }
}
```

The older `includeCoAuthoredBy` setting still works but is deprecated.

To hold agents to the same rules as people, put the rules where they read them. We compared the two common files in [AGENTS.md vs CLAUDE.md](/posts/agents-md-vs-claude-md/), and [Claude Code hooks](/posts/claude-code-hooks-examples/) can block a commit that fails your checks.

## Data and method

- **Counts:** GitHub's search API, public repositories only, read on 23 December 2026. One full week a month (Monday to Sunday), starting with the first Monday on or after the 5th, plus the week of 14 December. GitHub marked every result I used as complete.
- **A mark** is any of the searches in the agents table. A pull request with two marks counts once.
- **What the count misses:** private repositories, agents with their signature turned off, code pasted in from a chat window, and any mark I don't know about. The real share is higher.
- **What it could overcount:** a person can name a branch `codex/something` or quote the line. I read 240 pull requests found by branch name and all 240 had the right prefix. In 2,400 found by the Claude text, 97.7% had the exact line, and the rest had a variation of it.
- **Counts move:** deleted repositories take their pull requests with them. I ran the December week twice and got 2,977,659 and 2,977,674. Weeks I first counted in mid-December had shrunk by 1% or less by the 23rd.
- **The sample:** 24 random moments between 30 November and 6 December, 100 pull requests each, for 4,799 in 3,961 repositories. It isn't a perfect random sample, since pull requests close in time can be related. The share with the Claude line in it was 18.0%, the same as in the full count for that week.

Two other counts are worth reading. [Amplifying's year in review](https://amplifying.ai/research/coding-agents-2026) follows the marks week by week through 2026. [Aidealy's study](https://aidealy.ai/en/research/ai-agent-pull-requests-open-source-study-2026) looked at about 400 organisation-owned projects with more than 1,000 stars and found agents opened 21% of the pull requests merged in October.

The totals and scripts are on GitHub at [ScriptXeno/ai-pull-requests](https://github.com/ScriptXeno/ai-pull-requests). It has counts only, with no usernames or repository lists.

## FAQ

### What percentage of GitHub pull requests are made by AI?

At least 28.7% of public pull requests in mid-December 2026 carried an AI agent's mark. GitHub, which also counts private repositories, put it at more than 40% for September 2026.

### Which AI agent opens the most pull requests on GitHub?

Among public pull requests with a visible mark, Claude Code, with about 2.5 million in one December week. Codex was second with about 339,000. Claude Code signs its pull requests by default, which makes it easier to count than most.

### Can you tell if a pull request was written by AI?

Only if it says so. Look at the description, the branch name, the author and the commit trailers. Without a mark, there is no reliable way to know.
