---
title: "Best Open-Source Email Marketing Software (2026): 13 Compared"
description: "I compared 13 open-source email marketing and newsletter platforms, from listmonk and Mautic to Keila, on GitHub activity, features and the real cost to send."
author: oceanofanything
date: 2026-12-08 09:00:00 +0530
categories: [Self-Hosting, Email Marketing]
tags: [email security, bulk email, self-hosted email, docker]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-08-open-source-email-marketing-software-images@main/2026-12-08-open-source-email-marketing-software.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-08-open-source-email-marketing-software-images@main/thumb-800w.webp
  alt: "A listmonk subscriber CSV, the two RFC 8058 one-click unsubscribe headers, and $10 to send 100,000 emails on Amazon SES"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: email-outreach
---

The best open-source email marketing software in 2026 is **listmonk** for newsletters and mailing lists, **Mautic** if you need real marketing automation (lead scoring, multi-step campaigns, forms and landing pages), and **Keila** if you want a simpler newsletter tool with a good editor and tracking you can switch off. On PHP hosting, **phpList** still works. For product emails triggered by events in your app, look at **Dittofeed** or **Plunk**. Every one of these needs something to actually deliver the mail, and for most people that is Amazon SES, which costs $1 for 10,000 emails.

I pulled GitHub data for 15 repositories on 3 December 2026 with the `gh` CLI and read each project's own docs for requirements and features. I did not install these tools for this post, so nothing below is a hands-on benchmark. If you are after something else: bulk sending scripts on GitHub are in [Best Open-Source Bulk Email Senders](/posts/best-bulk-email-sender-free/), and mailbox servers (IMAP, webmail) are in [Best Self-Hosted Email Server in 2026](/posts/best-self-hosted-email-server/).

## TL;DR

- **listmonk**: one Go binary plus PostgreSQL 12+. Double opt-in, SQL segments, templates, analytics, transactional API. 24,553 stars. v7 is in beta.
- **Mautic**: the full marketing automation suite. Heavy (PHP 8.2+, MySQL 8.4 or MariaDB 10.11), and the most open issues of any active project here.
- **Keila**: small Elixir app in one Docker image, PostgreSQL 14+, three editors, double opt-in, sends through SMTP, SES, Sendgrid, Mailgun or Postmark.
- **phpList**: the old reliable for PHP hosting. v3.7.0 reached GitHub on 30 November 2026.
- **Notifuse**: the most features per megabyte (automations, MJML, analytics), but versions from v40 on are under the Business Source License, not an open source license.
- **Plunk** and **Dittofeed**: event-driven journeys for SaaS products more than newsletters.
- **BillionMail**: campaign tool and mail server in one stack, but no commits since 11 June 2026.
- **Ghost** is a publishing platform that sends newsletters, and needs Mailgun for bulk sending. **Mailman 3** runs discussion lists. **Postal** is a sending server you can put behind any of them.
- Dropped: **Laudspeaker**. Its README now says it is no longer under active development.

## GitHub activity compared (3 December 2026)

Collected with the GitHub REST API through `gh` between 18:14 and 18:16 UTC on 3 December 2026. Open issues exclude pull requests. "Releases (12 mo)" counts non-draft GitHub releases published since 3 December 2025. Contributors include anonymous commit authors (`anon=1`). Mailman lives on GitLab, so its row comes from the GitLab API and PyPI.

