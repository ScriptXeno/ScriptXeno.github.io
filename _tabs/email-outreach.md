---
title: "Open-Source Email Outreach"
layout: page
permalink: /email-outreach/
author: oceanofanything
description: "Open-source tools to find, verify and send email at scale: bulk senders, email scrapers and self-hosted mail servers."
icon: fas fa-envelope
order: 2
toc: false
---

This hub covers the open-source side of email outreach: finding addresses with scrapers, sending at volume with self-hosted bulk senders, and running your own mail server. It is for developers and indie makers who would rather host the stack themselves than pay a SaaS per contact. The software in these guides is free to run, but the server, the domain, the DNS records and an SMTP relay are not, and none of them are optional if you want mail to reach inboxes.

## Start here

- [Best Open-Source Bulk Email Sender Tools](/posts/best-bulk-email-sender-free/): phpList, BillionMail, listmonk and two smaller projects compared, with each licence and whether the tool is actually free, checked against the repositories in September 2026.
- [How to Self-Host BillionMail](/posts/self-host-billionmail-bulk-email-guide/): the install commands, the SPF, DKIM and DMARC records you need, and a warmup plan for a new sending domain.
- [MailGrab: The Email Scraper](/posts/mailgrab-the-ultimate-email-scraper/): what the Python scraper does and how to install it on Windows, Linux and macOS.
- [MailGrab v2.0.0](/posts/mailgrab-v2-mcp-server-ai-coding-agents/): concurrent crawling, robots.txt compliance by default, CSV and JSON output, and an MCP server so Claude Code and other agents can call it directly.
- [7 Best Email Scraper Projects on GitHub](/posts/best-email-scraper-projects-github/): theHarvester, GHunt, MailGrab and others side by side, with stars, forks and last-commit dates.

## Common questions

- **Which bulk sender should I pick?** For newsletters, segmentation and recurring campaigns, phpList or listmonk. For a full mail server plus a marketing layer at high volume, BillionMail or listmonk. For small campaigns with minimal setup, the Laravel or Flask projects. Note that phpList's hosted "Forever Free" plan withholds features the self-hosted download includes.
- **Why is correctly configured mail still landing in spam?** A new domain and IP have no sending history. Start with a few dozen to a few hundred messages a day to engaged contacts, avoid jumps of more than about 50 percent day over day, and expect two to four weeks to reach full volume. Google's bulk sender rules apply once you send more than 5,000 messages a day to Gmail addresses.
- **Is scraping emails legal?** It depends on jurisdiction and use. Addresses and phone numbers you collect are personal data under GDPR, CCPA and CAN-SPAM, and you should respect robots.txt and site terms. Scraping Google Maps breaches Google's Terms of Service, as the [Google Maps Scraper Kit review](/posts/google-maps-scraper-kit-claude-code-review/) spells out.
- **Want your own mailbox server rather than a campaign tool?** Start with [docker-mailserver](/posts/docker-mailserver-self-hosted-mail-server/).

## All guides in this hub

{% include hub-list.html hub="email-outreach" %}
