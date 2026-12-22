---
title: "Best Open-Source Bulk Email Senders on GitHub (Free, Self-Hosted)"
seo_title: "Free Bulk Email Sender Software: Best Open-Source Tools (2026)"
description: "Free, open-source bulk email software you host yourself. In PHP: phpList and Mautic. Also listmonk, BillionMail and Keila: stars, licenses, setup effort."
author: oceanofanything
date: 2025-11-30
categories: [Technology, news, Email Marketing]
tags: [bulk email, self-hosted email, github, self-hosted]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-11-30-best-bulk-email-sender-free-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-11-30-best-bulk-email-sender-free-images@main/cover-v2-800w.webp
  alt: "Mail pigeonholes with stacks sized by GitHub stars for listmonk, BillionMail, Mautic, Keila and phpList"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==

hub: email-outreach
last_modified_at: 2026-12-23 12:00:00 +0530
---
## Why open-source bulk email tools make sense

The best free bulk email senders are usually open-source software you install yourself, not a rebranded SaaS free plan. That distinction matters: services like Mailchimp or Brevo let you send for free only up to a certain list size or monthly volume, then bill you once you cross it. Every tool in this guide is different. You run it on your own server, and the only ceiling on how much you can send is your own infrastructure and your email provider's sending rules, not a pricing tier.

## Which one should you pick?

The short answer, as of December 2026:

