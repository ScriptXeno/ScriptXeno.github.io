---
title: "What Is OpenClaw? How It Works, What It Costs and How Safe It Is"
seo_title: "What Is OpenClaw? Cost, Setup and 723 Security Advisories"
description: "OpenClaw is a free, open-source AI assistant that runs on your computer and answers in your chat apps. I counted its 723 security advisories to see how safe it is."
author: oceanofanything
date: 2026-02-16
last_modified_at: 2026-12-28 02:30:00 +0530
categories: [Artificial Intelligence, LLMs, news]
tags: [OpenClaw, browser automation, AI safety, cybersecurity]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-02-16-openclaw-ai-agent-automates-everything-for-free-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-02-16-openclaw-ai-agent-automates-everything-for-free-images@main/cover-v2-800w.webp
  alt: "Arcade claw machine full of mail, calendar and chat prizes: OpenClaw AI agent does things, not just talk"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: github-projects
---
OpenClaw is a free AI assistant that runs on your own computer and talks to you through apps you already use, such as WhatsApp, Telegram, Slack or Discord. You send it a message, and it can read files, use a browser, run commands and message other people for you.

That last part is why people like it and also why you should be careful with it. This page covers what it is, what it costs, and what its own security record says. For the record, I counted all 723 security advisories the project has published on GitHub.

> **In short:** OpenClaw is free under the MIT licence, but you pay for the AI model behind it. It's a good fit for one person, or a team whose members trust each other, on a machine that holds nothing you can't afford to lose. It has published 723 security advisories since January 2026, 14 of them critical. Every one lists a fixed version, so the most useful thing you can do is keep it updated. Its sandbox is off by default.
{: .prompt-tip }

## What OpenClaw is

