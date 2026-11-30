---
title: "AI Code Review Tools in 2026: Free, GitHub and Open-Source Picks"
description: "AI code review tools compared for November 2026: free tiers, GitHub, GitLab and Azure DevOps support, open-source self-hosted options and public benchmark data."
author: oceanofanything
date: 2026-12-06 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [ai code review, code review, ai coding tools, GitHub Copilot, Claude, CodeRabbit, open-source, self-hosted, github, developer-tools]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-06-ai-code-review-tools-images@main/2026-12-06-ai-code-review-tools.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-06-ai-code-review-tools-images@main/thumb-800w.webp
  alt: "Boxed poster cover: AI code review tools, a code diff where an off-by-one bug is struck out and the fix highlighted in yellow with the reviewer note, 17 tools compared, and GitHub, GitLab, Bitbucket, Gitea and Forgejo logos"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---

The best free AI code review options in November 2026 are CodeRabbit and Sourcery for public repositories, Greptile's one-developer Starter plan, CodeAnt's free plan for teams of up to 10, and the open-source PR-Agent or Kodus if you're willing to bring your own model key. On GitHub, Copilot code review needs a paid Copilot plan, and Google's free Gemini reviewer for GitHub was shut down in July. For GitLab and Azure DevOps the field is much smaller, and the open-source tools cover both.

I checked every price below on the vendor's own pricing page or docs on 30 November 2026, and pulled GitHub data for the open-source projects with the `gh` CLI on the same day. I haven't run these tools on a shared test set myself. Where I quote benchmark numbers, they come from a public dataset, and I explain how I calculated them.

## TL;DR

- **Free for public repos:** CodeRabbit, Sourcery, and Gitar (now sold by Sonar). Qodo, Greptile and Korbit have open-source programs too.
- **Free for private repos:** Greptile Starter (1 developer, 50 credits a month), CodeAnt Free (up to 10 developers, 50 AI reviews a month), Graphite Hobby (limited reviews, personal repos), and Kodus Community (you pay your own LLM provider).
- **Open source and self-hostable:** PR-Agent (MIT, 16,770 stars, supports GitHub, GitLab, Bitbucket, Azure DevOps and Gitea) and Kodus (AGPL-3.0 core, 1,672 stars, adds Forgejo).
- **GitHub Copilot code review** is not in Copilot Free. On paid plans each review uses AI credits; GitHub estimates about $1.50 for a default review.
- **Azure DevOps:** Copilot code review for Azure Repos became generally available on 17 November 2026, billed per review through your Azure subscription.
- **Gemini Code Assist's free GitHub app is gone.** Google blocked new installs on 18 June 2026 and stopped reviews on 17 July 2026.
- **Benchmarks are noisy.** On Martian's open offline dataset, the best entry per vendor ranged from about 13% to 64% F1, and several vendors' older versions scored far lower than their newer ones.

## AI code review tools compared (November 2026)

Prices are per developer per month unless noted. "Self-host" means the vendor offers it on some plan, not that it's cheap.

