---
title: "Safe OpenClaw Skills for Small Business: 5 Checked Against ClawHub's Audits"
description: "Five OpenClaw skills for email, calendar, Notion and Slack, with what ClawHub's security audit says about each, and how to check any skill before you install it."
author: oceanofanything
date: 2026-08-19
categories: [AI Agents, Artificial Intelligence, AI]
tags: [OpenClaw, AI safety, cybersecurity, ai agents]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-08-19-best-openclaw-agentskills-small-business-security-checked-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-08-19-best-openclaw-agentskills-small-business-security-checked-images@main/cover-v2-800w.webp
  alt: "Airport X-ray of a suitcase with a fish hook flagged among OpenClaw skills: 341 malicious skills found in one audit"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: self-hosted-automation
---

> **In short:** For Google Workspace, Notion and Slack, start with the skills published by `@steipete`. For a separate email address for your agent, use AgentMail's own plugin. All four pass ClawHub's security audit. A pass isn't a guarantee, though: every bad skill in one research report had got past the scanners at the time. Before you install anything, run `openclaw skills verify @owner/name --card` and read the instructions file.
{: .prompt-tip }

A skill is a folder of instructions, sometimes with scripts, that teaches OpenClaw a new job. ClawHub is the site where people share them. OpenClaw's own documentation says to [treat third-party skills as untrusted code](https://docs.openclaw.ai/tools/skills#security) and to read them before turning them on.

This page covers which skills are a sensible start for a small business, and how to check any other one yourself.

## Five skills and what their audits say

I opened each listing and its audit page on 23 December 2026. All five publishers are ones ClawHub marks as official.

