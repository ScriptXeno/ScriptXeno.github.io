---
title: "listmonk vs Mautic vs phpList: Which to Self-Host, and What to Patch First"
seo_title: "listmonk vs Mautic vs phpList: Which to Self-Host"
description: "listmonk for newsletters, Mautic for automation, phpList for PHP hosting. Compared from source code, docs and CVE records: bounces, rate limits, roles, fixes."
author: oceanofanything
date: 2027-02-04 09:00:00 +0530
categories: [Self-Hosting, Email Marketing]
tags: [bulk email, self-hosted email, self-hosted, open-source]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-04-listmonk-vs-mautic-vs-phplist-images@main/2027-02-04-listmonk-vs-mautic-vs-phplist.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-04-listmonk-vs-mautic-vs-phplist-images@main/thumb-800w.webp
  alt: "Three seed packets: a radish for listmonk, a climbing pea for Mautic and a pumpkin for phpList"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: email-outreach
---
**Choose listmonk for newsletters, Mautic for automation, and phpList if PHP hosting is all you have.** For most people sending a newsletter, that means listmonk: one program, one PostgreSQL database, no cron jobs to set up, and a transactional API included.

There's one catch, and none of the eight comparison pages we read mentions it (most were written before it came up). When we checked on 22 December 2026, listmonk's stable release (v6.2.0) was affected by six published CVEs whose fixes had only shipped in the v7 beta. Read [the security section](#security-what-to-patch-first) before you put it online.

**How we compared them:** we read each project's source code, docs, release pages and security records on 22 December 2026. We have not installed the three side by side, so there are no speed, memory or deliverability results here.

If you want a wider list, start with our guide to [free bulk email sender software](/posts/best-bulk-email-sender-free/), which has the official download links. For Keila, Notifuse, Plunk and others, plus what sending costs, see [13 open-source email marketing tools compared](/posts/open-source-email-marketing-software/).

## listmonk vs Mautic vs phpList at a glance

| | listmonk | Mautic | phpList |
|---|---|---|---|
| Best for | Newsletters, large lists | Multi-step automation | Newsletters on PHP hosting |
| Version checked | v6.2.0 (26 Jun 2026); v7 in beta | 7.3.0 (10 Dec 2026) | 3.7.0 |
| Licence | AGPL-3.0 | GPL-3.0 | AGPL-3.0 |
| Needs | One Go binary, PostgreSQL 12+ | PHP 8.2 to 8.5, MySQL 8.4+ or MariaDB 10.11+ | PHP 8.1+, MySQL or MariaDB |
| Background jobs | Runs inside the app | At least three cron jobs | Cron, or an open browser tab |
| Sending limits | Per second, plus a cap per time window | Batch sizes on cron commands | Per batch, per message, per recipient domain |
| Segments | SQL conditions on subscriber data | Filter builder, updated by cron | Bundled Segment plugin |
| Automation | None | Visual campaign builder | Timed autoresponder, by plugin |
| Bounces | POP3 mailbox or provider webhooks | IMAP mailbox, or webhooks through a plugin | POP3 or local mbox file, regex rules |
| Transactional email | Yes, `/api/tx` | Yes, send an email to a contact by API | No send endpoint in its API docs |
| Templates | Visual builder, HTML, Go templates | Email builder, themes | HTML templates, CKEditor |
| Import | CSV, or zipped CSV | CSV, in the browser or by cron | CSV and Excel |
| Team access | Roles, plus per-list permissions | Roles by feature | Four permission checkboxes per admin |

All three set the `List-Unsubscribe` and `List-Unsubscribe-Post` headers that Gmail's one-click unsubscribe rule needs. We confirmed that in each project's source code. Your relay still has to sign them with DKIM.

## Security: what to patch first

A long list of advisories isn't proof of a worse tool. It often means people are looking. What matters is whether you can install the fix today.

### listmonk: the fixes are in the beta

These six CVEs were published between 13 November and 11 December 2026, and all of them list v6.2.0 as affected:

- **[CVE-2026-128333](https://nvd.nist.gov/vuln/detail/CVE-2026-128333):** resetting a password logs you in without the two-factor code. Someone who can read an admin's reset email gets past 2FA. We read the v6.2.0 source, and the reset function does create a session with no 2FA check.
- **[CVE-2026-128332](https://nvd.nist.gov/vuln/detail/CVE-2026-128332):** an attacker who already has a password can keep guessing 2FA codes, because the attempt counter resets at each login.
- **[CVE-2026-137575](https://nvd.nist.gov/vuln/detail/CVE-2026-137575):** a user limited to one list can overwrite other subscribers through CSV import.
- **[CVE-2026-138261](https://nvd.nist.gov/vuln/detail/CVE-2026-138261):** drafts and scheduled campaigns marked for the public archive can be read before they're sent.
- **[CVE-2026-128334](https://nvd.nist.gov/vuln/detail/CVE-2026-128334):** forged Azure bounce events are accepted if you haven't set a shared secret.
- **[CVE-2026-150444](https://nvd.nist.gov/vuln/detail/CVE-2026-150444):** a crafted login link can redirect you to another site.

The two 2FA bugs score 9.1 under CVSS 4.0 and 7.4 under CVSS 3.1. Neither works without a password or access to a reset email.

First, check the [releases page](https://github.com/knadh/listmonk/releases). If a stable v7 or a patched v6 is out, install that. If not, our advice from reading the code is:

1. Put `/admin` and `/api` behind a VPN or an IP allowlist. The login, 2FA and reset pages all sit under `/admin`. listmonk's docs [list the few routes](https://listmonk.app/docs/configuration/#http-routes) that must stay public. If your own app calls the API, allow its address.
2. Give import rights only to people you'd trust with every list.
3. Don't mark a campaign for the archive until it has been sent.
4. If you use Azure, set the shared secret.

Watch which file you download, too. On the day we checked, GitHub's "latest" link for listmonk opened v7.0.0-beta.3, while the `latest` Docker tag was still v6.2.0. The project asks for bug reports on the beta and tells you to back up before upgrading.

### Mautic: many advisories, fixed releases available

Mautic published 17 advisories in the 12 months to 22 December 2026, three of them critical. One was [remote code execution through campaign import](https://github.com/mautic/mautic/security/advisories/GHSA-mxjf-pghx-h299), fixed in 7.2.2. All 17 are fixed in current releases, so the job is to keep up.

Pick the right branch. Mautic's [release table](https://mautic.org/mautic-releases/) shows free security support for Mautic 5 and 6 ending in June and September 2026. It lists 7.3 as the long-term version, with security fixes until 31 December 2027. The official Docker image was still on 7.2.4 when we looked, with no 7.3 tag.

### phpList: use 3.7.0, and pin the Docker tag

phpList had three CVEs in 2026, all cross-site request forgery: a page you visit while logged in could delete [admins](https://nvd.nist.gov/vuln/detail/CVE-2026-73482), [bounce rules](https://nvd.nist.gov/vuln/detail/CVE-2026-73481) or [subscribers](https://nvd.nist.gov/vuln/detail/CVE-2026-92806). Version 3.7.0 has the fixes. phpList's own GitHub security tab lists none of them, so watch the CVE database instead.

If you use Docker, ask for `phplist/phplist:3.7.0` by name. The `latest` tag was last updated on 24 October 2026, five weeks before the 3.7.0 image was pushed.

## Bounces: the difference that bites later

Keep mailing dead addresses and your sender reputation drops, so check this against your relay before you choose.

**listmonk** accepts bounce webhooks from Amazon SES, SendGrid, Postmark, Azure, Forward Email and Lettermint, or reads a POP3 mailbox. You choose how many bounces it takes before an address is blocklisted. In v7, SES webhooks stop working until you list your allowed SNS topics, so plan for that when you upgrade.

**Mautic** has a trap here. Its docs say mailbox monitoring [won't work with Amazon SES](https://docs.mautic.org/en/7.3/channels/emails.html), because SES replaces the return address. They also say the standard Symfony mail transports don't process bounce callbacks and send one email per request. So Mautic with SES needs a dedicated transport plugin. Several exist on Packagist, and [etailors/mautic-amazon-ses](https://packagist.org/packages/etailors/mautic-amazon-ses) declares support for Mautic 7. We haven't tested it.

**phpList** reads a POP3 mailbox or an mbox file, then applies your own regex rules. By default it stops mailing someone after five bounces in a row.

## Automation: how far each one goes

**listmonk has none.** Asked for drip campaigns, its maintainer replied in August 2025: ["This isn't possible in listmonk."](https://github.com/knadh/listmonk/issues/2759) You can trigger single emails from your own code through the API, but the timing logic is yours to write.

**phpList can do a simple welcome series.** The separate [Autoresponder plugin](https://github.com/bramley/phplist-plugin-autoresponder) sends a campaign a set time after someone joins a list. There's no branching on opens or clicks.

**Mautic does the full job:** branching campaigns, lead scoring, forms and landing pages. The price is upkeep. Segments, campaign membership and campaign actions each depend on their own [cron job](https://docs.mautic.org/en/7.3/configuration/cron_jobs.html), and Mautic recommends staggering them. If campaigns stop moving, check cron first.

## Sending speed and limits

Your relay sets a limit, and the tool has to stay under it.

- **listmonk** multiplies workers by messages per second. Ten workers at ten messages each can push 100 a second. A sliding window adds a cap such as 10,000 an hour.
- **phpList** has the finest control: a batch size per period, a delay between messages, and a separate limit for each recipient domain. All of them are off by default.
- **Mautic** limits how many contacts each cron run handles. We found no messages-per-second setting in its docs.

One phpList default catches people out. A new install is in test mode and sends nothing until you change this line in `config.php`:

```php
define('TEST', 1);   // set to 0 to send real mail
```
{: .nolineno }

## Choose listmonk if

- You send newsletters or announcements and don't need drip sequences.
- You can run a binary or Docker, and simple SQL conditions don't scare you.
- You want campaigns and transactional email in one place.
- You can keep the admin area off the public internet until the fixes reach a stable release.

## Choose Mautic if

- Emails must react to what people do: visits, clicks, forms, scores.
- Someone on your team will own cron, updates and the mail transport.
- You have a proper server. Mautic says it [should not be installed on shared hosting](https://www.mautic.org/download/requirements).

## Choose phpList if

- You have PHP and MySQL hosting and can't run Docker or PostgreSQL.
- You need per-domain throttling or custom bounce rules.
- A plain admin screen and basic permissions are enough.

Check your host's PHP version first. phpList's [requirements page](https://resources.phplist.com/system/start) says 8.1 or later in one place and 7.0 in another. The 3.7.0 code settles it for the API, which refuses to run below 8.1.

## Claims that are wrong or out of date

We saw all three on [one comparison](https://dev.to/selfhostingsh/newsletters-507g) that ranks for this search:

- **listmonk's user roles are admin-only.** It has had custom roles since v4.0.0, including per-list permissions.
- **phpList has no official Docker image.** It does, and the Dockerfile is in its own repository.
- **listmonk reads bounces over IMAP.** Its docs cover POP3 and webhooks only.

## FAQ

### Is listmonk better than Mautic?

For newsletters, yes, because there's far less to run. For automation, no: listmonk doesn't have any.

### Is phpList still maintained?

Yes. Version 3.7.0 reached its download page in August 2026 and GitHub on 30 November, and its repository had commits in December.

### Can I use Amazon SES with all three?

Yes. phpList has built-in SES support, listmonk uses SES over SMTP and takes its bounce webhooks, and Mautic needs a plugin for SES bounces.

### Do any of them send email without a relay?

Not reliably. Each hands mail to an SMTP server, a provider or the server's own mail agent. To run that part yourself, see our [self-hosted email server comparison](/posts/best-self-hosted-email-server/).

### Can I move between them later?

You can move subscribers as CSV. Expect to rebuild templates, segments and automations. Carry over your unsubscribed and blocklisted addresses first, so you don't email people who opted out.

### What if none of the three fits?

Our [free bulk email sender guide](/posts/best-bulk-email-sender-free/) also covers all-in-one mail servers and smaller PHP and Python senders.
