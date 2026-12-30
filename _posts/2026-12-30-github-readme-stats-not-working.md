---
title: "GitHub README Stats Not Working? I Tested the Cards on 4,675 Profiles"
seo_title: "GitHub README Stats Not Working? What Still Works"
description: "The main GitHub stats card is down, and so are trophies and two visitor counters. See which README cards still work and the one-line fix for each."
author: oceanofanything
date: 2026-12-30 09:00:00 +0530
hub: github-projects
categories: [github]
tags: [github, original research, open-source]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-30-github-readme-stats-not-working-images@967d36151d12e46728a162b9dc577b6853a9b1e7/2026-12-30-github-readme-stats-not-working.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-30-github-readme-stats-not-working-images@967d36151d12e46728a162b9dc577b6853a9b1e7/thumb-800w.webp
  alt: "A trophy cabinet of GitHub README widgets with three trophies missing: a 503 tag where Stats stood, a 402 tag where Trophies stood and a 410 tag where Counter stood"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
If a card on your GitHub profile shows a broken image, it's probably not your fault. The server that draws it may be down, and since late December 2026 that includes the most popular one, the GitHub stats card.

I read the profile READMEs of GitHub's most-followed users and tested the services their cards come from. On 30 December 2026, six of them, including the stats card and the trophy card, returned nothing for any profile I tried. Of the 1,983 profiles that show live cards, **1,132 (57%) use at least one service that is down**. These are people with 874 or more followers.

A week earlier it was 447 profiles (22.5%). The stats card was still working then.

> **In short:** the original stats card (`github-readme-stats.vercel.app`) is down. Change that address to `github-stats-extended.vercel.app` and keep the rest of the line. The trophy card, `visitcount.itsvg.in`, `profile-counter.glitch.me`, the contributor stats card and the tech stack generator are down too. Streaks, typing text, skill icons, the activity graph and the komarev view counter work.
{: .prompt-tip }

## Find your card and fix it

Open the README in your profile repository, find the address on the left, and make the change on the right. I tested all of these on 30 December 2026.

