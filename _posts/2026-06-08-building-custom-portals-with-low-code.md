---
title: "What a Low-Code Client Portal Costs: Five Builders Priced for 10 Staff and 200 Clients"
seo_title: "Low-Code Client Portal Cost: 5 Builders Compared"
description: "Retool, Softr, Budibase, Power Apps and Appsmith priced for the same small business: staff only, 40 clients and 200 clients. The cheapest changes once clients log in."
author: oceanofanything
date: 2026-06-08
last_modified_at: 2026-12-23 12:00:00 +0530
hub: self-hosted-automation
categories: [Vibe Coding, Developer Platforms, news]
tags: [pricing, self-hosted, automation]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-06-08-building-custom-portals-with-low-code@main/cover-v3.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-06-08-building-custom-portals-with-low-code@main/cover-v3-800w.webp
  alt: "Four painted arched doorways for staff, clients, vendors and stock: what a low-code portal costs"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
A low-code portal is a private website you build by dragging parts onto a page: clients log in to see their files, or staff log in to update an order. The builders all look alike in a demo. They differ in who they charge for, and that decides your bill.

So I priced the same small business on each of them, using the figures on their own pricing pages on 23 December 2026.

> **In short:** for a staff tool, Retool's Team plan was the cheapest hosted option at $60 a month. Once clients log in, Softr was cheapest: $99 a month with 40 clients and about $249 with 200. Budibase costs nothing in licences if you host it yourself. Count the outsiders who will log in before you choose.
{: .prompt-tip }

## The same business on five builders

One person builds, 10 staff use it, and then clients get logins. Monthly cost, with yearly billing where the company offers it:

| Builder | Staff only | Plus 40 clients | Plus 200 clients |
|---|---|---|---|
| [Softr](https://www.softr.io/pricing) | $99 | **$99** | **$249** |
| [Retool](https://retool.com/pricing) | **$60** | $200 | $1,400 |
| [Microsoft Power Apps](https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing) with [Power Pages](https://www.microsoft.com/en-us/power-platform/products/power-pages/pricing) | $220 | $420 | $620 |
| [Budibase](https://budibase.com/pricing/) cloud | $299 | $449 | $1,249 |
| [Appsmith](https://www.appsmith.com/pricing) Business | $165 | Price for clients not listed | Price for clients not listed |

These are my sums, not quotes. Tax, AI credits and extra storage aren't in them. Here's how each one works out.

- **Softr** needs the Pro plan ($99 a month billed yearly), because Basic stops at 5 team users and 5 clients. Pro includes 10 team users and 50 clients. More clients start at $1 each a month.
- **Retool** charges $10 for a builder and $5 for each staff user on Team. Team doesn't allow outside users at all, so the first client moves you to Business: $50 for the builder and $15 for each staff user. The first 50 outside users are free there, then $8 each up to 250. I've assumed you pay only for the ones above 50.
- **Microsoft** charges $20 per person, the builder included, then sells client logins in packs of 100 for $200 a month, so 40 clients cost the same as 100.
- **Budibase** cloud starts at $299 a month with 2 builders and 20 users. Every extra user is $5 a month with yearly billing, and clients count as users.
- **Appsmith** is $15 per user. Its pricing page doesn't say what an outside client costs, so ask before you plan around it.

Two others didn't fit the table. [Airtable](https://airtable.com/pricing) charges $20 per editor a month on Team, and people who only read or fill in a form are free. [Glide](https://www.glideapps.com/pricing) has flat plans from $25 a month with "unlimited guests", but its page doesn't say who counts as a guest.

## Free plans, and where they stop

| Builder | Free for | What's missing |
|---|---|---|
| Retool | 5 users | No outside users |
| Softr | 3 builders, 5 users, 5,000 records | No own domain |
| Appsmith | 5 users on its cloud | Git limited to 3 repos |
| Glide | 2 team members | No published apps |
| Budibase, self-hosted | Unlimited users | Branding, user groups, audit logs, enforced single sign-on |

They're enough to build the thing and show it to people. Only the last one will carry a real client portal for nothing.

## Hosting it yourself

Budibase's Community edition is free with [unlimited users](https://budibase.com/pricing/), and [runs in Docker](https://docs.budibase.com/docs/hosting-methods). Appsmith also has a free open-source edition under the [Apache 2.0 licence](https://github.com/appsmithorg/appsmith). With 200 clients, Budibase's own cloud would cost about $1,249 a month, so hosting it yourself is a real saving.

You pay in work instead: a server, updates, backups, and someone to call when it's down. If you already [run something like n8n on your own server](/posts/how-to-self-host-n8n-installation-guide/), one more container is a small step. If you don't, Softr's $99 is probably cheaper than your evenings.

## Security comes first for clients

A staff tool that shows the wrong row is annoying. A client portal that shows one client another client's invoice is a data breach. Before anyone outside logs in:

1. Create two test clients and log in as each one. Try to open the other's records, including by changing the ID in the address bar.
2. Check that the rule is enforced on the data itself. Hiding a button doesn't protect anything.
3. Check which plan has permissions. On Retool, the detailed ones start at Business.
4. Remove a test user, then see whether their old link still works.

The [security checklist for AI-built apps](/posts/indie-hacker-vibe-coding-security-checklist/) covers the rest, and most of it applies here too.

## Do you need a portal?

Often you don't. A shared folder per client, a form and a monthly email do the same job for a handful of clients. A portal starts to earn its price when the same question ("where's my order?") arrives every day, or when several people keep copying the same details between systems.

If the real problem is moving data between apps, a [workflow tool](/posts/n8n-vs-zapier-vs-make-comparison/) is simpler and cheaper. If you'd rather describe the app to an AI than build it by hand, see [what vibe coding costs a small team](/posts/vibe-coding-small-teams-custom-apps-2026/).

## How to build the first version

1. Pick one question clients ask you all the time, and build the page that answers it.
2. Use made-up data until it works.
3. Give it to two friendly clients for two weeks.
4. Look at who logged in. If nobody did, stop there and cancel.
5. Only then connect real data and invite everyone.

## FAQ

### How much does a low-code client portal cost?

For one builder, 10 staff and 40 clients, between $99 and $449 a month on the hosted builders I could price in December 2026. Self-hosted Budibase has no licence fee.

### What is the cheapest way to build a client portal?

Hosted, Softr came out cheapest with both 40 and 200 clients. If you can run a server, Budibase Community is free for any number of users.

### What is the difference between low-code and no-code?

No-code tools let you build only from ready-made parts. Low-code tools let you add your own code or database queries when the parts run out. Softr and Glide are closer to the first, and Retool, Budibase and Appsmith to the second.

### Can I put client data in a low-code app?

Yes, if each client can see only their own records and you've tested that. For health or payment data, get advice first and check what the provider will sign.

### Can I move my portal to another builder later?

Your data can usually be exported. The pages and rules can't, so you'd rebuild those. Keep the data in a database you control if you think you might switch.
