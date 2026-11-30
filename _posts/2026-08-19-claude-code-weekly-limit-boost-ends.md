---
title: "Claude Code Weekly Limit Boost Ended: Now 25% Above Baseline"
description: "Anthropic's +50% weekly Claude Code boost ended September 13, 2026, after several extensions. Since September 14, weekly limits are 25% above the old baseline."
author: oceanofanything
date: 2026-08-19
categories: [AI, AI Agents, Vibe Coding]
tags: [Claude, Anthropic, Claude Max Alternative, Claude Code Unlimited, pricing, subscription model, AI news]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-08-19-claude-code-weekly-limit-boost-ends-images@main/2026-08-19-claude-code-weekly-limit-boost-ends.webp
  alt: Weekly usage limit gauge showing the boost extended from August 19 to August 31
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---
## Claude Code's weekly limit boost: extensions, then a permanent 25%

> **Update (November 2026):** The boost did end, just not on August 31. On August 29, 2026, Anthropic said the 50% increase would stay until September 13 and that, starting September 14, standard weekly Claude Code limits would be permanently 25% higher for Pro, Max, Team, and seat-based Enterprise plans. Anthropic's own clarification put it plainly: "Compared to today, this works out to a 17% reduction in weekly limits on Claude Code" ([BleepingComputer](https://www.bleepingcomputer.com/news/artificial-intelligence/anthropic-is-cutting-claude-codes-current-weekly-limits-by-17-percent/)). On an index where the original limit is 100, that is 150 during the promotion and 125 from September 14. Anthropic's [help article on Claude Code with Pro or Max](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan) (dated October 30, 2026) describes a five-hour session limit plus a weekly limit for Pro and Max, shared across Claude and Claude Code. The rest of this post is the original August 19 report, with the outcome noted where it matters.
{: .prompt-info }

If someone told you Claude Code's +50% weekly usage boost expires today, August 19, 2026, that was true right up until it wasn't. Checked live today: Anthropic pushed the deadline again, this time to August 31, 2026, and added a line suggesting the boost might stick around permanently. Nothing changed that day. As the update above explains, the real change came on September 14.

### Quick answer

The +50% weekly boost for Claude Code is over. It started May 13, 2026, was extended several times (on August 19 it ran through August 31), and its final end date was September 13, 2026. Since September 14, standard weekly Claude Code limits on Pro, Max, Team, and seat-based Enterprise plans are permanently 25% above the pre-boost baseline. That is more than before May, but about 17% less than during the promotion. There is nothing to opt into: the new limit applies automatically.

### The pattern so far

This promotion moved several times, and it's worth laying out the actual sequence, because most of what's floating around the web right now is a stale snapshot from whichever deadline was current when it was written.

- May 6, 2026: Anthropic permanently doubles Claude Code's 5-hour rate limits for Pro, Max, Team, and seat-based Enterprise, and removes peak-hour throttling for Pro and Max. This is a separate, permanent change, tied to a new compute deal with SpaceX's Colossus 1 data center.
- May 13, 2026: A different, temporary change starts: a +50% increase to weekly usage limits, originally set to run through July 13.
- Mid-July: extended to July 19.
- July 18: extended again, this time to August 19, the date this post's headline was originally built around.
- Sometime after: extended a fourth time, to August 31, with a note that Anthropic is considering making it permanent.
- August 29: Anthropic keeps the 50% increase until September 13 and announces a permanent 25% increase to standard weekly limits from September 14.

Anthropic's own posts on the matter, from its ClaudeDevs account, read almost identically each time. The original: "Claude Code weekly limits are increasing 50%, now through July 13. Live now for all Pro, Max, Team, and seat-based Enterprise users." The August 19 extension: "We're also keeping Claude Code weekly limits 50% higher, now through August 19, for all Pro, Max, Team, and seat-based Enterprise users." And the latest one, extending to August 31: "We're extending the 50% increase to weekly Claude Code limits through August 31. We hope to make this a permanent change to our plans, but strong demand for our models means that capacity may be tight over the coming weeks. We'll keep you posted as things develop."

As of August 19, that last sentence was the actual news. Three prior extensions were framed as simple deadline pushes. This one is the first time Anthropic has said, out loud, that it wants the increase to be permanent rather than promotional.

### Why "wants to" is not "will"

Read that quote again and notice what it isn't. It isn't "the increase is now permanent." It's a stated hope, immediately qualified by a warning about tight capacity. Anthropic has been buying and building compute aggressively all year, the SpaceX Colossus deal in May being one example, alongside existing arrangements with Amazon, Google, and Microsoft. More GPUs online generally means more room to hand out generous limits without the accounting getting painful. But "strong demand" cuts the other way: if enough people are hammering Claude Code at once, the calculus that let Anthropic offer 50% more room in May might not hold in September.

On August 19, the sensible reading was to treat August 31 as a real date to watch, not a fake deadline that always gets pushed. What happened was a mix of both: one more short extension, to September 13, followed by a permanent increase of 25% rather than 50%.

### What stayed permanent

