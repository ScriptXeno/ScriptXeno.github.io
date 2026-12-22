---
title: "GitHub README Stats Not Working? I Tested the Cards on 4,675 Profiles"
seo_title: "GitHub README Stats Not Working? What Still Works"
description: "Trophies, activity graphs and two visitor counters are dead on every GitHub profile I tested. See which README cards still work and the one-line fix for each."
author: oceanofanything
date: 2026-12-30 09:00:00 +0530
hub: github-projects
categories: [github]
tags: [github, original research, open-source]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-30-github-readme-stats-not-working-images@main/2026-12-30-github-readme-stats-not-working.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-30-github-readme-stats-not-working-images@main/thumb-800w.webp
  alt: "A trophy cabinet of GitHub README widgets with two trophies missing: a 402 tag where Trophies stood and a 410 tag where Counter stood"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
If a card on your GitHub profile shows a broken image, it's probably not your fault. The server that draws it has gone.

I read the profile READMEs of GitHub's most-followed users and tested the services their cards come from. Six of them, including the popular trophy card and the activity graph, returned nothing for any profile I tried. Of the 1,983 profiles that show live cards, **447 (22.5%) have at least one from a dead service**. These are people with 874 or more followers, and many of them clearly haven't noticed.

> **In short:** the trophy card, the old activity graph address, `visitcount.itsvg.in`, `profile-counter.glitch.me`, the contributor stats card and the tech stack generator are dead. Streaks, typing text, skill icons and the komarev view counter work. The original stats card mostly works, but its project has stopped and names a successor. Most fixes mean changing one address in your README.
{: .prompt-tip }

## Find your card and fix it

Open the README in your profile repository, find the address on the left, and make the change on the right. I tested all of these on 23 December 2026.

| Address in your README | State | What to do |
|---|---|---|
| `github-profile-trophy.vercel.app` | Dead (402) | Change it to `github-trophies.vercel.app`, or [host your own](https://github.com/ryo-ma/github-profile-trophy#self-hosting-on-vercel) |
| `github-readme-activity-graph.vercel.app` | Dead (402) | Change it to `github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev`, the project's [new address](https://github.com/Ashutosh00710/github-readme-activity-graph) |
| `activity-graph.herokuapp.com` | Dead (404) | Same new address |
| `visitcount.itsvg.in` | Dead (404) | Use [komarev](https://github.com/antonkomarev/github-profile-views-counter) or `visitor-badge.laobi.icu`. Your count starts again |
| `profile-counter.glitch.me` | Dead (410) | Same. Glitch [stopped hosting projects](https://blog.glitch.com/post/changes-are-coming-to-glitch/) on 8 July 2025 |
| `github-contributor-stats.vercel.app` | Dead (402) | Remove it, or run [the code](https://github.com/HwangTaehyun/github-repository-contribution-stats) yourself |
| `techstack-generator.vercel.app` | Dead (402) | Use [skillicons.dev](https://skillicons.dev) |
| `github-readme-stats.vercel.app` | Works about 94% of the time | Change it to `github-stats-extended.vercel.app` ([why](#the-stats-card-everyone-uses-has-a-successor)) |

Keep everything after the address. For the activity graph, the change looks like this:

```diff
- ![Activity](https://github-readme-activity-graph.vercel.app/graph?username=you&theme=dracula)
+ ![Activity](https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=you&theme=dracula)
```

A 402 here comes from Vercel, the company hosting the card. Its [error list](https://vercel.com/docs/errors) calls it `DEPLOYMENT_DISABLED`, and the first thing it tells owners to check is whether they [went over their usage limits](https://vercel.com/docs/errors/DEPLOYMENT_DISABLED). Free cards used by thousands of profiles get a lot of traffic.

## Which cards still work

![Bar chart of README widget services by number of popular profiles using them. github-readme-stats 1,041, komarev 649 and streak stats 351 work. The trophy card (243), the activity graph (154), visitcount (73), the Glitch counter (52), contributor stats (48) and the tech stack generator (42) are dead](https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-30-github-readme-stats-not-working-images@main/chart.webp){: width="1200" height="874" }

These answered with a proper image for all 25 profiles I tried on each:

- **Streaks:** `streak-stats.demolab.com`, and the old `github-readme-streak-stats.herokuapp.com`
- **Typing text:** `readme-typing-svg.demolab.com` and its old Heroku address
- **View counters:** `komarev.com`, `visitor-badge.laobi.icu`, `count.getloli.com`
- **Icons and banners:** `skillicons.dev`, `capsule-render.vercel.app`
- **Others:** `github-profile-summary-cards.vercel.app`, `quotes-github-readme.vercel.app`, `github-stats-extended.vercel.app`

The Spotify "now playing" card is a special case. Its server is up, but 12 of 25 profiles got the message "Invalid Spotify access_token". Those owners need to connect Spotify again.

Running your own copy doesn't settle it either. I tried one image from each of 258 other addresses on free hosts such as Vercel and Heroku, most of them somebody's own copy of a card. 44 failed.

## The stats card everyone uses has a successor

The most common card by far is [github-readme-stats](https://github.com/anuraghazra/github-readme-stats), with about 79,800 stars. Its README now opens with a warning: the repository is no longer maintained, and people should move to [GitHub Stats Extended](https://github.com/stats-organization/github-stats-extended).

Hardly anyone has. 1,041 of the profiles I read still use the old address and 84 use the new one.

The old one still answers. In 100 tries, 94 returned a card, five said "Something went wrong" and one failed. The new one returned a card for all 84 profiles that use it. Switching means changing the address, and the project says the [old options keep working](https://github.com/stats-organization/github-stats-extended#migration-from-github-readme-stats):

```diff
- https://github-readme-stats.vercel.app/api?username=you&theme=radical
+ https://github-stats-extended.vercel.app/api?username=you&theme=radical
```

## Trophies: be careful with the volunteer list

The trophy project's README says it costs too much to run and lists 14 copies hosted by volunteers. I tried each one twice. **Three worked:** `trophygithubreadmelang.cybee.dpdns.org`, `trophy.ryglcloud.net` and `github-profile-repo.vercel.app`. The other 11 failed both times.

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
- **Cards:** for each of 23 shared services, I requested the real image from up to 25 of those profiles, one every three seconds, and followed each host's robots.txt. I repeated the main stats card with 100.
- **Dead** means that every one of the 25 failed. I also loaded three trophy cards through GitHub's own image proxy, which is what visitors get, and all three failed there too.
- **Limits:** this is one day's test, and a service can come back. The 22.5% covers the six dead shared services. Adding failed personal copies makes it 26.7%, based on a single image from each. Popular accounts aren't typical GitHub users.

The totals and scripts are in [github-profile-readmes](https://github.com/ScriptXeno/github-profile-readmes). It has no usernames in it.

## FAQ

### Why is my GitHub README stats card not showing?

Either the service is down or it's over GitHub's API limit. Open the image address in a new tab. If you see an error there, the problem is the server, not your README. If it loads there but not on your profile, GitHub is probably still showing its [cached copy](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-anonymized-urls), so give it some time.

### Is github-readme-stats still maintained?

No. Its README says so and points to GitHub Stats Extended, which kept the same address format.

### Is github-profile-trophy dead?

Its public server was off on 23 December 2026, but the project isn't gone. The code was updated in October 2026 and you can host it yourself.

### Do profile views counters show real visitors?

They count how often the image is requested. GitHub fetches images through its own proxy, so the number isn't a count of people.

### Do I need a profile README?

No. More than half of the popular accounts I checked don't have one with anything in it. To make one, [create a public repository named after your username](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme) with a README.md in it.
