---
title: "Self-Hosted Apps That Are No Longer Maintained"
seo_title: "Self-Hosted Apps No Longer Maintained: 979 Checked"
description: "A third of the self-hosted apps listed in 2022 have stopped, including MinIO, File Browser and MailHog. See which ones, what to use instead, and how to check yours."
author: oceanofanything
date: 2027-02-16 09:00:00 +0530
categories: [Self-Hosting, Developer Platforms]
tags: [self-hosted, docker, open-source, original research]
hub: self-hosted-automation
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-16-self-hosted-apps-no-longer-maintained-images@main/2027-02-16-self-hosted-apps-no-longer-maintained.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-16-self-hosted-apps-no-longer-maintained-images@main/thumb-800w.webp
  alt: "Three potted plants on a shelf against a coral wall. Two are green and healthy, and the third is brown and has dropped its leaves"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
MinIO, LocalStack, File Browser, Focalboard, MailHog and Whoogle have all stopped getting updates in public. If you installed any of them a few years ago, it probably still runs, so it's easy to miss that nobody is fixing it anymore.

I wanted to know how often that happens. I took the [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) list as it stood in April 2022 and looked up what became of every app on it that lives on GitHub. That's 979 apps.

> **In short:** by 23 December 2026, 322 of the 979 apps (33%) had stopped: archived, deleted, or no change in a year. The quickest check is whether the app is still on today's awesome-selfhosted list. Of the ones that are, 98% are still being worked on.
{: .prompt-tip }

## Popular apps that have stopped

These are the best-known ones, with something similar that was still active when I checked. The replacements aren't drop-in copies unless I say so.

