---
title: "GitHub Achievements: How to Earn Pull Shark, Pair Extraordinaire and the Rest"
description: "Every GitHub achievement you can earn now, with tiers, what doesn't count, and how to show or hide badges. Plus the exact co-author trailer for Pair Extraordinaire, and why automating pull requests puts your account at risk."
author: oceanofanything
date: 2025-05-04 10:00:00
categories: [github]
tags: [github, open-source]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-04-achieve-github-badge-with-ease-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-04-achieve-github-badge-with-ease-images@main/cover-v2-800w.webp
  alt: "Two embroidered merit patches for the GitHub Pull Shark and Pair Extraordinaire badges"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: github-projects
last_modified_at: 2027-01-01 21:45:00 +0530
---
**Pull Shark** comes from opening pull requests that get merged. The first tier takes two. **Pair Extraordinaire** comes from co-authored commits in a merged pull request. The first tier takes one. Ordinary work on a shared project earns both.

One thing most guides leave out: these numbers aren't official. GitHub's docs say it ["intentionally does not publish specific eligibility criteria"](https://docs.github.com/en/account-and-profile/reference/profile-reference#earning-achievements) for achievements. The tiers below come from people comparing profiles, and GitHub can change them.

> **We changed this post.** It used to recommend a script that opened and merged pull requests to collect these badges. We no longer recommend it. [The reason is below](#dont-automate-it).
{: .prompt-warning }

## All GitHub achievements you can earn

| Achievement | How you earn it | Tiers |
|---|---|---|
| **Pull Shark** | Open pull requests that get merged | 2, 16, 128, 1,024 |
| **Pair Extraordinaire** | Co-author commits in merged pull requests | 1, 10, 24, 48 |
| **Galaxy Brain** | Have your answers accepted in Discussions | 2, 8, 16, 32 |
| **Starstruck** | Own a repository that gets stars | 16, 128, 512, 4,096 |
| **Quickdraw** | Close an issue or pull request within 5 minutes of opening it | One tier |
| **YOLO** | Merge your own pull request without a review | One tier |
| **Public Sponsor** | Sponsor someone through GitHub Sponsors | One tier |

**Source for this table: community tracking**, not GitHub's docs. We compared a [guide in GitHub's Community forum](https://github.com/orgs/community/discussions/176080) with an [independent catalog](https://github.com/christianalberto/github-profile-achievements), and their tiers match. Higher tiers show as x2, x3 and x4 on the badge.

### Achievements you can't earn

- **Mars 2020 Contributor:** for commits to code used by NASA's Ingenuity helicopter. GitHub's docs confirm it has ended.
- **Arctic Code Vault Contributor:** for code in the 2020 archive snapshot. Retired.
- **Heart On Your Sleeve and Open Sourcerer:** an experiment. GitHub [switched them on by mistake](https://github.com/orgs/community/discussions/190842) in March 2026, then removed them.
- **Finishing Touch:** the catalog above lists it for improvements to GitHub's own interface. We found no GitHub page about it, so don't plan around it.

Pro, Developer Program Member, Campus Expert, Security Bug Bounty Hunter and Security advisory credit are **program badges**, not achievements. GitHub [documents those](https://docs.github.com/en/account-and-profile/reference/profile-reference#displaying-badges-on-your-profile) separately.

## What GitHub confirms and what it doesn't

| Claim | Where it comes from |
|---|---|
| Badges are awarded automatically, and Support can't add or fix one | GitHub Docs |
| Achievements are in public preview and can change | GitHub Docs |
| You can hide one badge or all of them | GitHub Docs |
| You can stop private contributions from counting | GitHub Docs |
| Galaxy Brain rewards helpful answers in Discussions | [GitHub's 2022 announcement](https://github.blog/news-insights/product-news/introducing-achievements-recognizing-the-many-stages-of-a-developers-coding-journey/) |
| Answers in GitHub's own Community forum don't count | [GitHub staff, 2024](https://github.com/orgs/community/discussions/106536) |
| All tier numbers | Community tracking |
| The 5-minute Quickdraw limit and the YOLO rule | Community tracking |
| Pull requests must reach the default branch | Community tracking |

## How to earn Pull Shark honestly

You need two merged pull requests. Commits don't matter: a pull request with 50 commits counts once.

1. **Pick a project you use.** You already know what's confusing or broken in it.
2. **Read `CONTRIBUTING.md`** and look for issues labelled `good first issue` or `help wanted`.
3. **Comment before you start** if the change is bigger than a typo, so you don't duplicate someone's work.
4. **Fix one thing per pull request.** A broken link, a missing setup step or a failing test is enough. Small changes are easier to review.
5. **Answer the review.** Push the changes you're asked for, or explain why not.

If you need a project, start with our [trending GitHub repositories](/posts/trending-github-repos-fall-2026/) or the other [GitHub projects we've covered](/github-projects/).

Working through pull requests in your own project is fine too, when the changes are real. Community reports disagree on whether merging your own pull requests counts towards the badge.

To see your merged total, search GitHub for this, with your username:

```text
is:pr is:merged author:YOUR-USERNAME
```
{: .nolineno }

## How to earn Pair Extraordinaire honestly

You need a commit that two people worked on, inside a pull request that gets merged. Pair on a bug, finish a teammate's branch, or commit a fix a reviewer wrote for you. Then credit them with a trailer.

GitHub's [documented format](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/creating-a-commit-with-multiple-authors) is one line per co-author, after an empty line:

```sh
git commit -m "Fix login redirect on expired sessions

Co-authored-by: NAME <NAME@EXAMPLE.COM>
Co-authored-by: ANOTHER-NAME <ANOTHER-NAME@EXAMPLE.COM>"
```
{: .nolineno }

Get these details right:

- **Leave one empty line** between your message and the first trailer, and none between trailers.
- **Use an email linked to their GitHub account.** Otherwise the commit won't be credited to them.
- **If their email is private, ask for their no-reply address.** For most accounts it looks like `ID+USERNAME@users.noreply.github.com` ([format](https://docs.github.com/en/account-and-profile/reference/email-addresses-reference)).
- **Check the message on a squash merge.** GitHub writes a new commit message and lets you edit it. Make sure the trailers are still there.

On github.com, click **Commit changes...** and put the same lines in the larger text box under the commit message.

Only add people who did the work, and ask them first. The trailer puts their name in public history.

## What doesn't count

Going by the community guide and user reports:

- Pull requests that were closed without merging.
- Work that stays in a fork and never reaches the parent repository.
- Commits made with an email that isn't verified on your account.
- Commits merged into a branch other than the default one.
- Private work, if private contributions are turned off in your settings.

### You qualify, but the badge is missing

Wait first. The community guide says up to 24 hours, but GitHub has [acknowledged longer delays](https://github.com/orgs/community/discussions/203416). In September 2026 it said some had lasted several days and gave no date for a fix. Users were still reporting missing badges in December.

Check that achievements are switched on in your settings. Support can't grant a badge by hand, so don't open extra pull requests to force it. Wait for GitHub to catch up.

## Show or hide achievements

These steps are from [GitHub's docs](https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/manage-visibility-settings-for-private-contributions-and-achievements).

**All of them:**

1. Click your profile picture, then **Settings**.
2. Under "Profile settings", select or clear **Show Achievements on my profile**.
3. Click **Update preferences**.

**Just one:** open your profile, click the badge under "Achievements", then click the eye icon. You'll still see it, but nobody else will.

**Private work:** on your profile, click **Contribution settings** above the calendar, then **Private contributions**. People without access see daily counts, not repository details.

**Trophy card instead of a badge?** The trophies and stats cards people add to a profile README are drawn by other sites, not by GitHub, and several are down. We [tested which README cards still work](/posts/github-readme-stats-not-working/).

## Don't automate it

A script that opens and merges empty pull requests can cost you the account. GitHub's [Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) ban:

- "automated excessive bulk activity and coordinated inauthentic activity"
- "inauthentic interactions, such as fake accounts and automated inauthentic activity"
- "rank abuse, such as automated starring or following"

GitHub can remove content, suspend the account or close it. The policy doesn't mention achievements by name, and we found no public count of accounts suspended for farming them. GitHub has linked the two before, though. In 2024 it [turned off achievements in its Community forum](https://github.com/orgs/community/discussions/106536) because of spam, and warned that people posting junk to earn them could be suspended or terminated.

The following put you at risk:

- Scripts that create, merge and repeat pull requests, with or without a delay between them.
- Second accounts used as fake co-authors. GitHub's terms allow one free personal account per person.
- Star exchanges and bought stars.

If you want to learn how pull request automation works, test it a few times in a private repository you own, turn off private contributions, and delete the repository afterwards. The same policies apply to private repositories, so keep it to a test.

There's a practical reason as well. Anyone can click a badge and see the events behind it, if they have access to the repository. Two hundred pull requests that each add a line to `text.txt` look worse than no badge.

## FAQ

**How many pull requests do I need for Pull Shark?** Two merged ones for the first badge, then 16, 128 and 1,024. These are community figures.

**Do GitHub achievements help you get a job?** We have no evidence that they do. The work behind them is what's worth showing, so pin your best repositories and link to pull requests you're proud of.

**Can I lose an achievement?** GitHub's docs don't say. Badges have vanished during display faults, such as one in [March 2026](https://github.com/orgs/community/discussions/190842) that GitHub fixed the same day.

**Can GitHub Support add a missing badge?** No. The docs say Support can't grant or adjust achievements.

**Are achievements available on every GitHub plan?** GitHub's docs say they aren't available on enterprise accounts with data residency (`ghe.com` subdomains).