| Tool | Free tier | Paid from | Platforms | Open source | Self-host |
|---|---|---|---|---|---|
| [CodeRabbit](https://www.coderabbit.ai/pricing) | Public repos, free | $24 annual, $30 monthly | GitHub, GitLab, Azure DevOps, Bitbucket | No | Enterprise only |
| [GitHub Copilot code review](https://github.com/features/copilot/plans) | No (not in Copilot Free) | Copilot Pro $10, plus AI credits per review | GitHub, Azure Repos | No | No |
| [Qodo](https://www.qodo.ai/pricing/) | 14-day trial; free for open source | Pro Team $30 a month (2,000 credits) | GitHub, GitLab, Bitbucket, Azure DevOps | No | Enterprise |
| [PR-Agent](https://github.com/The-PR-Agent/pr-agent) | Free; you pay the LLM | None | GitHub, GitLab, Bitbucket, Azure DevOps, Gitea | Yes (MIT) | Yes |
| [Kodus](https://kodus.io/pricing/) | Community plan, bring your own key | $8 annual, $10 monthly, plus tokens | GitHub, GitLab, Bitbucket, Azure DevOps, Forgejo | Yes (AGPL-3.0 core) | Yes |
| [Greptile](https://www.greptile.com/pricing) | 1 developer, 50 credits a month | $1 per credit, no seat fee | GitHub (other hosts on Enterprise) | No | Enterprise |
| [Cursor Bugbot](https://cursor.com/bugbot) | No | Usage based, about $1.00 to $1.50 a review | GitHub | No | No |
| [Graphite](https://graphite.com/pricing) | Hobby: limited AI reviews | Starter $20 (annual) | GitHub | No | No |
| [Claude Code Review](https://code.claude.com/docs/en/code-review) | No | Team or Enterprise plan, plus usage credits | GitHub, GitHub Enterprise Server | No | No |
| [Claude Code GitHub Action](https://code.claude.com/docs/en/github-actions) | Action is free; model use isn't | API tokens or a paid Claude plan | GitHub (GitLab via CI/CD) | Yes (MIT) | Runs on your CI |
| [Sourcery](https://www.sourcery.ai/pricing) | Public repos, free | $12 annual, $15 monthly | GitHub, GitLab | No | Enterprise |
| [CodeAnt](https://www.codeant.ai/pricing) | Up to 10 developers, 50 AI reviews a month | $24 | GitHub, GitLab, Bitbucket, Azure DevOps | No | Not stated |
| [Bito](https://bito.ai/pricing/) | 14-day trial (Professional) | Team $12 to $15 a seat | GitHub, GitLab, Bitbucket | No | $5 a seat add-on, or Enterprise |
| [Korbit](https://www.korbit.ai/) | 14-day trial; Max free for open source | Pro $12 annual, $15 monthly | GitHub, GitLab, Bitbucket | No | Not stated |
| [Gitar via Sonar](https://www.sonarsource.com/plans-and-pricing/) | Public OSI-licensed repos | $20 (annual) | See Sonar | No | Not stated |
| [GitLab Duo](https://docs.gitlab.com/user/project/merge_requests/duo_in_merge_requests/) | Not stated | GitLab Credits, or the Duo Enterprise add-on | GitLab | No | Not stated |
| [Ellipsis](https://www.ellipsis.dev/pricing) | None listed | Tokens at cost plus a 10% fee | GitHub | No | In your own AWS account |

## Best picks by situation

**Solo developer, no budget.** If your code is public, install CodeRabbit or Sourcery and you're done. For private repos, Greptile's Starter plan gives one developer 50 credits a month, which is 50 base reviews at 1 credit each, and CodeAnt's free plan allows 50 AI reviews a month. If you already pay for an LLM API, PR-Agent in a GitHub Action costs only the tokens. My [list of free AI coding tools for solo developers](/posts/best-free-ai-coding-tools-2026-solo-developers/) covers the editor side.

**You want open source.** PR-Agent is the safe default: MIT licence, 417 contributors, 25 releases in the last 12 months, and support for five git hosts. Kodus is the pick if you want a dashboard, team rules and a hosted option alongside self-hosting, and you're fine with AGPL plus a separate enterprise licence for some files.

**GitLab.** GitLab's own Duo Code Review Flow bills in GitLab Credits. Outside GitLab, CodeRabbit, Qodo, Sourcery, Bito, Korbit, CodeAnt, PR-Agent and Kodus all list GitLab. Claude Code also runs in GitLab CI/CD.

**Azure DevOps.** Copilot code review for Azure Repos is now GA and needs no Copilot seat; charges land on your linked Azure subscription. CodeRabbit, Qodo, CodeAnt, PR-Agent and Kodus also list Azure DevOps.

**Enterprise or strict privacy.** Self-hosted PR-Agent or Kodus pointed at a model you control keeps code inside your network. Among commercial tools, CodeRabbit, Qodo, Greptile, Sourcery and Bito offer self-hosting on Enterprise plans, and Ellipsis can deploy into your own AWS account.

## The open-source projects, by the numbers

Pulled with `gh api` on 30 November 2026. "Releases (12 mo)" counts GitHub Releases published since 30 November 2025. Contributor counts exclude anonymous commits.

| Repo | Stars | Last commit | Latest release | Releases (12 mo) | License | Contributors |
|---|---|---|---|---|---|---|
| [The-PR-Agent/pr-agent](https://github.com/The-PR-Agent/pr-agent) | 16,770 | 30 Nov 2026 | v0.51.0, 30 Nov 2026 | 25 | MIT | 417 |
| [anthropics/claude-code-action](https://github.com/anthropics/claude-code-action) | 10,138 | 25 Nov 2026 | v1.0.290, 25 Nov 2026 | 269 | MIT | 139 |
| [anc95/ChatGPT-CodeReview](https://github.com/anc95/ChatGPT-CodeReview) | 4,488 | 10 Aug 2026 | v1.0.24, 14 Jul 2026 | 2 | ISC | 31 |
| [mattzcarey/shippie](https://github.com/mattzcarey/shippie) | 2,540 | 2 Jul 2026 | v0.21.2, 23 Jun 2026 | 3 | MIT | 34 |
| [google-github-actions/run-gemini-cli](https://github.com/google-github-actions/run-gemini-cli) | 2,136 | 29 Nov 2026 | v0.1.22, 24 Apr 2026 | 7 | Apache-2.0 | 41 |
| [kodustech/kodus-ai](https://github.com/kodustech/kodus-ai) | 1,672 | 30 Nov 2026 | 2.2.18, 22 Nov 2026 | 241 | AGPL-3.0 + EE | 37 |
| [openai/codex-action](https://github.com/openai/codex-action) | 1,315 | 16 Nov 2026 | No GitHub releases (tag v1.14) | 0 | Apache-2.0 | 13 |

Two notes. PR-Agent now lives at `The-PR-Agent/pr-agent`, and the old `qodo-ai/pr-agent` URL redirects there. Its README says it is "a community-maintained legacy project of Qodo" and "not the Qodo free tier", so don't expect it to match Qodo's paid product. Second, skip [villesau/ai-codereviewer](https://github.com/villesau/ai-codereviewer) even though tutorials still recommend it: its last commit was 19 December 2023.

On the GitHub Marketplace the same day, CodeRabbit showed 387,805 installs, Sourcery 74,373, Qodo 32,562 and CodeAnt 8,776. Installs aren't active users, but the gap is wide.

## What the public benchmarks say

Every vendor publishes a benchmark that it wins. The most useful public data I found is Martian's [Code Review Bench](https://github.com/withmartian/code-review-benchmark), because the pull requests, the "golden comments" and the per-tool judge results are all MIT-licensed on GitHub. The offline set is 50 PRs from Sentry, Grafana, Cal.com, Discourse and Keycloak, with 173 human-verified issues. An LLM judge decides whether each tool comment matches a known issue.

I downloaded the results judged by Claude Opus 4.5 (last updated in the repo on 15 August 2026) and computed plain precision, recall and F1 across all comments. Martian's own site applies category filters, so its figures can differ from mine. Where a vendor has several entries, I show its best one.

| Tool (entry in dataset) | F1 | Precision | Recall |
|---|---|---|---|
| Qodo (qodo-extended-v2) | 64.4% | 67.9% | 61.3% |
| GitLab Duo (gitlab) | 54.2% | 55.8% | 52.6% |
| Greptile (greptile-v4-1) | 52.4% | 53.3% | 51.4% |
| Gemini (gemini-v2) | 50.9% | 47.5% | 54.9% |
| Cursor Bugbot (bugbot) | 50.8% | 58.2% | 45.1% |
| GitHub Copilot (copilot-v2) | 50.4% | 40.6% | 66.5% |
| Claude Code (claude-code) | 48.7% | 48.8% | 48.6% |
| Sourcery (sourcery) | 48.3% | 43.2% | 54.9% |
| Gitar (gitar) | 45.9% | 46.6% | 45.3% |
| Kodus (kodus-v2) | 44.8% | 59.6% | 35.8% |
| CodeRabbit (coderabbit) | 43.8% | 34.7% | 59.5% |
| CodeAnt (codeant-v2) | 40.2% | 41.2% | 39.3% |
| Graphite (graphite) | 13.0% | 100% | 6.9% |

Read this with care. The dataset doesn't record when each tool was run, and products change monthly. Versions matter a lot: Copilot's older entry scored 37.0% and Kodus's 30.3%. CodeRabbit catches a lot (59.5% recall) but buries it in more noise. Graphite posted only 12 comments across 50 PRs, all correct. Bito's entry recorded no comments at all, which looks like a failed run, so I left it out. PR-Agent isn't in the set.

GitHub also published [ReviewBench](https://github.com/review-bench/ReviewBench) in September 2026: 219 PRs from real repositories, each with a human-reviewed set of expected findings. I haven't pulled its leaderboard numbers, and GitHub sells one of the products being measured.

## The tools, one by one

### CodeRabbit

The most installed reviewer on GitHub and the broadest platform list among the SaaS options. Public repos get free reviews indefinitely. Paid plans start with Essentials at $24 a month billed annually, which covers only one linked repository and 5 PR reviews per developer per hour. Team ($48 annual, 5 repos) and Advanced ($72, 10 repos) raise those limits, and extra reviews cost $0.25 per reviewed file. CodeRabbit's FAQ says code is shared with OpenAI and/or Anthropic for reviews, is never used for training, and that it caches encrypted code and stores vector embeddings unless you change data retention settings.

### GitHub Copilot code review

Built into the PR reviewer list on github.com, which is the main reason to use it. Copilot Free doesn't include it. Pro ($10), Pro+ ($39) and Max ($100) do, but every review now spends AI credits worth $0.01 each. GitHub's [own estimates](https://docs.github.com/en/copilot/concepts/agents/code-review) are about $0.25 for Lite, $1.50 for Balanced (the default) and $10 for Max, before Actions minutes. Organizations on Business or Enterprise can let unlicensed members request reviews, billed to the org. You can't pick the model. For how Copilot compares as an editor agent, see [GitHub Copilot vs Claude Code vs OpenCode](/posts/github-copilot-vs-claude-code-vs-opencode/).

On Azure DevOps, [Microsoft's docs](https://learn.microsoft.com/en-us/azure/devops/repos/git/copilot-code-reviews) limit reviews to PRs with 100 or fewer changed files, allow 5 concurrent reviews per organization, and note that Copilot never re-reviews automatically after a push.

### Qodo and PR-Agent

Qodo's hosted product dropped its permanent free tier: there's a 14-day trial, then Pro Team from $30 a month with 2,000 pooled credits, which Qodo says is roughly 19 PR reviews (about $1.55 each on average). The pricing page also shows $60 and $240 figures it doesn't explain, so confirm with sales. Open-source projects can still install it free through Qodo's open-source program. Qodo says it does not train on your code. PR-Agent is the separate MIT project covered above. It works through LiteLLM, so you can point it at OpenAI, Anthropic, Gemini, DeepSeek, Ollama and others.

### Greptile

Greptile moved to credits: a base review costs 1 credit, a deeper "Plus" review 3 and "Apex" 10, at $1 per credit on Pro with no seat fees. It indexes your whole codebase for context. The catch for non-GitHub teams is that GitLab Self-Managed, Bitbucket Data Center and GitHub Enterprise Server are listed under Enterprise only. Startups under 20 people get 500 credits a month for six months. The pricing page says nothing about data retention or training.

### Cursor Bugbot and Graphite

Cursor announced it was [acquiring Graphite](https://cursor.com/blog/graphite) on 19 December 2025, and Graphite's pricing page now carries a "Cursor Cloud Agents are now in Graphite" banner. Bugbot has no subscription of its own: reviews draw on your Cursor usage, and Cursor says the average review costs $1.00 to $1.50. Graphite is mainly a stacked-PR workflow tool; its free Hobby plan includes "limited" AI reviews with no number given, and Team ($40 annual) makes them unlimited. Both are GitHub only. More on Cursor's plan changes in [Cursor vs Claude Code](/posts/cursor-vs-claude-code-comparison/).

### Claude Code: managed Code Review and the GitHub Action

Anthropic has two options that are easy to confuse. **Code Review** is managed: several agents look at each PR on Anthropic's servers, a verification step filters out false positives, and findings arrive as inline comments with a check run. It's for Team and Enterprise plans, bills through usage credits on top of the plan, and isn't available to organizations with Zero Data Retention or the HIPAA setup. **The Claude Code GitHub Action** is MIT-licensed and runs on your own runners, with an API key or a subscription token from Pro upward. It can also route through Bedrock, Google Cloud or Microsoft Foundry. One catch: the official Claude GitHub App asks for broad permissions, including repository creation and workflows, so security-minded teams can build a custom app with only Contents, Issues and Pull requests. More guides are on the [Claude Code hub](/claude-code/).

### Sourcery

Free on public GitHub and GitLab repos, $12 a month (annual) for private ones. It's one of the few vendors with a short, direct privacy line on its pricing page: it "uses your code only for the review and keeps no copy afterwards" and never trains on it. Installing gives the whole org a 14-day Team trial without a card.

### Kodus

The open-source alternative with a product around it. Community is free, self-hosted or on Kodus's cloud, with unlimited PRs using your own key but caps of 10 custom rules and 3 plugins. Teams ($8 annual) is cloud-only. The licence is the catch: AGPL-3.0 for most of the code, while files marked `.ee.` fall under a Kodus Enterprise licence that Community users can run but not modify. Self-hosted instances send one anonymous daily heartbeat, which you can turn off with `KODUS_TELEMETRY_DISABLED=true`.

### Bito, Korbit, CodeAnt and Ellipsis

Bito's AI Code Reviews start at $12 to $15 a seat with 5,000 lines per seat each month, then $5 per extra 1,000 lines, and Bito says "No code is stored. No model is trained." Korbit is still selling reviews, at $12 to $15 for Pro with a free Max plan for open source. CodeAnt bundles review with security scanning; its free plan is the most generous for small private teams. Ellipsis charges tokens at cost plus a 10% platform fee and can run inside your own AWS VPC.

### GitLab Duo and Sonar's Gitar

GitLab has two review features: the agentic Code Review Flow, billed in GitLab Credits, and the older single-pass Duo Code Review, which needs Duo Enterprise. Sonar now sells Gitar AI Code Review as a separate subscription at $20 a user (annual), free for public OSI-licensed repos. SonarQube's free tier still covers private projects up to 50,000 lines.

### Gemini Code Assist on GitHub (shut down)

The free consumer version was popular because it gave 33 reviews a day at no cost. Google [deprecated it on 18 June 2026 and shut it down on 17 July 2026](https://developers.google.com/gemini-code-assist/docs/deprecations/consumer-code-review). Only the Google Cloud enterprise version, still labelled Preview, remains. If you want Gemini reviewing PRs for free, the open-source `run-gemini-cli` action ships a `pr-review` example workflow that uses your own Gemini API key.

## How to try AI code review on a real PR in 10 minutes

This uses PR-Agent as a GitHub Action, so nothing is installed on your machine and the only cost is model tokens. The steps follow the [project README](https://github.com/The-PR-Agent/pr-agent) and [GitHub install docs](https://docs.pr-agent.ai/installation/github/); I'm describing the setup, not reporting a test run.

1. In your repo, go to Settings, then Secrets and variables, then Actions, and add a secret named `OPENAI_KEY` with an OpenAI API key.
2. Create `.github/workflows/pr-agent.yml`:

```yaml
name: PR Agent
on:
  pull_request:
    types: [opened, synchronize]
  issue_comment:
jobs:
  pr_agent_job:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      issues: write
      pull-requests: write
    steps:
      - name: PR Agent action step
        uses: the-pr-agent/pr-agent@v0.51.0
        env:
          OPENAI_KEY: ${{ secrets.OPENAI_KEY }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

3. Open a small pull request with a deliberate bug, such as an off-by-one loop or a missing null check.
4. Wait for the workflow to finish and read the review comment. You can also comment `/review` or `/describe` on the PR to run a command again.
5. To use Claude or Gemini instead, set `config.model` and the matching provider key in the `env` block, as shown in the [model guide](https://docs.pr-agent.ai/usage-guide/changing_a_model/).

The README uses `@main`; I pinned the release tag so an upstream change can't alter your workflow without notice. Pinning to a commit SHA is safer still. On public repos, GitHub doesn't pass secrets to workflows triggered from forks, so outside contributors' PRs won't get reviews this way. If you already pay for Claude, the equivalent shortcut is running `/install-github-app` inside Claude Code.

## Privacy and security checklist

Before you connect any reviewer to private code, check these:

- Where the model runs, and which subprocessors (OpenAI, Anthropic, Google) see your diff.
- Whether the vendor stores code after the review: caches, embeddings and "learnings" all count.
- A written "no training on your code" statement, ideally in the DPA and not only in an FAQ.
- The GitHub App's permission list. Reviewers need read access and PR comments; write access to Contents or Workflows is a bigger risk.
- Whether the action is pinned to a tag or SHA, not `@main`.
- Who can trigger a run. Comment-triggered bots can be invoked by anyone who can comment unless the tool checks write access, as Claude's action does.
- Spend limits. Usage-billed reviewers (Copilot, Bugbot, Claude Code Review, Greptile) can run up a bill on busy repos, especially in "review every push" mode.
- Prompt injection. A PR description or code comment can carry instructions aimed at the bot, so never give a reviewer secrets it doesn't need.

## FAQ

### What is the best free AI code review tool?

For public repos, CodeRabbit and Sourcery review every PR at no cost. For private repos, CodeAnt's free plan (up to 10 developers, 50 reviews a month) and Greptile Starter (one developer, 50 credits) are the most usable. If you can pay a few cents per review in tokens, PR-Agent gives you unlimited reviews with no vendor plan.

### Is there an open-source AI code review tool I can self-host?

Yes. PR-Agent (MIT) and Kodus (AGPL-3.0 core) both self-host with Docker and can call a model you run yourself. PR-Agent is simpler; Kodus adds a web dashboard, rules and metrics.

### Does GitHub have built-in AI code review?

Yes, Copilot code review, but not on the free Copilot plan. It's included in Pro, Pro+, Max, Business and Enterprise, and each review consumes AI credits, about $1.50 at the default effort by GitHub's estimate.

### Which AI code review tools work with GitLab?

GitLab Duo, CodeRabbit, Qodo, Sourcery, Bito, Korbit, CodeAnt, PR-Agent and Kodus. Greptile supports GitLab Self-Managed on its Enterprise plan, and Claude Code can run in GitLab CI/CD.

### Can I use AI code review in Azure DevOps?

Yes. Copilot code review for Azure Repos has been generally available since 17 November 2026 and is billed per review through your Azure subscription, with no Copilot licence needed. CodeRabbit, Qodo, CodeAnt, PR-Agent and Kodus also support Azure DevOps.

### Is an AI code review agent safe to run on private code?

It can be, if you check data retention, training terms and the app's permissions first, and pin the action version. For the tightest control, self-host PR-Agent or Kodus with a model inside your own network. For a wider look at coding agents, see my [ranking of AI coding assistants](/posts/best-ai-coding-assistants-2026-tested-and-ranked/).

## How this was put together

Prices, free tiers, platforms and data statements come from each vendor's pricing page or official docs, linked above, read on 30 November 2026. Where a page left something out (Greptile, Graphite and CodeAnt say nothing on training, for example), the table says "not stated" rather than guessing. GitHub stars, commits, releases, licences and contributors were pulled with `gh api` on 30 November 2026; Marketplace install counts were read from the listing pages the same day. Benchmark figures are my calculation from Martian's published Opus 4.5 judge results (repo files last updated 15 August 2026), pooled over all 50 PRs. Prices in this category changed several times in 2026, so check the vendor page before you buy.