Two changes from May 6 are unrelated to this promotion and aren't going anywhere: the doubled 5-hour session limit, and the removal of peak-hour throttling for Pro and Max. They were not part of the weekly promotion. If your main pain point has been getting cut off mid-session rather than hitting a weekly wall, that part of the picture hasn't changed since May and isn't at risk here.

### What it meant for you on August 19

On August 19, nothing changed. If you were on Pro, Max, Team, or a seat-based Enterprise seat, your weekly limit was still 50% above baseline, applied automatically across the CLI, IDE extensions, desktop app, and web, no toggle to flip and no form to fill out. Free plans and consumption-based Enterprise seats were never part of this to begin with.

What's genuinely annoying is that Anthropic still won't publish the actual numbers behind any of this. There's no public figure for how many hours or tokens a Pro or Max week actually contains, boosted or not, only the plan multipliers (Pro is 1x, Max comes in 5x and 20x tiers). If you want your real, current allocation, check Settings, then Usage on claude.ai, or run the usage command in the CLI. That shows your specific reset time and how much of your window you've burned through, which is more useful than any number in this post or any other.

### If you need more headroom

The drop from 150% of baseline to 125% is about a sixth less weekly headroom than during the promotion. If you run Claude Code most of the day, that can be the difference between finishing the week comfortably and hitting a wall on a Thursday.

That's also exactly the situation we've already written about on this blog. Our [guide to running Claude Code through Opencode Zen](https://scriptxeno.github.io/posts/claude-code-unlimited-opencode-zen/) covers using Claude Code's interface against Opencode Zen's pay-as-you-go models instead of a flat Claude Max subscription, so a weekly cap on your Anthropic plan doesn't have to mean you stop working. We followed that up with a [real-world cost calculator](https://scriptxeno.github.io/posts/claude-code-opencode-zen-cost-calculator/) that works out what that actually costs for light, medium, and heavy usage against Anthropic's own published API rates, so you're not guessing at whether it's cheaper for your habits. And if you want a wider view of what's free right now beyond just this one workaround, our [roundup of free AI coding tools for solo developers](https://scriptxeno.github.io/posts/best-free-ai-coding-tools-2026-solo-developers/) covers several other genuinely no-credit-card options.

None of that requires abandoning Claude Code or your subscription. It's just useful to have a documented plan B ready instead of scrambling for one the week you hit your limit.

### Frequently asked questions

**Did Claude Code's weekly limit boost end on August 19, 2026?**
No. It was extended to August 31, then to September 13, 2026. From September 14, standard weekly limits became permanently 25% higher than the pre-boost baseline.

**Do I need to do anything to get the higher limit?**
No. It applies automatically to eligible plans, no signup, toggle, or code required.

**Which plans got the +50% weekly boost?**
Pro, Max, Team, and seat-based Enterprise plans. Free plans and consumption-based Enterprise seats were not included. The permanent 25% increase covers the same four plan types.

**Is this the same as the doubled 5-hour limits from May?**
No, and this is where a lot of the confusion comes from. The 5-hour session limit doubling and the removal of peak-hour throttling, both from May 6, are permanent and separate from this weekly promotion. The weekly +50% boost was the part that kept getting extended in short increments.

**Did Anthropic make the 50% increase permanent?**
No. It made a 25% increase permanent instead, starting September 14, 2026, which Anthropic itself described as a 17% reduction compared with the boosted limits.

**What changed when the boost lapsed?**
Your weekly ceiling dropped from 150% to 125% of the original baseline, with no change to billing or your plan otherwise. If that is too tight for you, the Opencode Zen setup linked above is a working alternative that doesn't depend on Anthropic's promotional calendar at all.

### Sources

- [ClaudeDevs on X: original +50% weekly limits announcement](https://x.com/ClaudeDevs/status/2054639777685934564)
- [ClaudeDevs on X: extension through August 19](https://x.com/ClaudeDevs/status/2078511173759324328)
- [ClaudeDevs on X: extension through August 31, hoping to make it permanent](https://x.com/ClaudeDevs/status/2089798442306711646)
- [Anthropic: Higher usage limits for Claude and a compute deal with SpaceX](https://www.anthropic.com/news/higher-limits-spacex)
- [Anthropic Help Center: Using Claude Code with your Pro or Max plan](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan)
- [Help Net Security: Claude Code users keep 50% higher limits until July 19](https://www.helpnetsecurity.com/2026/07/13/claude-code-weekly-limits-promotion-extended/)
- [AI Catchup: Claude Code Weekly Limits +50% Promo, Now Through August 19](https://aicatchup.com/news/claude-code-weekly-limits-50-percent-promo)
- [CC for Everyone: Claude Code Usage Limits and Pricing, Explained](https://ccforeveryone.com/guides/claude-code-limits-and-pricing)
- [explainx.ai: Claude Usage Limits 2026, Every Change, Dated and Explained](https://www.explainx.ai/blog/claude-usage-limits-2026-timeline-explained)
- [BleepingComputer: Anthropic is cutting Claude Code's current weekly limits by 17 percent](https://www.bleepingcomputer.com/news/artificial-intelligence/anthropic-is-cutting-claude-codes-current-weekly-limits-by-17-percent/)