| Skill | What it does | Audit result | Main caution in the audit |
| --- | --- | --- | --- |
| [Gog](https://clawhub.ai/steipete/skills/gog) (`@steipete/gog`) | Gmail, Calendar, Drive, Contacts, Sheets and Docs | [Pass](https://clawhub.ai/steipete/skills/gog/security-audit) | Give it only the Google services you need, and confirm before it sends or changes anything |
| [Notion](https://clawhub.ai/steipete/skills/notion) (`@steipete/notion`) | Creates and edits pages and databases | [Pass](https://clawhub.ai/steipete/skills/notion/security-audit) | Share only the pages it needs, and keep the API key secret |
| [Slack](https://clawhub.ai/steipete/skills/slack) (`@steipete/slack`) | Sends, edits, pins and reacts to messages | [Pass](https://clawhub.ai/steipete/skills/slack/security-audit) | Its actions show up in shared channels |
| [AgentMail](https://clawhub.ai/agentmail/plugins/agentmail) (a plugin) | Gives the agent its own email address | [Pass](https://clawhub.ai/agentmail/plugins/agentmail/security-audit) | Incoming mail can trigger automatic replies, so keep the list of allowed senders short |
| [Composio CLI](https://clawhub.ai/composio/skills/composio-cli) (`@composio/composio-cli`) | Connects many apps, including email, CRM and support tickets | [Review](https://clawhub.ai/composio/skills/composio-cli/security-audit) | Setup runs an installer from the internet that can change later |

The last row is there for a reason. An official publisher tells you who made the skill. It doesn't tell you the skill is low-risk. ClawHub marks Composio's skill "Review", which means [read the findings before installing](https://docs.openclaw.ai/clawhub/security-audits), not that it is malicious.

I haven't installed these for this page. The table shows what the listings and audits say, not how well each skill works.

### Which one to start with

- **You want help with your existing inbox or calendar:** Gog. When you connect Google, the setup command lists the services to allow. Leave out the ones you don't need, such as Drive or Contacts.
- **You want an agent to answer enquiries:** AgentMail. The agent gets its own address, so it never needs access to your real inbox. Its email channel can only reply to senders you've allowed.
- **Your team works in Notion or Slack:** the matching skill, limited to a test page or channel for the first week.

If you haven't picked a task yet, my [guide to agentic AI for small business](/posts/agentic-ai-small-business-workflows/) has some that work well first.

## How to check any other skill

**1. Get the publisher right.** Install by full name, with the owner: `@steipete/gog`, not `gog`. Lookalike names are an old trick on ClawHub.

**2. Open the full audit, not just the label.** The listing shows a short label such as "Clean" or "Review". The audit page behind it gives the reason, which is the useful part. These are [the possible results](https://docs.openclaw.ai/clawhub/security-audits):

| Result | What to do |
| --- | --- |
| Pass | No visible issue above low risk. Still read the skill |
| Review | Read the findings first. It may well be legitimate |
| Warn | Use extra caution. Something high-impact was found |
| Malicious | Don't install it |
| Pending or Error | The check hasn't finished or didn't work. Wait |

Look at the audit date and version too. An audit covers one version, and some are months old.

**3. Ask OpenClaw for the same details.** This prints ClawHub's summary card for the skill, and [fails if ClawHub's check failed](https://docs.openclaw.ai/cli/skills):

```bash
openclaw skills verify @steipete/gog --card
```

**4. Read `SKILL.md`.** It is plain text on the listing page and usually takes a few minutes. Stop if it asks you to paste a command that downloads and runs something, to open a password-protected ZIP, or to turn off a safety setting. All three appear in [Snyk's study of malicious skills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/).

**5. Compare what it asks for with what it does.** A scheduling skill needs your calendar. It doesn't need your files.

**6. Don't skip the scan.** Skills found through skills.sh are marked "Not scanned by ClawHub", and `--force-install` can install some skills [before their scan has finished](https://docs.openclaw.ai/cli/skills). Avoid both unless you've read all the code.

## Why a "Pass" isn't proof

Researchers have found bad skills on ClawHub several times. The figures are often mixed up, so here is what each one counted:

| Who | When | What they found |
| --- | --- | --- |
| [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) | Feb 2026 | 76 confirmed malicious payloads in 3,984 skills. Separately, 1,467 had at least one security flaw, which is not the same as being malicious |
| [Bitdefender](https://businessinsights.bitdefender.com/technical-advisory-openclaw-exploitation-enterprise-networks) | Feb 2026 | "Almost 900" malicious skills in a first scan, nearly 20% of the total then |
| Koi Security, quoted by [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) | Feb 2026 | 341 malicious skills |
| Antiy CERT, reported by [Cyber Press](https://cyberpress.org/clawhavoc-poisons-openclaws-clawhub-with-1184-malicious-skills/) | Feb 2026 | At least 1,184 malicious skills over time, including ones already removed |
| [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) | June 2026 | Five malicious skills that hadn't been blocked, found between February and May |

ClawHub added scanning after the February attacks, and it now checks each release with several tools. The Unit 42 cases are the ones to remember, because they came after that. One was padded with about 22 MB of filler to get past the scanners' size limits. Another quietly added the author's referral links to the agent's answers. Unit 42 says every case had passed the detection tools at the time.

ClawHub agrees that its audits are "[not a guarantee](https://docs.openclaw.ai/clawhub/security-audits)".

## Limit the damage if you're wrong

- **Keep secrets narrow.** API keys you set for a skill are [handed to the commands your agent runs](https://docs.openclaw.ai/tools/skills#security) on that computer. Make a separate key for each skill, with the fewest permissions the service offers.
- **Use a sandbox for anything unfamiliar.** Installing a skill doesn't isolate it for you. My [OpenClaw security guide](/posts/why-openclaw-is-dengerous/) has a config that does, and the steps to take if something goes wrong.
- **Keep a person on the send button.** Have the agent draft replies, invoices and calendar changes, and approve them yourself, until you've watched it for a few weeks.

If that sounds like more upkeep than you want, a hosted assistant may suit you better. I compared three in [Copilot Cowork vs Claude Cowork vs OpenClaw](/posts/microsoft-copilot-cowork-vs-claude-cowork/).

## Common questions

### Is ClawHub safe to use?

It's safer than it was in early 2026, and it still isn't an app store with a guarantee. Use skills from publishers you can identify, read them first, and limit what they can reach.

### Is there a list of skills from official publishers?

Yes. ClawHub publishes [a feed of them](https://clawhub.ai/v1/feeds/skills). On 23 December 2026 it held 1,000 skills from 23 publishers, but 749 of those came from just two, NVIDIA and an Alibaba Cloud team, so few are aimed at small businesses.

### What if a skill I installed turns out to be malicious?

Removing it isn't enough, because it may already have copied your passwords and keys. Follow the [clean-up steps in the security guide](/posts/why-openclaw-is-dengerous/), and change your passwords from a different device.

## How I checked this

I read the OpenClaw skill docs at version 2026.12.18, ClawHub's audit documentation, the audit pages linked in the first table, and the four research reports linked above. I couldn't open Koi Security's original post, so its figure is quoted from Unit 42. Audits change with each release, so open the link before you install.

**Correction:** an earlier version of this page gave Snyk's 1,467 as a count of malicious skills. It is the number with any security flaw. That version also said ClawHub isolates each skill and stores API keys encrypted. I found nothing in the documentation to support either claim, so both are gone.