You may have met it under another name. It was called Clawdbot, then Moltbot, before it became OpenClaw. Peter Steinberger started it, and the [OpenClaw Foundation](https://openclaw.org), a US non-profit, looks after it now. The Foundation says it has [no paid tier, hosted service or token](https://github.com/openclaw/openclaw), and that OpenAI is "a donor, not an owner".

| | On 23 December 2026 |
|---|---|
| Licence | MIT |
| GitHub repository created | 24 November 2025 |
| GitHub stars | about 396,600 |
| Latest stable version | 2026.12.21, released 25 December |
| Stable releases so far | 177 |
| Runs on | macOS, Windows, Linux, plus iOS and Android apps |
| Needs | Node.js 24.16 or newer, and an AI model |

## How it works

There are four parts to know:

- **The Gateway** is a program that stays running on your computer or server. It holds your settings, your memory files and your logins.
- **Channels** connect the Gateway to chat apps. You talk to OpenClaw there, and it replies there.
- **The model** does the thinking. You can use Claude, a GPT model, or a local one through Ollama. Your messages go to whichever provider you pick.
- **Tools, skills and plugins** are what let it act: run a command, open a web page, read a calendar.

So "runs locally" is only partly true. Your files and history stay on your machine. The text of your requests goes to the model provider, unless the model is local too.

What sets it apart from a chatbot is that it can start work by itself. You can ask for a summary of your inbox every morning at 8, and it will send one without being asked again.

## What it costs

The software costs nothing. The model is the bill, and an assistant that works all day uses a lot of tokens. For a small business in regular use I worked out [$40 to $105 a month](/posts/openclaw-small-business-cost-breakdown/), most of it model fees and not the server.

If you want to spend less on hardware, a Raspberry Pi can run it. I compared that with a lighter alternative in [PicoClaw vs OpenClaw](/posts/picoclaw-vs-openclaw-raspberry-pi-hardware/).

## How safe is it? What 723 advisories show

When a project fixes a security bug, it can publish an advisory on GitHub saying what was wrong and which version fixes it. OpenClaw does this a lot. This is every one it had published by 23 December 2026:

| Month (2026) | Advisories | Critical | High | Medium | Low |
|---|---|---|---|---|---|
| January | 3 | 0 | 3 | 0 | 0 |
| February | 220 | 3 | 61 | 128 | 28 |
| March | 204 | 10 | 70 | 107 | 17 |
| April | 108 | 1 | 39 | 53 | 15 |
| May | 67 | 0 | 13 | 50 | 4 |
| June | 45 | 0 | 33 | 12 | 0 |
| September | 75 | 0 | 30 | 40 | 5 |
| November | 1 | 0 | 1 | 0 | 0 |
| **Total** | **723** | **14** | **250** | **390** | **69** |

There were none in July, August, October or December.

**What kind of bugs?** Mostly the kind where someone, or something, could do more than it was allowed to. Of the 554 advisories that name a type of weakness, 250 (45%) are about permission checks. Another 90 are about running commands or code, and 55 about reaching files outside the allowed folder. One advisory can fall into more than one group.

**Were they fixed?** Yes, every one names a fixed version of OpenClaw. Four of them also list packages under the old names, Clawdbot and Moltbot, with no fix, so replace those if you still run them. For 567 of the 690 I could match to a release, the fix was already out when the advisory appeared.

**Is 723 bad?** It's a high number, but it doesn't prove OpenClaw is less safe than a tool that publishes nothing. A project with this many users gets a lot of researchers looking at it, and this one publishes small problems too. What the number does tell you is that an old copy is a risk. Of the 723, 487 were fixed in versions newer than 2026.3.1, and 102 in versions newer than 2026.6.1. A copy installed in the spring and never updated is missing hundreds of security fixes, including most of the critical ones.

The newest advisory I found, from 19 November, is [fixed in 2026.10.33 and 2026.11.4](https://github.com/openclaw/openclaw/security/advisories/GHSA-pw3x-g8v8-fvj2). Versions 2026.11.1 to 2026.11.3 still have the flaw, and anything older than 2026.10.33 is missing at least one published security fix.

You can check the count yourself with the GitHub command line tool:

```shell
gh api --paginate "repos/openclaw/openclaw/security-advisories?per_page=100&state=published" --jq '.[].severity' | sort | uniq -c
```

## The risk an update can't fix

OpenClaw reads things other people wrote: emails, web pages, group chats. Any of them can contain text meant to steer it. This is called prompt injection. The project's [security policy](https://github.com/openclaw/openclaw/blob/main/SECURITY.md) says that, on its own, it usually doesn't count as a vulnerability. In other words, limiting the damage is your job.

Add-ons are the other weak spot. In early February 2026, researchers at OpenSourceMalware found more than 400 malicious skills on ClawHub, OpenClaw's add-on site, uploaded within a week. Many posed as crypto trading tools and stole passwords and wallet keys, [The Verge reported](https://www.theverge.com/news/874011/openclaw-ai-skill-clawhub-extensions-security-nightmare). Read a skill before you install it, or start from the [skills I checked](/posts/best-openclaw-agentskills-small-business-security-checked/).

## Setting it up without regret

The [official guide](https://docs.openclaw.ai/start/getting-started) gets you to a first chat in about five minutes. These steps take a little longer and save trouble later:

1. **Use a separate machine or account.** An old laptop, a small server or a fresh user account all work. Don't use the login that holds your banking and work files.
2. **Give it its own accounts.** Its own email address and, for WhatsApp or Signal, its own phone number.
3. **Keep the Gateway private.** By default it only listens on your own computer. Leave it that way. If you need it from outside, follow the [exposure runbook](https://docs.openclaw.ai/gateway/security/exposure-runbook) first.
4. **Turn the sandbox on.** The docs say it's [off by default](https://docs.openclaw.ai/gateway/sandboxing). This setting puts every session except your main one in a sandbox:

```json5
{
  agents: {
    defaults: {
      sandbox: { mode: "non-main", scope: "session", workspaceAccess: "none" },
    },
  },
}
```

{:start="5"}
5. **Run the built-in check, then keep it updated.**

```shell
openclaw security audit
openclaw update
```

For a locked-down config, ways to spot trouble and what to do if it's hacked, see my [OpenClaw security guide](/posts/why-openclaw-is-dengerous/).

## Should you use it?

**Try it if** you're comfortable with a terminal, you have a spare machine, and the jobs you have in mind are low-risk: reminders, summaries, research, tidying files.

**Skip it for now if** you'd be connecting it to customer data, payments or a shared inbox, or if nobody will be in charge of updates. OpenClaw's docs are clear that one Gateway shouldn't be shared by people who don't trust each other.

**Look at something else if** your task is the same steps every time. A workflow tool costs less to run and does the same thing twice. I compared the options in [n8n vs OpenClaw vs a custom agent](/posts/n8n-vs-openclaw-vs-custom-agent/).

## FAQ

### Is OpenClaw really free?

The software is, under the MIT licence. You still pay for the AI model unless you run a local one, plus a server if you don't use your own computer.

### Is OpenClaw the same as Clawdbot and Moltbot?

Yes. Those are its two earlier names.

### Does OpenClaw work without the internet?

Partly. With a local model it can think offline, but chat apps, email and web browsing all need a connection.

### Is OpenClaw safe?

It can be reasonably safe on a separate machine, kept up to date, with the sandbox on and few permissions. It isn't safe if you install it on your main computer, connect everything and forget about it.

### Which version of OpenClaw should I run?

The latest stable one. At a minimum, use 2026.10.33 or, if you're on a 2026.11 version, 2026.11.4. Both fix the newest advisory published as of 28 December 2026.

## How I counted

I read the published advisories from GitHub's public API on 23 December 2026 and used the severity the project gave each one. Weakness types come from the CWE labels on the advisories; 169 have none. For timing, I compared each advisory's date with the release date of the first fixed version it names. Advisories for ClawHub, which has its own repository, aren't included.