* **Newsletters and mailing lists, sent fast from a small server:** [listmonk](https://github.com/knadh/listmonk). It's one Go binary plus PostgreSQL, has the largest following of any tool here (about 24,550 GitHub stars), and sends through whatever SMTP relay you give it.
* **You want bulk email software written in PHP:** [phpList](https://github.com/phpList/phplist3) for newsletters on ordinary PHP and MySQL hosting, or [Mautic](https://github.com/mautic/mautic) if you also need automation. Both are free and open source. Sendy is PHP too, but it's paid (a $69 one-time license) and sends through Amazon SES. To send from your own PHP code instead, use a library such as [PHPMailer](https://github.com/PHPMailer/PHPMailer).
* **Marketing automation, not just newsletters** (segments, drip campaigns, lead scoring): [Mautic](https://github.com/mautic/mautic). For a side-by-side of the full marketing suites, see our [open-source email marketing software comparison](/posts/open-source-email-marketing-software/).
* **You want the mail server and the campaign tool in one stack:** BillionMail. Our [BillionMail self-hosting guide](/posts/self-host-billionmail-bulk-email-guide/) walks through the install, DNS records and domain warm-up.
* **A one-off send to a small list:** one of the small Laravel or Flask projects covered below.

If you'd rather run your own mail server and keep the sending tool separate, [docker-mailserver](/posts/docker-mailserver-self-hosted-mail-server/) paired with listmonk or phpList is a common setup. This guide is part of our [open-source email outreach hub](/email-outreach/), which collects the related posts on finding, verifying and sending email.

## Why self-hosting pays off

Running the sender yourself comes with real advantages:

* You own the data. Subscriber lists, campaign history, and analytics stay on your server, not a vendor's.
* No subscription bill. Once it's installed, sending capacity is bounded by your hosting, not a plan you're paying for.
* You can change how it works. The code is open, so you can extend or integrate it into an existing workflow instead of working around a closed API.
* It's a better fit for privacy rules like GDPR, since subscriber data isn't routed through a third party by default.

## Open-source bulk email software (PHP and self-hosted)

This table covers the main self-hosted options, including the PHP ones people usually compare them against. Sendy and MailWizz are paid and not open source, but they are self-hosted PHP apps and come up in almost every comparison, so they're included for reference. GitHub stars, licenses, releases and commit dates come from the GitHub API on December 3, 2026; prices come from each vendor's site on November 30, 2026.

| Tool | Language / stack | License | GitHub stars (Dec 3, 2026) | Self-host effort | Best for |
|---|---|---|---|---|---|
| [listmonk](https://github.com/knadh/listmonk) | Go single binary, PostgreSQL | AGPL-3.0 | 24,553 | Low. One binary or Docker image plus Postgres; bring your own SMTP relay | Fast newsletters and transactional mail at high volume |
| [BillionMail](https://github.com/Billionmail/BillionMail) | Go backend with Postfix, Dovecot, rspamd, Roundcube (Docker Compose) | AGPL-3.0 | 16,521 | High. You run a full mail server: port 25, PTR, SPF, DKIM, DMARC, warm-up | Mail server and campaigns in a single stack |
| [Mautic](https://github.com/mautic/mautic) | PHP (Symfony), MySQL/MariaDB | GPL-3.0 | 11,162 | Medium to high. Cron jobs, a heavier database, more moving parts | Marketing automation: segments, drip campaigns, lead scoring |
| [Keila](https://github.com/pentacent/keila) | Elixir, PostgreSQL (Docker) | AGPL-3.0 | 2,275 | Low to medium. Official Docker image; sends via SMTP, Amazon SES, SendGrid, Mailgun or Postmark | A simple, Mailchimp-style newsletter tool |
| [phpList](https://github.com/phpList/phplist3) | PHP, MySQL | AGPL-3.0 | 883 | Low to medium. A classic LAMP install with a cron job for the queue and bounces | Recurring newsletters on ordinary PHP hosting |
| [Bulk-Email-Sender](https://github.com/arafat-web/Bulk-Email-Sender) | PHP 8.1+, Laravel 10, MySQL or PostgreSQL | MIT | 78 | Medium. A standard Laravel deploy plus a queue worker | Adding bulk sending to an existing Laravel app |
| [Sendy](https://sendy.co/) | PHP, MySQL/MariaDB, sends through Amazon SES | Commercial, $69 one-time | Not on GitHub | Low. Upload to PHP hosting and connect an SES account | Cheap high-volume sending if you're fine with SES |
| [MailWizz](https://www.mailwizz.com/) | PHP, MySQL | Commercial: regular or extended license, as a yearly subscription or one-time lifetime | Not on GitHub | Medium. PHP app with cron jobs; you add delivery servers | Running email marketing for clients (the extended license allows reselling it as a service) |

A few notes on reading this:

* **Stars measure attention, not quality.** phpList has fewer stars than Keila but has been in production use for far longer. BillionMail has many stars, but the last commit to its default branch (`dev`) was on June 11, 2026, and its last tagged release ([v4.9](https://github.com/Billionmail/BillionMail/releases/tag/v4.9)) came out on December 11, 2025. The repository has also moved from the aaPanel organization to its own `Billionmail` organization on GitHub.
* **listmonk v7.0 is in beta.** [v7.0.0-beta.3](https://github.com/knadh/listmonk/releases/tag/v7.0.0-beta.3) shipped on November 28, 2026; v6.2.0 (June 26, 2026) was still the latest stable release on December 23, 2026.
* **listmonk v6.2.0 has open security holes.** Six CVEs published between November 13 and December 11, 2026 affect it, and the fixes had only reached the v7 beta when we checked on December 23. Two of them weaken two-factor login ([CVE-2026-128332](https://nvd.nist.gov/vuln/detail/CVE-2026-128332), [CVE-2026-128333](https://nvd.nist.gov/vuln/detail/CVE-2026-128333)). Until a fixed stable release is out, keep `/admin` and `/api` behind a VPN or an IP allowlist.
* **Latest releases:** Mautic [7.3.0](https://github.com/mautic/mautic/releases/tag/7.3.0) (December 10, 2026), Keila [0.40.2](https://github.com/pentacent/keila/releases/tag/0.40.2) (November 4, 2026), phpList [v3.7.0](https://github.com/phpList/phplist3/releases/tag/v3.7.0) (on GitHub since November 30, 2026) and Bulk-Email-Sender [v2.2.0](https://github.com/arafat-web/Bulk-Email-Sender/releases/tag/v2.2.0) (August 24, 2026). These four and listmonk all had commits in the two weeks before December 3, 2026. BillionMail and web-bulk-email-sender (last commit April 12, 2025) did not.
* **AGPL vs GPL vs MIT** matters only if you offer a modified version to other people as a service. AGPL then requires you to publish your changes; MIT does not.
* **Mailtrain** (Node.js, GPL-3.0, about 5,750 stars) still appears in older lists. Its last stable release is still the one from June 2021, so we left it out of the table. It isn't dead, though: a v3 release candidate, [v3.0.0-rc.2](https://github.com/Mailtrain-org/mailtrain/releases/tag/v3.0.0-rc.2), came out on November 25, 2026, so it's worth another look once v3 ships as a stable release.
* **Sendy's price** was shown as $69 with a limited-time discount to $55 when checked. MailWizz doesn't show a fixed price in its page source, so check [its pricing page](https://www.mailwizz.com/pricing/) before buying.

None of these tools delivers mail well on its own. They all depend on correct DNS (SPF, DKIM, DMARC) and either your own mail server or a relay. If you want to run the server too, see [docker-mailserver](/posts/docker-mailserver-self-hosted-mail-server/) or the [BillionMail setup guide](/posts/self-host-billionmail-bulk-email-guide/), and compare all the options in our roundup of the [best self-hosted email servers](/posts/best-self-hosted-email-server/).

## Bulk email sender software: free download links

Every tool here is a free download from its own project, so there's no reason to get a "bulk email sender free download" from a file-sharing site. Those Windows installers are often cracked copies of paid tools or bundle adware, and they ask for your email passwords. Use the official sources below (checked December 8, 2026):

| Tool | Official download | Windows | Linux / macOS | Docker image |
|---|---|---|---|---|
| listmonk | [GitHub releases](https://github.com/knadh/listmonk/releases) | Yes, v6.2.0 ships `windows_amd64` and `windows_arm64` builds | Yes, Linux, macOS and FreeBSD builds | `listmonk/listmonk` (8.7M pulls) |
| phpList | [phplist.org download page](https://www.phplist.org/download-phplist/) | Runs on any PHP and MySQL host, including XAMPP on Windows | Yes | `phplist/phplist` |
| Mautic | [mautic.org/download](https://mautic.org/download/) | Via a PHP host or Docker | Yes | `mautic/mautic` (17.9M pulls) |
| Keila | [GitHub](https://github.com/pentacent/keila) | Via Docker | Via Docker | `pentacent/keila` |
| BillionMail | [GitHub](https://github.com/Billionmail/BillionMail) | No, it needs a Linux server | Linux server only | Docker Compose stack |

Pull counts are from Docker Hub on December 8, 2026.

Two things to know before you download anything and press send from your own PC:

* **Desktop senders still go through someone's SMTP server.** If that's a Gmail account, Google blocks sending once you pass 500 emails in a day or 500 recipients in one message, for 1 to 24 hours ([Gmail sending limits](https://support.google.com/mail/answer/22839)). For real volume, point the tool at a relay such as Amazon SES or your own mail server.
* **A home IP address is a poor sending address.** Most residential IP ranges are on blocklists, so run the sender on a server (a small VPS is enough for listmonk) and send through a relay with proper SPF, DKIM and DMARC.

### Cracked "full version" bulk mailers

Searches for a bulk mail sender "crack" or "full version free download" lead to repackaged copies of paid Windows senders. Skip them:

* **They ask for your sending credentials.** A bulk sender needs your SMTP login or email password to work, so a tampered copy is in the right place to pass those on. A stolen SMTP account gets used for spam and then blocked, along with your domain's reputation.
* **The installer is the payload.** Cracked tools are a common way to deliver adware and password stealers, and antivirus warnings on them are often real.
* **You don't need one.** The open-source tools on this page are already the full version: no trial limit, no feature lock and no licence key. listmonk, phpList, Mautic and Keila are free to run at any volume; your only cost is the server and the relay.

## Top open-source bulk email senders

Below are five open-source projects we looked at in more detail, first checked in September 2026, roughly in order of how much sending volume they're built for: from established, high-volume systems down to small, single-purpose senders.

### phpList

phpList is one of the oldest tools in this space, now on version 3. As of December 3, 2026 it has 883 GitHub stars and 288 forks, its latest release is [v3.7.0](https://github.com/phpList/phplist3/releases/tag/v3.7.0) (published November 30, 2026), and it's licensed under AGPLv3. phpList has long advertised translation into around 20 languages, though its current Weblate localization project shows broader coverage today (roughly 54). phpList's own materials cite a figure of more than 25 billion campaign emails sent across 95 countries, but that number is dated to 2018 in the same materials, not a current count, so treat it as a sign of long-term scale rather than an up-to-date usage statistic.

The feature set covers a web UI plus a command-line interface, load balancing and throttling across campaigns, scheduled sends, CSV/Excel import and export, custom HTML templates, attachments, and bounce processing. If you'd rather not self-host, phpList also sells a hosted version at phplist.com.

Best for: organizations that want a proven, actively maintained tool for recurring newsletters rather than a newer, less-tested project.

### BillionMail

BillionMail is newer and has drawn far more GitHub attention: about 16,500 stars and 1,840 forks as of December 3, 2026, though its default branch has had no commits since June 11, 2026. It's a full mail server (Postfix and Dovecot underneath) bundled with a campaign-management layer, webmail through RoundCube, and spam filtering via rspamd, all under AGPLv3, with a Docker Compose install the project says takes about eight minutes.

One thing worth correcting here: the name implies unlimited sending, but there's no such thing as unlimited email delivery in practice. Actual throughput is set by your server, your SMTP relay's rate limits, and your sender reputation, not by the software. What BillionMail actually gives you is a mail server plus a marketing layer with no artificial send cap built in, which is a narrower claim than "send a billion emails."

Best for: teams that want the mail server and the marketing tool in a single self-hosted stack, and are comfortable managing DNS, DKIM/SPF, and IP reputation themselves. If that's you, our [step-by-step BillionMail guide](/posts/self-host-billionmail-bulk-email-guide/) covers the install, the six DNS records it asks for, and how to warm up a new sending domain.

### Bulk-Email-Sender (Laravel)

This is a Laravel application built specifically for bulk sending: contact management with tags, CSV/Excel import and export, multi-SMTP account support, scheduled sends, real-time delivery-status tracking, and background queue processing so large sends don't block the UI. It runs on Laravel 10 and PHP 8.1+, with a MySQL or PostgreSQL backend, and ships under the MIT license, which means fewer restrictions on reuse than the AGPLv3 projects above.

Best for: teams already running a PHP/Laravel stack who want to bolt bulk sending onto an existing app rather than stand up a separate mail server.

### web-bulk-email-sender (Flask)

The smallest project here: a Flask app with a web UI for sending personalized bulk or one-off emails, built around CSV recipient lists, HTML/Markdown/plain-text templates via a Quill.js editor, file attachments, and Python's own smtplib for delivery. It's MIT-licensed, with under a dozen GitHub stars, which is worth being upfront about. It's a small side project, not battle-tested infrastructure, and there's no mail server bundled in. You bring your own SMTP account.

Best for: a one-off campaign or a small list where standing up phpList or BillionMail would be overkill.

### listmonk

listmonk is a self-hosted newsletter and transactional-email system written in Go with a Vue front end, distributed as a single binary for Linux, macOS, Windows, and BSD. It's AGPLv3-licensed, and the project has documented running lists with millions of subscribers and sending over 7 million emails while staying lightweight on resources, using message queues and configurable rate limiting to manage large sends safely. It also has SQL-based list segmentation and a full HTTP API. It can send SMS or WhatsApp messages too, but only through a [separate gateway you connect as a "messenger"](https://listmonk.app/docs/messengers/). The latest stable release is v6.2.0, with v7.0 in beta; read the security note above before you put it online.

Best for: anyone who needs both newsletters and transactional email, like signup confirmations or alerts, from one system, and doesn't mind that it's a single Go binary rather than a PHP app.

## Truly free vs. free-tier-limited: is each tool actually free?

Yes, for the software itself. All five projects here are free to download and run, and none of them cap how many emails you can send in the code. The one thing worth knowing before you pick one: phpList also sells a separate hosted product that works like a normal SaaS free tier, gates and all. That's a different product from the free self-hosted software, and the distinction matters enough to walk through directly.

Checked against each project's own repository and site in September 2026:

| Tool | License | Self-hosted cost | Paid or hosted upsell | Sending cap in the software |
|---|---|---|---|---|
| phpList | AGPLv3 | Free | phpList Ltd. also runs a hosted SaaS at phplist.com. Its own free ("Forever Free") plan there withholds scheduling and repeat sending, message analytics, attachments, and multiple user accounts, and keeps "Powered by phpList" branding on outgoing mail, all features the self-hosted download includes for free | None |
| BillionMail | AGPLv3 | Free | None found in the project's repository or site | None. "Unlimited sending" is a marketing claim; real throughput depends on your server and SMTP relay, same as any tool on this list |
| Bulk-Email-Sender (Laravel) | MIT | Free | None found | None on sending. A 10,000-contact limit applies only to selecting "all filtered" contacts at once in the admin UI, not to how many emails go out |
| web-bulk-email-sender (Flask) | MIT | Free | None found | None |
| listmonk | AGPLv3 | Free | None from the project itself. Some third-party companies host listmonk for a fee, which is a hosting service, not a feature the project gates | None. Rate limiting is a setting you configure, not a ceiling the software imposes |

phpList needs the longer explanation, since it's the one most likely to confuse anyone comparing "free" options here. Self-host phpList (the phplist3 code on GitHub, AGPLv3) and its own README confirms attachments, scheduling, pause/resume/repeat sends, and real-time analytics are all included, with no restriction. phpList Ltd. separately runs phplist.com, a hosted version of similar software, and that hosted product's Forever Free plan does not include those same features: scheduling and repeat sending, detailed message analytics, attachments, and multiple user accounts are listed on phplist.com's own pricing page as paid-tier features, and the free hosted plan carries "Powered by phpList" branding that paid plans remove. The gate is real. It's just on phpList's commercial hosted product, not on the free software you'd actually install on your own server.

The other four don't have an equivalent. BillionMail, Bulk-Email-Sender, web-bulk-email-sender, and listmonk each ship as a single thing: the open-source project, with no companion commercial tier withholding a feature the free version also has.

A few more differences worth being exact about:

* Licensing matters if you'd ever run one of these as a service for other people. phpList, BillionMail, and listmonk are AGPLv3, which requires releasing your source changes if you offer a modified version over a network to other users. Bulk-Email-Sender and web-bulk-email-sender are MIT-licensed, with no such requirement.
* "Free" doesn't mean zero cost. You still need a server, a domain with correct DKIM, SPF, and DMARC records, and either your own SMTP relay or a transactional-email provider's API. None of that is included, and none of it is optional if you want mail landing in inboxes instead of spam folders.
* Community size differs sharply. BillionMail, phpList, and listmonk have far larger GitHub followings and commit histories than the other two. Bulk-Email-Sender and web-bulk-email-sender are smaller, less-tested projects, worth knowing if something breaks and you need to find a fix yourself rather than ask a maintainer.

## How to choose what's right for you

| Your need | Recommended tool(s) |
|---|---|
| Proven tool for newsletters, segmentation, recurring campaigns | phpList, listmonk |
| Full mail server plus marketing layer, high-volume self-hosting | BillionMail, listmonk |
| Small campaigns or a simple newsletter, minimal setup | web-bulk-email-sender, Bulk-Email-Sender |
| Already running a PHP/Laravel stack | Bulk-Email-Sender, phpList |
| Need newsletters and transactional email from the same system | listmonk, BillionMail |

## Best practices and what to watch out for

* SMTP and deliverability come first. None of this software matters if your DKIM, SPF, and DMARC records aren't set up correctly, or if your sending IP has no reputation. Self-hosted mail is unforgiving here in a way a SaaS provider usually hides from you.
* Handle opt-in and opt-out properly. Keep records of consent and honor unsubscribe requests immediately. This isn't optional under GDPR or CAN-SPAM.
* Be careful with scraped lists. If you're building a B2B prospect list from public websites, a crawler such as [MailGrab](/posts/mailgrab-the-ultimate-email-scraper/) can collect the addresses, and our [comparison of email scraper projects on GitHub](/posts/best-email-scraper-projects-github/) covers the alternatives. (MailGrab is built by the author of this blog.) Verify those addresses before you send, keep the volume low, and check the consent rules where your recipients live. Cold-mailing a scraped list from a new domain is the quickest way to wreck its reputation.
* Watch bounce and complaint rates. phpList and listmonk both handle bounce processing, and it's worth actually using it. Ignoring bounces is one of the fastest ways to tank sender reputation.
* Segment instead of blasting your whole list. Smaller, targeted sends get better engagement and fewer spam complaints than one send to everyone.
* Size your infrastructure to your volume. A few hundred subscribers will run fine on a small VPS. Tens of thousands need real attention to your mail server, queueing, and database.

## Conclusion

Between these five projects, most self-hosted bulk-email needs are covered: phpList for a mature, proven newsletter tool; BillionMail and listmonk for a full self-hosted stack at higher volume; and Bulk-Email-Sender or web-bulk-email-sender when you want something lighter, in PHP or Python respectively. If you need automation rather than plain newsletters, look at Mautic, and if you're on PHP hosting and don't mind paying once, Sendy is the simplest of the commercial options.

Marketing agencies managing multiple clients, in-house teams that don't want to keep paying for list size, and anyone who'd rather keep subscriber data off a third party's servers are the ones who get the most out of this approach. The trade-off is real too: you're taking on the server setup, the deliverability tuning, and the ongoing maintenance that a SaaS vendor would otherwise handle for you.

## References

* [phpList / phplist3](https://github.com/phpList/phplist3) (GitHub)
* [phpList pricing](https://www.phplist.com/pricing) (phplist.com hosted plan and feature comparison)
* [Billionmail/BillionMail](https://github.com/Billionmail/BillionMail) (GitHub)
* [arafat-web/Bulk-Email-Sender](https://github.com/arafat-web/Bulk-Email-Sender) (GitHub)
* [SupratimRK/web-bulk-email-sender](https://github.com/SupratimRK/web-bulk-email-sender) (GitHub)
* [listmonk](https://listmonk.app/) (project site) and [knadh/listmonk](https://github.com/knadh/listmonk) (GitHub)
* [mautic/mautic](https://github.com/mautic/mautic) (GitHub)
* [pentacent/keila](https://github.com/pentacent/keila) (GitHub)
* [Sendy](https://sendy.co/) (vendor site, one-time license pricing)
* [MailWizz license types](https://www.mailwizz.com/kb/what-license-do-i-need/) (regular vs extended)