| App | What happened | Try instead |
|---|---|---|
| MinIO (file storage) | [Marked "no longer maintained"](https://github.com/minio/minio) and archived in April 2026. The company points people to its own AIStor | [Garage](https://garagehq.deuxfleurs.fr/) or [SeaweedFS](https://github.com/seaweedfs/seaweedfs), which also speak the S3 API |
| LocalStack (AWS on your computer) | [Public code archived](https://github.com/localstack/localstack) in March 2026. Work continues in a version with a free plan for non-commercial use | Their new version, if the terms suit you |
| File Browser | [Archived on 1 September 2026](https://github.com/filebrowser/filebrowser), with two known security problems that won't be fixed | [Filestash](https://github.com/mickael-kerjean/filestash) or [copyparty](https://github.com/9001/copyparty) |
| Focalboard (task boards) | [Not maintained](https://github.com/mattermost-community/focalboard) and looking for someone to take over | [Planka](https://github.com/plankanban/planka) or [Vikunja](https://github.com/go-vikunja/vikunja) |
| MailHog (email testing) | Last change in August 2022 | [Mailpit](https://github.com/axllent/mailpit), which was inspired by it |
| Nitter (Twitter reader) | [Archived in October 2026](https://github.com/zedeus/nitter) after X sent legal letters. The author is looking for funding and legal help | Nothing I'd rely on |
| Whoogle (private Google search) | [Ended in July 2026](https://github.com/benbusby/whoogle-search), because Google closed the way it fetched results | [SearXNG](https://github.com/searxng/searxng) |
| Crater (invoices) | Last change in February 2023 | [InvoiceShelf](https://github.com/InvoiceShelf/InvoiceShelf), which grew out of Crater's code |
| Papercups (live chat) | In [maintenance mode](https://github.com/papercups-io/papercups), last change in May 2022 | [Chatwoot](https://github.com/chatwoot/chatwoot) |
| Reaction Commerce (online shop) | [Discontinued](https://github.com/reactioncommerce/reaction), last change in June 2023 | Any active shop on the current list |

Two you may have heard are dead only changed their name or address: Libreddit is now [Redlib](https://github.com/redlib-org/redlib), and the Synapse chat server moved to [element-hq/synapse](https://github.com/element-hq/synapse).

**If you run File Browser, deal with that one first.** Its own page says not to open it to the internet directly. It also says that logging out or changing your password doesn't cancel sessions that are already open.

## What happened to all 979

| Today | Apps | Share |
|---|---|---|
| Still being worked on | 636 | 65% |
| Moved or renamed | 21 | 2% |
| No change for a year or more | 231 | 24% |
| Archived by the owner | 74 | 8% |
| Deleted or made private | 17 | 2% |

Some were on their way out before I started counting. 94 of them hadn't had a change in the year before April 2022. Leave those out and 228 of 885 stopped in the four years and eight months since, which is about one in four.

Only 74 owners put up the "archived" sign. Three times as many just went quiet, so waiting for an announcement isn't a good plan.

## Some kinds of app last longer

![Bar chart of apps that stopped between April 2022 and December 2026 by type. Notes and editors 56%, pastebins 54%, money and budgeting 46%, developer tools 35%, quick file sharing 34%, automation 32%, photo galleries 30%, chat 29%, forums 26%, online shops 20%, miscellaneous 19%, code hosting and projects 15%, feed readers 13%, music streaming 12%, website builders 11%](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-16-self-hosted-apps-no-longer-maintained-images@main/chart.webp){: width="1200" height="870" }

More than half of the note-taking apps and pastebins have stopped. Only 4 of 38 website builders did. The groups are small, so read this as a rough guide.

It matters most for the apps that hold your data. Notes and budgets sit near the top of the chart, and those are the two you'd least like to lose. Pick one that can export to plain files, and try the export before you've put years into it.

## Check the apps you already run

**1. Look for it on today's list.** Search for the name on [awesome-selfhosted.net](https://awesome-selfhosted.net/). Its [rules](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/CONTRIBUTING.md) say that apps with no development for 6 to 12 months may be removed. Of the 469 GitHub apps that have dropped off since 2022, two thirds had stopped.

Dropping off isn't proof by itself. The other third are still active, and OpenFaaS and Monica are among them.

**2. Look at the top of its GitHub page.** A yellow bar saying "This repository has been archived" settles it. If there's no bar, check the date of the newest change.

**3. Or ask GitHub from the command line.** Replace the name with your app's:

```bash
curl -s https://api.github.com/repos/minio/minio | grep -E '"(archived|pushed_at)"'
```

```text
  "pushed_at": "2026-04-24T17:54:39Z",
  "archived": true,
```

Dates can mislead a little, because robots that update dependencies also count as a push. Look for changes made by a person.

**4. Read the last few issues.** If people have been asking "is this still alive?" for months with no answer, you have your answer.

## What to do if yours has stopped

You don't have to panic. An app that only you can reach, on your home network, can keep running for a long time.

1. **Take it off the public internet.** Put it behind a VPN such as WireGuard or Tailscale. New security holes won't be fixed, so fewer people should be able to reach it.
2. **Export your data now,** while the app still starts.
3. **Look for a fork.** Search the issues for "fork". Often one copy becomes the one everybody moves to, as Redlib did.
4. **Keep a copy of the Docker image.** `docker save` writes it to a file, so you can still start the app if the image disappears.
5. **Plan the move** before something forces you to, such as a database or PHP upgrade.

Before you install something new, look for more than one person making changes, a release in the last few months and a way to get your data out. If you're setting up [email](/posts/best-self-hosted-email-server/) or [n8n](/posts/how-to-self-host-n8n-installation-guide/), the same checks apply.

## How I counted

- **The list:** [awesome-selfhosted-data](https://github.com/awesome-selfhosted/awesome-selfhosted-data) as it stood on 29 April 2022, with 1,178 apps. 979 have their code on GitHub. I left out the other 199, because each site would need its own check.
- **Still being worked on:** at least one change on the main branch since 23 December 2025, or on another branch if a person made it. A few of these may only have automatic updates.
- **Stopped:** archived, deleted, private, or no change in that year. A finished app can be fine without changes, so "stopped" doesn't mean "broken".
- **Moved:** the app's own page or today's list gives a new address. I read the pages of the stopped apps for such notes, and I may have missed some.
- **When:** GitHub's data was read on 23 December 2026.

Every app with its state is in [ScriptXeno/self-hosted-apps-survival](https://github.com/ScriptXeno/self-hosted-apps-survival). If one is wrong, please open an issue there.

## FAQ

### Is MinIO still maintained?

Not the open source version. Its GitHub page says the repository is no longer maintained, and it was archived in April 2026. The company now offers AIStor, which has a free license but isn't the same open source project.

### Is it safe to keep using an app that's no longer maintained?

On a private network, usually for a while. On the open internet it gets riskier with time, because new security holes stay open.

### How long do self-hosted apps last?

About one in four of the apps that were active in April 2022 had stopped by December 2026.

### Does a high star count mean an app will last?

It helps, but it's no guarantee. MinIO had more than 61,000 stars and LocalStack more than 65,000 when I checked.