| Project | Stars | Open issues | Last commit | Latest stable release | Releases (12 mo) | License | Language | Contributors |
|---|---|---|---|---|---|---|---|---|
| [Ghost](https://github.com/TryGhost/Ghost) | 55,973 | 36 | 2026-12-03 | v6.80.0 (2026-12-01) | 95 | MIT | TypeScript | 950 |
| [listmonk](https://github.com/knadh/listmonk) | 24,553 | 58 | 2026-12-01 | v6.2.0 (2026-06-26) | 6 + nightly | AGPL-3.0 | Go | 306 |
| [Postal](https://github.com/postalserver/postal) | 17,003 | 52 | 2026-11-20 | 3.5.0 (2026-11-20) | 5 | MIT | Ruby | 56 |
| [BillionMail](https://github.com/Billionmail/BillionMail) | 16,521 | 239 | 2026-06-11 | v4.9 (2025-12-11) | 1 | AGPL-3.0 | Go | 18 |
| [Mautic](https://github.com/mautic/mautic) | 11,162 | 146 | 2026-12-03 | 7.3.0 (2026-12-10) | 20 | GPL-3.0 | PHP | 535 |
| [Mailtrain](https://github.com/Mailtrain-org/mailtrain) | 5,747 | 12 | 2026-11-19 | v2.20210609.0 (2021-06-09) | 2 (v3 RCs) | GPL-3.0 | JavaScript | 109 |
| [Plunk](https://github.com/useplunk/plunk) | 5,650 | 37 | 2026-12-03 | v0.18.0 (2026-11-01) | 20 | AGPL-3.0 | TypeScript | 66 |
| [Dittofeed](https://github.com/dittofeed/dittofeed) | 3,096 | 37 | 2026-10-12 | v0.23.0 (2025-12-01) | 21 (mostly alphas) | MIT | TypeScript | 31 |
| [Laudspeaker](https://github.com/laudspeaker/laudspeaker) | 2,639 | 18 | 2026-07-10 | v.1.7.0 (2024-06-06) | 0 | AGPL-3.0 (ee/ separate) | TypeScript | 14 |
| [Notifuse](https://github.com/Notifuse/notifuse) | 2,314 | 7 | 2026-11-27 | v45.0 (2026-11-27) | 80 | BSL 1.1 (v40+) | Go | 6 |
| [Keila](https://github.com/pentacent/keila) | 2,275 | 74 | 2026-12-02 | 0.40.2 (2026-11-04) | 12 | AGPL-3.0 | Elixir | 39 |
| [SendPortal](https://github.com/mettle/sendportal) | 2,194 | 50 | 2026-10-22 | v4.0.0.1 (2026-10-22) | 2 | MIT | PHP | 13 |
| [MailCheap](https://github.com/marclou/mailcheap) | 1,809 | 0 | 2026-12-01 | none yet | 0 | AGPL-3.0 | JavaScript | 1 |
| [phpList](https://github.com/phpList/phplist3) | 883 | 84 | 2026-11-30 | v3.7.0 (2026-11-30) | 5 | AGPL-3.0 | PHP | 100 |
| [Mailman 3](https://gitlab.com/mailman/mailman) (GitLab) | 297 | 380 | 2026-12-03 | 3.3.10 (2024-10-02) | 0 | GPL-3.0 | Python | n/a |

A few rows need context. listmonk's newest tagged builds are the v7.0.0 betas (beta.3 on 28 November 2026), so v6.2.0 is the last stable one. Six CVEs published between 13 November and 11 December 2026 affect v6.2.0, and their fixes had only reached the beta on 23 December, so keep listmonk's `/admin` and `/api` off the public internet until a fixed stable release ships. Mailtrain's last stable release is from 2021, but v3.0.0-rc.2 came out on 25 November 2026, so the project is alive again. Dittofeed's last stable tag is a year old and its recent releases are v0.24 alphas. MailCheap is two months old (created 10 October 2026) with one contributor and no releases, so it's one to watch, not one to bet a list on yet. GitHub reports Mautic's and Laudspeaker's licenses as "NOASSERTION", and I read the LICENSE files to fill those cells.

## What each platform does and needs

"Sends via" is the part people miss. Most of these tools are list managers and campaign schedulers. They hand the mail to a relay. Only BillionMail and Postal run their own outbound mail server.

| Project | Best for | Stack | Install | Sends via | Automation |
|---|---|---|---|---|---|
| listmonk | Newsletters, big lists | Go + PostgreSQL 12+ | Binary, Docker Compose | Any SMTP (multiple queues), webhook messengers | No journeys |
| Mautic | Marketing automation | PHP 8.2 to 8.5, MySQL 8.4 / MariaDB 10.11 | Composer, official Docker image | SMTP or another [Symfony Mailer](https://docs.mautic.org/en/5.x/configuration/settings.html) transport | Yes, campaign builder |
| Keila | Simple newsletters | Elixir + PostgreSQL 14+ | Docker image | SMTP, SES, Sendgrid, Mailgun, Postmark | Not listed |
| phpList | PHP hosting | PHP + MySQL | Web install, Docker image | SMTP, built-in SES support | RSS campaigns |
| Notifuse | Newsletters plus journeys | Go + PostgreSQL 17+ | Docker Compose | SES, Mailgun, Postmark, Mailjet, SparkPost, SendGrid, SMTP | Yes, visual flows |
| Plunk | SaaS product email | TypeScript | Docker image | AWS SES | Yes, workflows |
| Dittofeed | Lifecycle journeys | TypeScript, PostgreSQL + ClickHouse | Docker Compose | Sendgrid, SES and other ESPs | Yes, journeys |
| SendPortal | Laravel shops | PHP 8.3+, MySQL 5.7+ / PostgreSQL 10+ | Composer | SES, Postmark, SendGrid, Mailgun, Mailjet, Postal, SMTP | Not listed |
| Mailtrain | Existing v2 users | Node.js + MySQL 8 / MariaDB 10 | Install scripts, Docker | SMTP, SES | Triggered and RSS campaigns |
| BillionMail | All-in-one with own MTA | Go, Postfix, Dovecot, rspamd, PostgreSQL, Redis | install.sh, Docker Compose | Its own Postfix | Not listed |
| Ghost | Publishers | Node.js + MySQL 8 | Ghost-CLI on Ubuntu, Docker Compose (newer) | Mailgun for bulk | Not covered here |
| Mailman 3 | Discussion lists | Python 3.9 to 3.13 | pip/virtualenv, community Docker images | Your MTA (Postfix, Exim) | No |
| Postal | Sending backend | Ruby + MariaDB 10.6+ | Docker | Itself | n/a |

## listmonk

[listmonk](https://listmonk.app/) is a single Go binary that needs a PostgreSQL database, version 12 or newer, and nothing else. You can run the binary directly or use the official Docker Compose file. The feature list on its site covers single and double opt-in lists, Go templates with a drag-and-drop builder, WYSIWYG, Markdown and raw HTML editors, campaign analytics (bounces, top links, comparisons), a transactional API, several SMTP queues at once, and a media library that can sit on S3-compatible storage. The site also quotes a production campaign of more than 7 million emails where peak RAM was 57 MB.

Segmentation is the part I like most, and it's also the catch for non-technical users. You segment by writing partial Postgres SQL against subscriber fields and a JSON attributes column, like this example from the docs:

```sql
subscribers.attribs->>'city' = 'Bengaluru' AND (subscribers.attribs->>'projects')::INT > 3
```

Imports are plain CSV with an `email,name,attributes` header, where `attributes` holds that JSON. There is no drip or journey builder. v7 (in beta) is mostly a new lighter admin UI, public campaign archives with RSS, and OIDC changes, plus breaking changes: SES bounce webhooks now need configured SNS topic ARNs, and `app.from_email` becomes an array. Wait for the stable release if you have scripts that touch the settings API.

## Mautic

[Mautic](https://github.com/mautic/mautic) is the only full marketing automation suite on this list: contacts, segments, a visual campaign builder, forms, landing pages and lead scoring. Its [requirements page](https://www.mautic.org/download/requirements) lists PHP 8.2, 8.3, 8.4 or 8.5 for Mautic 7.0, and at least MySQL 8.4 or MariaDB 10.11. The README recommends installing through Composer, and there is an official Docker image built from [mautic/docker-mautic](https://github.com/mautic/docker-mautic). Since Mautic 5, sending is configured as a Symfony Mailer DSN.

It is also the most work to run. Segment rebuilds and campaign steps run as console commands from [cron](https://docs.mautic.org/en/5.x/configuration/cron_jobs.html) (for example `mautic:segments:update`), and 146 open issues against 535 contributors tells you it's a big codebase that moves steadily (20 releases in 12 months). Pick it when you need automation and scoring. For a weekly newsletter it's far more than you need.

## Keila

[Keila](https://www.keila.io/) is a newsletter tool written in Elixir that ships as one Docker image, `pentacent/keila`, and needs PostgreSQL 14 or newer. Its site lists double opt-in, a sign-up form builder, segments with a visual editor and a segment language, three editors (block, Markdown with WYSIWYG, MJML), open and click tracking that you can turn off entirely, and an API for contacts and campaigns. The README says SMTP, AWS SES, Sendgrid, Mailgun and Postmark are supported as senders.

It's still versioned 0.x. The latest release, 0.40.2 on 4 November 2026, was a security update for three high-severity CVEs in dependencies and dropped support for unsigned unsubscribe links from before v0.11.0. I didn't find an automation or drip feature in its docs.

## phpList

[phpList](https://github.com/phpList/phplist3) has been around longer than anything else here and is still the one you can install on ordinary PHP hosting. The README lists analytics, segmentation, personalisation, bounce processing, plugins, RSS-to-email campaigns and built-in Amazon SES support, and there is a `phplist/phplist` Docker image. v3.7.0 went out on GitHub on 30 November 2026 after RCs running back to January 2025. The admin UI looks dated, and the download page points to an external wiki for system requirements rather than stating them.

## Notifuse

[Notifuse](https://github.com/Notifuse/notifuse) packs a lot into a Go binary: lists with double opt-in, self-updating segments, a visual automation builder with delays, branches, A/B tests and webhook steps, MJML and Liquid templates, a transactional API, and cookieless web analytics. It needs PostgreSQL 17 or newer, and the shipped `compose.yaml` brings PostgreSQL 18. It connects to SES, Mailgun, Postmark, Mailjet, SparkPost, SendGrid or SMTP, and it released 80 times in 12 months.

The license is the catch. From v40.0, Notifuse is under the Business Source License 1.1. Production use is allowed, but eight "Licensed Features" need a paid key, including more than three workspaces, SSO, audit logs, white-labelling and provisioning an SES tenant. Each version converts to AGPL-3.0 four years after release, and v39 and earlier stay AGPL. So it's source-available today, not open source in the OSI sense, and it has 6 contributors.

## Plunk

[Plunk](https://github.com/useplunk/plunk) combines transactional email, campaigns, segments and workflow automation, and can act as an SMTP relay for other tools. Its [self-hosting docs](https://docs.useplunk.com/self-hosting/introduction) list Docker, an AWS SES account for sending, and a domain with subdomains for each service. It's AGPL-3.0 with 20 releases in the past year. It fits a SaaS product that wants Resend-style API sending plus some marketing on top, and less so a pure newsletter.

## Dittofeed

[Dittofeed](https://github.com/dittofeed/dittofeed) is a customer engagement platform: you feed it user events, build segments, and run journeys or one-off broadcasts across email, SMS and push. Templates are HTML/MJML or a low-code editor. The [Docker Compose docs](https://docs.dittofeed.com/deployment/self-hosted/docker-compose) say it depends on PostgreSQL and ClickHouse, with Kafka optional, and the lite compose file also runs Temporal. That's a heavier stack than listmonk or Keila. Activity has slowed: no commits since 12 October 2026 and no stable release since v0.23.0 in December 2025.

## SendPortal

[SendPortal](https://github.com/mettle/sendportal) is a Laravel app (MIT) for newsletters and campaigns. v4 needs PHP 8.3+ and MySQL 5.7+ or PostgreSQL 10+, and you install it with Composer or drop the core package into an existing Laravel app. It sends through SES, Postmark, SendGrid, Mailgun, Mailjet, Postal or SMTP. It's a good fit if your team already lives in Laravel. Development is slow (2 releases in 12 months, 13 contributors).

## Mailtrain

[Mailtrain](https://github.com/Mailtrain-org/mailtrain) v2 has segmentation, MJML templates, and triggered and RSS campaigns, built on Node.js with MySQL 8 or MariaDB 10. Its README recommends 2 vCPU and 4 GB of RAM. The last stable release is from June 2021, but v3.0.0-rc.2 shipped on 25 November 2026 with Node 24 Docker images and SES sending moved to the SES v2 API. Existing users should test the RC on a backup. New users have better options until v3 is final.

## BillionMail

BillionMail bundles a full mail server (Postfix, Dovecot, rspamd) with a campaign tool, PostgreSQL, Redis and Roundcube webmail in seven containers. Its own docs list a minimum of 1 CPU core, 1 GB of RAM and 20 GB of disk, and you need port 25 open. The appeal is one install for both sending and campaigns, with DKIM generated for you. I covered the full setup in my [BillionMail self-hosting guide](/posts/self-host-billionmail-bulk-email-guide/).

The worry is activity. The repo moved to the `Billionmail` organisation, the last commit was on 11 June 2026, the last release (v4.9) on 11 December 2025, and it has 239 open issues. It still works, but I would not start a new list on it without watching whether commits resume.

## Ghost

[Ghost](https://github.com/TryGhost/Ghost) is a blog and membership platform that also sends each post as a newsletter, with paid subscriptions if you want them. It's by far the most active repo here (95 releases in 12 months). For self-hosting, its [config docs](https://docs.ghost.org/config/) say Mailgun "is required for bulk mail", so you can't point newsletters at SES or your own SMTP server. The [Ubuntu install guide](https://docs.ghost.org/install/ubuntu) asks for Ubuntu 22.04, 24.04 or 26.04, MySQL 8.0 or 8.4, and at least 1 GB of memory.

## Mailman 3

[Mailman 3](https://docs.mailman3.org/) is for discussion lists where members reply to the list, not one-way marketing. It's three parts: Mailman Core, the Postorius web UI and the HyperKitty archive. It supports Python 3.9 to 3.13 and needs a local MTA such as Postfix or Exim plus PostgreSQL or MySQL. The last release, 3.3.10, came out in October 2024, though commits continue (the latest on 3 December 2026). If you want "mailing list software" in the old sense, this is still the standard.

## Postal (the sending backend)

[Postal](https://github.com/postalserver/postal) is not a campaign tool. Its README pitches it as an open source Sendgrid, Mailgun or Postmark that you run on your own servers (MIT license), and you can point listmonk, SendPortal or Keila at it over SMTP instead of paying a provider. Its [prerequisites](https://docs.postalserver.io/getting-started/prerequisites) are 4 GB of RAM, 2 CPU cores, 25 GB of disk, MariaDB 10.6+ and a dedicated server. The same page warns that the IP your host gives you may already be on blocklists. If you go this way, the port 25 and DNS work is the same as for a mailbox server, and my [docker-mailserver guide](/posts/docker-mailserver-self-hosted-mail-server/) covers SPF, DKIM and DMARC.

## What it costs to send

The software is free. Delivery is not, unless you run your own MTA on a clean IP. Here's what four common relays charge, read from their official pricing pages on 3 December 2026 (Brevo on 4 December, in USD, monthly billing).

| Provider | Free allowance | 10,000 emails/month | 100,000 emails/month | Notes |
|---|---|---|---|---|
| [Amazon SES](https://aws.amazon.com/ses/pricing/) | Free Tier credits (up to $200) for new AWS accounts | $1.00 | $10.00 | $0.10 per 1,000, plus $0.12/GB of attachments. Dedicated IP $24.95/month |
| [Mailgun](https://www.mailgun.com/pricing/) | 100 emails/day | $15 (Basic) | $90 (Scale) | Overage from $1.80 (Basic) to $1.10 (Scale) per 1,000 |
| [Postmark](https://postmarkapp.com/pricing) | 100 emails/month | $15 (Basic) | $115 (125,000 tier, Basic) | Marketing mail must go in a separate message stream |
| [Brevo](https://www.brevo.com/pricing/) | 300 emails/day | $17 (Starter, 1,500 contacts) | $82 (Starter, 500,000 contacts) | Volume covers campaigns and transactional |

At newsletter volumes SES is roughly 8 to 15 times cheaper than the others. The trade-off is that SES starts every account in a [sandbox](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html) that can only send to verified addresses, and you wire up bounce and complaint handling yourself, for example through [Amazon SNS notifications](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity-using-notifications.html). Mailgun matters if you run Ghost, since that's your only bulk option. Self-hosted Postal or BillionMail costs a VPS (around 4 GB of RAM for Postal) plus your time warming up the IP.

## Gmail, Yahoo and one-click unsubscribe

Any of these tools can get you blocked if the mail isn't set up properly. Since 1 February 2024, Google's [email sender guidelines](https://support.google.com/a/answer/81126) require anyone sending more than 5,000 messages a day to Gmail to have SPF and DKIM, a DMARC record (`p=none` is enough), a From domain aligned with SPF or DKIM, one-click unsubscribe plus a visible unsubscribe link in marketing mail, and a spam rate below 0.30% in Postmaster Tools, with 0.10% as the target. [Yahoo's sender requirements](https://senders.yahooinc.com/best-practices/) match on authentication, add that unsubscribes must be honoured within 2 days, and keep complaints below 0.3%.

One-click unsubscribe is defined in [RFC 8058](https://datatracker.ietf.org/doc/html/rfc8058) (January 2017). The message carries two headers:

```text
List-Unsubscribe: <https://example.com/unsubscribe/opaquepart>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

The mailbox provider then sends an HTTPS POST with the body `List-Unsubscribe=One-Click`, and that request alone has to unsubscribe the person, with no login or confirmation page in between. The RFC also requires a valid DKIM signature that covers both headers. If your campaign tool adds the headers but your relay signs DKIM without including them, receivers may not show the unsubscribe button. Send a test campaign to a Gmail address and check "Show original" before your first real send.

## How to choose

Start from what you send, not from the star count.

1. **A newsletter or announcement list.** listmonk if you're comfortable with SQL segments, Keila if you want a friendlier editor and forms. Both work well with SES.
2. **Marketing automation** with scoring, forms, landing pages and multi-step campaigns. Mautic, and budget time for cron jobs and upgrades.
3. **Emails triggered by what users do in your app.** Plunk if you're fine with SES, Dittofeed if you need SMS and push too. Notifuse does both newsletters and journeys well if the BSL terms suit you.
4. **Only PHP hosting.** phpList, or SendPortal if you already run Laravel.
5. **A blog that sends posts by email.** Ghost, with Mailgun.
6. **A discussion list.** Mailman 3.
7. **You want to own delivery too.** Pair a campaign tool with Postal, or use BillionMail if its activity picks up. Check that your host allows outbound port 25 first.

More tools for finding, verifying and sending email are collected on the [open-source email outreach hub](/email-outreach/).

## FAQ

### What is the best open source email marketing software?

For most people, listmonk: AGPL-3.0, 24,553 GitHub stars, one Go binary plus PostgreSQL, with double opt-in, SQL segments and analytics. Mautic is the better pick when you need marketing automation and lead scoring.

### Is there a free open source email marketing platform with automation?

Yes. Mautic (GPL-3.0) has a visual campaign builder, and Plunk (AGPL-3.0) and Dittofeed (MIT) have workflow and journey builders. Notifuse has strong automations too, but its versions from v40 are under the Business Source License.

### What is the best free mailing list software?

For one-way newsletters, listmonk or Keila. For discussion lists where members reply to everyone, Mailman 3. On PHP shared hosting, phpList.

### Is there free, open source newsletter software I can self-host with Docker?

listmonk, Keila, Notifuse, Plunk, Dittofeed, phpList, Mautic and BillionMail all have official Docker images or Compose files. Ghost has a newer Docker Compose method, though its Ubuntu guide still uses Ghost-CLI.

### Can open-source email marketing software send email by itself?

Mostly no. listmonk, Keila, phpList, Mautic, SendPortal and the rest hand mail to an SMTP server or provider such as Amazon SES. BillionMail and Postal include their own mail server, which needs port 25 and a clean IP.

### How much does it cost to send 100,000 emails a month?

About $10 through Amazon SES at $0.10 per 1,000, against $82 on Brevo Starter, $90 on Mailgun Scale and $115 on Postmark's 125,000 tier, per their pricing pages on 3 and 4 December 2026.

## How I collected this data

Mautic's latest release and the listmonk security note were updated on 23 December 2026. The other GitHub figures come from the GitHub REST API via `gh` on 3 December 2026 (18:14 to 18:16 UTC): repo stats, open issues from the search API with pull requests excluded, the latest commit on each default branch, non-draft releases since 3 December 2025, the latest non-prerelease, and contributors with `anon=1`. Mailman's row comes from the GitLab API and PyPI the same day. Licenses marked "NOASSERTION" by GitHub were read from each repo's LICENSE file. Requirements and features come from each project's README and official docs, linked above. Prices come from the providers' pricing pages on 3 and 4 December 2026, and Brevo's tier prices were read from the plan slider on its page. I didn't install or benchmark the tools for this post. Stars and prices change, so treat the tables as a snapshot.