| Address in your README | State | What to do |
|---|---|---|
| `github-readme-stats.vercel.app` | Down (503) | Change it to `github-stats-extended.vercel.app` ([why](#the-stats-card-everyone-uses-has-a-successor)) |
| `github-profile-trophy.vercel.app` | Down (402) | Change it to `github-trophies.vercel.app`, or [host your own](https://github.com/ryo-ma/github-profile-trophy#self-hosting-on-vercel) |
| `github-readme-activity-graph.vercel.app` | Works again, but its project has retired it | Change it to `github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev`, the project's [new address](https://github.com/Ashutosh00710/github-readme-activity-graph) |
| `activity-graph.herokuapp.com` | Gone (404) | Same new address as the activity graph |
| `visitcount.itsvg.in` | Down (404) | Use [komarev](https://github.com/antonkomarev/github-profile-views-counter) or `visitor-badge.laobi.icu`. Your count starts again |
| `profile-counter.glitch.me` | Gone (410) | Same. Glitch [stopped hosting projects](https://blog.glitch.com/post/changes-are-coming-to-glitch/) on 8 July 2025 |
| `github-contributor-stats.vercel.app` | Down (402) | Remove it, or run [the code](https://github.com/HwangTaehyun/github-repository-contribution-stats) yourself |
| `techstack-generator.vercel.app` | Down (402) | Use [skillicons.dev](https://skillicons.dev) |

Keep everything after the address. For the stats card, the change looks like this:

```diff
- https://github-readme-stats.vercel.app/api?username=you&theme=radical
+ https://github-stats-extended.vercel.app/api?username=you&theme=radical
```

The 503 and 402 errors come from Vercel, the company hosting these cards. The stats card answers `DEPLOYMENT_PAUSED`, which means its [production deployment has stopped serving traffic](https://vercel.com/docs/errors/DEPLOYMENT_PAUSED). Vercel lists several possible reasons, such as a spending or usage limit or an unpaid invoice. I don't know which one applies here. The 402 cards answer `DEPLOYMENT_DISABLED`, where Vercel tells owners to [check their usage limits](https://vercel.com/docs/errors/DEPLOYMENT_DISABLED). Free cards used by thousands of profiles get a lot of traffic.

## Which cards still work

![Bar chart of README widget services by number of popular profiles using them. komarev 649, streak stats 351 and the activity graph 154 work. github-readme-stats (1,041), the trophy card (243), visitcount (73), the Glitch counter (52), contributor stats (48) and the tech stack generator (42) are down](https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-30-github-readme-stats-not-working-images@967d36151d12e46728a162b9dc577b6853a9b1e7/chart.webp){: width="1200" height="874" }

These answered with a proper image for every profile I tried (25 on each, eight on the new activity graph address):

- **Streaks:** `streak-stats.demolab.com`, and the old `github-readme-streak-stats.herokuapp.com`
- **Typing text:** `readme-typing-svg.demolab.com` and its old Heroku address
- **View counters:** `komarev.com`, `visitor-badge.laobi.icu`, `count.getloli.com`
- **Icons and banners:** `skillicons.dev`, `capsule-render.vercel.app`
- **Activity graph:** the new `workers.dev` address in the table, and for now the old one
- **Others:** `github-profile-summary-cards.vercel.app`, `quotes-github-readme.vercel.app`, `github-stats-extended.vercel.app`

The Spotify "now playing" card is a special case. Its server is up, but 13 of 25 profiles got the message "Invalid Spotify access_token". Those owners need to connect Spotify again.

Running your own copy doesn't settle it either. On 23 December I tried one image from each of 258 other addresses on free hosts such as Vercel and Heroku, most of them somebody's own copy of a card. 44 failed.

## The stats card everyone uses has a successor

The most common card by far is [github-readme-stats](https://github.com/anuraghazra/github-readme-stats), with about 79,800 stars. Its README now opens with a warning: the repository is no longer maintained, and people should move to [GitHub Stats Extended](https://github.com/stats-organization/github-stats-extended).

Hardly anyone has. 1,041 of the profiles I read on 14 December used the old address and 84 used the new one.

On 23 December the old address still returned a card in 94 of 100 tries. On 30 December it failed for all 25 profiles I tested, and so did its top languages and pinned repository cards. It may come back, because a paused deployment can be switched on again. I'd still move, since nobody maintains the old one.

The new address returned a card for all 84 profiles that use it on 23 December, and for all 25 I tested again on 30 December. Only the address changes. The project says the [old options keep working](https://github.com/stats-organization/github-stats-extended#migration-from-github-readme-stats).

## Trophies: be careful with the volunteer list

The trophy project's README says it costs too much to run and lists 14 copies hosted by volunteers. On 23 December I tried each one twice. **Three worked,** and they still did on 30 December: `trophygithubreadmelang.cybee.dpdns.org`, `trophy.ryglcloud.net` and `github-profile-repo.vercel.app`. The other 11 failed both times.

`github-trophies.vercel.app` isn't on that list, but it worked for all 25 profiles I tested that use it. It's someone's free server too, so expect to change it again one day.

## The fix that lasts: keep the image in your own repository

A picture stored in your repository can't go down when somebody else's server does. The stats project has a [GitHub Action](https://github.com/stats-organization/github-readme-stats-action) that draws the card once a day and saves it as a file. Create `.github/workflows/cards.yml` in your profile repository:

{% raw %}
```yaml
name: Update README cards
on:
  schedule:
    - cron: "17 3 * * *"
  workflow_dispatch:
jobs:
  build:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: actions/checkout@v6
      - uses: stats-organization/github-readme-stats-action@v2
        with:
          card: stats
          options: username=${{ github.repository_owner }}&show_icons=true
          path: profile/stats.svg
          token: ${{ secrets.GITHUB_TOKEN }}
      - run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add profile/*.svg
          git commit -m "Update README cards" || exit 0
          git push
```
{% endraw %}

Run it once from the Actions tab, then put this in your README:

```md
![GitHub stats](./profile/stats.svg)
```

This is the project's own example with one card, and I haven't run it on a profile of mine. GitHub also [switches off scheduled workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) in public repositories after 60 days without activity. If that happens, the picture stays and only the numbers get old.

The streak card has [the same option](https://github.com/DenverCoder1/github-readme-streak-stats#option-2-github-actions).

## What popular profiles put in their README

While I had the files open, I counted what's in them. This covers what visitors can see. I left out hidden comments, because GitHub's starter README is full of them.

| | All 4,675 | 10,000+ followers |
|---|---|---|
| A wave or a hello | 48% | 49% |
| Any live card or counter | 43% | 27% |
| Shields.io badges | 35% | 30% |
| LinkedIn link | 31% | 30% |
| X or Twitter link | 29% | 41% |
| Stats card | 27% | 15% |
| YouTube link | 19% | 27% |
| View counter | 18% | 13% |
| "Currently working on" or "learning" | 16% | 16% |
| Sponsor link | 10% | 15% |
| No image at all | 29% | 33% |

Fewer than half of these users (44%) have a profile README with anything in it. The typical one has 88 words and three images.

The people with the most followers use fewer cards and more links to where they can be found. That doesn't mean cards hold anyone back. Someone with 10,000 followers may simply have other things to show. But if you're choosing what to keep, a sentence about what you're building will outlive any widget.

If you want the badges GitHub itself awards, those can't break. Here's [how each GitHub achievement is earned](/posts/achieve-github-badge-with-ease/).

## How I counted

- **Profiles:** 10,540 of the most-followed personal accounts from GitHub's search, down to 874 followers, read on 14 December 2026. 4,675 had a profile README with visible content.
- **Cards:** for each of 23 shared services, I requested the real image from up to 25 of those profiles, one every three seconds, and followed each host's robots.txt. I did this on 23 December and again on 30 December 2026. The states in this post are from the second run.
- **Down** means that every one of the 25 failed. On 23 December I also loaded three trophy cards through GitHub's own image proxy, which is what visitors get, and all three failed there too.
- **What changed in a week:** the stats card went down and the old activity graph address came back. The other 21 services stayed as they were.
- **Limits:** a service can go down or come back any day. The 57% covers the six shared services that were down on 30 December. GitHub may keep showing a saved copy of a card for a while after its server stops. Popular accounts aren't typical GitHub users.

The totals and scripts are in [github-profile-readmes](https://github.com/ScriptXeno/github-profile-readmes). It has no usernames in it.

## FAQ

### Why is my GitHub README stats card not showing?

The original stats card was down for everyone I tested on 30 December 2026, so start by changing its address to `github-stats-extended.vercel.app`. Other cards can be down or over GitHub's API limit. Open the image address in a new tab. If you see an error there, the problem is the server, not your README. If it loads there but not on your profile, GitHub is probably still showing its [cached copy](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-anonymized-urls), so give it some time.

### Is github-readme-stats still maintained?

No. Its README says so and points to GitHub Stats Extended, which kept the same address format.

### Is github-profile-trophy dead?

Its public server was off on 30 December 2026, but the project isn't gone. The code was updated in October 2026 and you can host it yourself.

### Do profile views counters show real visitors?

They count how often the image is requested. GitHub fetches images through its own proxy, so the number isn't a count of people.

### Do I need a profile README?

No. More than half of the popular accounts I checked don't have one with anything in it. To make one, [create a public repository named after your username](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme) with a README.md in it.
