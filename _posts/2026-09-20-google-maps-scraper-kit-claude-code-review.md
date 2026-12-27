---
title: "Google Maps Scraper Kit Review: What Version 2 Changed"
seo_title: "Google Maps Scraper Kit for Claude Code: Version 2 Review"
description: "google-maps-scraper-kit now runs its own engine without Docker and moved from MIT to AGPL. What you get, how to set it up, its limits, licence and risks."
author: oceanofanything
date: 2026-09-20 18:58:00 +0530
last_modified_at: 2026-12-28 02:30:00 +0530
categories: [GitHub Projects, AI Tools, Developer Platforms]
tags: [python, email-scraper, github, ai coding tools]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-09-20-google-maps-scraper-kit-claude-code-review-images@main/cover-v3.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-09-20-google-maps-scraper-kit-claude-code-review-images@main/cover-v3-800w.webp
  alt: "Folded city map with red pins for Google Maps Scraper Kit: its own engine since version 2, no Docker needed"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: email-outreach
---
[google-maps-scraper-kit](https://github.com/Mahanaicoach/google-maps-scraper-kit) turns a request like "scrape gyms in Miami" into a CSV of businesses with phone numbers, websites and emails. It runs on your own computer, needs no API key, and comes with a skill for Claude Code. It's free, but it breaks Google's terms of service, and the contact details it collects are personal data.

We first reviewed it in September 2026, when it was a thin layer over another project's scraper. **That's no longer true.** Version 2.0, released on 1 November, has its own engine, so we rewrote this review.

It's based on the project's code, README, licence files and pull requests on 28 December 2026. We haven't run version 2 ourselves, and the speed figures below are the maintainer's.

## What changed since version 1

| | Version 1 (September 2026) | Version 2 (December 2026) |
|---|---|---|
| Scraping engine | [gosom/google-maps-scraper](https://github.com/gosom/google-maps-scraper) in Docker | Its own, in Python, driving headless Chrome |
| Docker | Required | Optional |
| Licence | MIT | AGPL-3.0 on the main branch, MIT up to 2.3.2 |
| Email lookup | From the listing's website | Homepage, then contact and about pages |
| Social links | Instagram, Facebook, LinkedIn, optional | Six networks, on by default |
| Outside fixes merged | None | 10 of 25 pull requests |
| GitHub stars | 673 | 2,920 |

The old engine's design lives on in one way. The kit kept its job API and column names, so files and scripts made for version 1 [still work](https://github.com/Mahanaicoach/google-maps-scraper-kit/blob/master/CREDITS.md).

## What you get

The default output has eight fields: name, phone, email, website, category, address, rating and review count. Six columns for Instagram, Facebook, LinkedIn, TikTok, YouTube and X follow. Add `--full` for every raw column.

These options are the useful ones for finding leads:

- **`--no-website`** lists businesses that don't have a site yet.
- **`--tech`** looks for ad and analytics tags on each website, and puts likely advertisers first.
- **`--verify-emails`** checks that each email's domain can receive mail. It doesn't check the mailbox itself.
- **`--exclude earlier.csv`** skips businesses you already have.
- **`--grid 3`** splits a city into nine map tiles, because Google shows only about 120 results per search.

The maintainer [measured](https://github.com/Mahanaicoach/google-maps-scraper-kit#measured-not-estimated) 100 dentists in Denver in 44 seconds, 42 of them with an email. Expect that kind of share: many listings have no website, and many sites show no address.

## How to set it up

You need Python 3.9 or newer, and Chrome, Edge, Brave or Chromium. Without a browser, the first start downloads one of about 100 MB.

```bash
git clone https://github.com/Mahanaicoach/google-maps-scraper-kit.git
cd google-maps-scraper-kit
python3 scripts/engine.py start
python3 scripts/scrape.py "dentists in Denver CO" --city "Denver, CO" --depth 5
```

On Windows, type `py` instead of `python3`. Each step of `--depth` loads about 20 more places, so 5 gives up to about 100. Stop the engine with `python3 scripts/engine.py stop`.

### Using it from Claude Code

Open the folder in Claude Code and the skill loads with four slash commands. `/scrape gyms in Miami, FL` runs a search, `/scrape-batch` runs a list of them, `/scrape-setup` starts the engine, and `/scrape-jobs` lists or deletes jobs.

Two details matter before you do that:

- **It pre-approves its own commands.** The folder's [settings file](https://github.com/Mahanaicoach/google-maps-scraper-kit/blob/master/.claude/settings.json) lets Claude run the kit's scripts and a few Docker commands without asking. Anything else still asks.
- **It keeps scraped text away from the model.** Since November, a hook shows you the first rows directly instead of passing them to Claude. That lowers the risk of a business listing carrying hidden instructions for your agent.

Read any third-party skill before you install it. Our [checklist on the skills.sh credential theft campaign](/posts/skills-sh-credential-theft-campaign-checklist/) shows what to look for.

## The licence depends on which copy you take

This is easy to miss. The main branch has been AGPL-3.0 since 19 November 2026. The newest release, 2.3.2 from 10 November, is still MIT. The four commands above clone the main branch, so they give you the AGPL version.

| What you want to do | AGPL version | Release 2.3.2 (MIT) |
|---|---|---|
| Build lead lists for yourself or clients | Fine | Fine |
| Change it for your own team | Fine | Fine |
| Offer a changed version to others as a service | You must publish your source, or buy a licence | Fine, keep the licence notice |
| Put it in a closed product | Needs the commercial licence | Fine, keep the licence notice |

The project explains its side in [COMMERCIAL.md](https://github.com/Mahanaicoach/google-maps-scraper-kit/blob/master/COMMERCIAL.md). Prices aren't listed. To get the MIT copy, run `git checkout v2.3.2` after cloning, but you'll miss later fixes.

## Is it maintained?

Better than in September. Back then, three fixes from strangers had no answer. Two of those were merged on 1 October, and the third was closed because the same fix had gone in through another pull request.

The pace has slowed since. There have been no releases since 10 November, and the last change to the main branch, on 4 December, added a sponsor. Three outside pull requests are open. One of them, [#70](https://github.com/Mahanaicoach/google-maps-scraper-kit/pull/70), tightens the check that stops the crawler from connecting to addresses on your own network, and had no reply from the maintainer when we looked.

One person writes nearly all the code: 168 of the 178 commits GitHub counts. The kit also shows paid sponsors, including proxy sellers, in its README and web page. That isn't hidden, but keep it in mind when it suggests a proxy.

## Kit or gosom's original scraper?

The original project is still active and larger, with 9,025 stars and a release on 24 December 2026. It's MIT-licensed, written in Go, and has [its own agent skill](https://github.com/gosom/google-maps-scraper/pull/314).

- **Pick the kit** if you want a clean lead list with emails and social links and don't want Docker.
- **Pick gosom's scraper** if you need a permissive licence, a longer track record or a base for your own product.

## Risks to know first

- **Google's terms.** Scraping Maps breaks them, and the README says so. That's a contract matter between you and Google.
- **Blocks.** Heavy use can get your IP address limited for minutes to hours, according to the README. It says your Google account isn't affected. Start at depth 5 and run one job at a time.
- **It hides that it's headless.** Google shows a reduced page to headless Chrome, so the engine [changes its browser name](https://github.com/Mahanaicoach/google-maps-scraper-kit#honest-limits) to look like normal Chrome. If Google changes its check, results may get thinner.
- **Personal data.** Phone numbers and emails can fall under GDPR, CCPA and similar laws, even when they're public. You need a lawful reason to contact people, and a way for them to opt out.

In the US, *[hiQ Labs v. LinkedIn](https://en.wikipedia.org/wiki/HiQ_Labs_v._LinkedIn)* suggested that scraping public pages isn't computer crime. The case still ended with a $500,000 judgment against hiQ, so it isn't a free pass. This isn't legal advice.

## After the export

Clean the list before you send anything. If some rows have a website but no email, [MailGrab](/posts/mailgrab-the-ultimate-email-scraper/) can crawl those sites, and it also [works inside Claude Code](/posts/mailgrab-v2-mcp-server-ai-coding-agents/). MailGrab is built by the author of this blog. Our [comparison of email scrapers on GitHub](/posts/best-email-scraper-projects-github/) covers other options, and the [guide to bulk email senders](/posts/best-bulk-email-sender-free/) covers sending. The rest of the series is in our [email outreach hub](/email-outreach/).

## FAQ

### Is google-maps-scraper-kit free?

Yes. You can use it free, including at work. A paid licence only matters if you want to offer a changed version to others without publishing your source.

### Does it need Docker or a Google Maps API key?

Neither. Version 2 runs with Python and Chrome. Docker is optional.

### Does it still use gosom's scraper?

No. Version 1 did. Version 2.0 replaced it with the kit's own engine, and [CREDITS.md](https://github.com/Mahanaicoach/google-maps-scraper-kit/blob/master/CREDITS.md) says it contains none of the old code.

### How many businesses can it find?

About 120 per search, which is Google's limit. `--grid` and `--deep-scan` split a city into smaller areas to get past it, but they're slower and more likely to be blocked.

### Can scraping Google Maps get my account banned?

The README says no: the limit applies to your IP address for minutes to hours. We found no other evidence either way.

### Can I use it without Claude Code?

Yes. The scripts run from any terminal, there's a simple web page at `localhost:8080`, and the skill also works in Codex and Cursor.
