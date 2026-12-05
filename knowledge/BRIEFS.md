# Agent briefs

## 2026-12-05: post draft brief (used for batch 4; worked as a shared file + per-post task)

### ScriptXeno batch 4 draft brief (shared by all three draft agents)

Blog: https://scriptxeno.github.io, Jekyll Chirpy, repo g:\ScriptXeno\ScriptXeno.github.io. Audience: developers and technical
founders who self-host and use AI coding tools. Readers come mostly from Google, Bing and DuckDuckGo. Today is 2026-12-05.

## Deliverable
One Markdown post at the path given in your task. Nothing else in the repo changes. Do NOT git add, commit or push.
Do not create GitHub repos. Do not post anywhere online.

## Front matter (copy the shape exactly; see _posts/2026-12-12-best-mcp-servers-claude-code.md)
```
---
title: "<55-65 chars, primary keyword first, (Dec 2026) where it fits>"
description: "<140-160 chars, answer-first, primary keyword once>"
author: oceanofanything
date: <date given in task> 09:00:00 +0530
categories: [<two from existing categories: grep '^categories' _posts/*.md>]
tags: [<8-12, reuse existing tags where they fit: grep '^tags' _posts/*.md>]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/<file-slug>-images@main/<file-slug>.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/<file-slug>-images@main/thumb-800w.webp
  alt: "<describe what a cover for this post would plausibly show; the owner's designer will match it>"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: <hub given in task>
---
```
`<file-slug>` is the filename without `.md` (e.g. 2026-12-14-self-hosted-ai-assistant).

## Structure that has worked on this blog
- First paragraph answers the query directly (the pick for most people, in 2-4 sentences), then one paragraph on method and sources with
  the date you checked them, and a link to the hub page (/claude-code/, /email-outreach/, /self-hosted-automation/, /github-projects/).
- `## TL;DR` bullet list.
- A comparison table with real, checked data (GitHub stars, last release date, license, language, pricing) pulled today. Use `gh api`
  (gh is logged in) for repo data; state the date pulled.
- One section per pick: what it is, who it's for, install command or minimal config that you verified from the official docs or README,
  the catch. Be honest about weaknesses.
- A "how I'd choose" decision section, a security / gotchas section where relevant, `## FAQ` with 4-6 real questions people search
  (use autocomplete-style phrasing), and a short closing line.
- 2,000-3,200 words. Code blocks with language tags. Sentence-case headings.

## Internal links
Link only to posts that are already live (date <= 2026-12-05) and to hub pages. NEVER link to a post dated after 2026-12-05 (the
build's link checker fails on future posts). Use root-relative links like `/posts/<slug-without-date>/`. 2-5 internal links that help.

## Skills to use (invoke with the Skill tool)
1. `claude-seo:seo-content-brief` or `claude-seo:seo-content` to shape intent, entities and headings before writing.
2. `geo-optimizer` principles for citability: cite sources inline with links, concrete numbers and dates, short quotable answers under
   headings, no keyword stuffing. (Don't run the CLI against the live site; it's a content task.)
3. `humanizer:humanizer` on the final text. House rules on top of it: no em dashes or en dashes anywhere (use commas, colons, parentheses
   or new sentences), no "delve/landscape/robust/seamless/leverage/game-changer/unlock/elevate", no "In today's fast-paced world",
   first person singular is fine ("I checked", "I'd pick"), sentence-case headings. Never alter text inside direct quotations.

## Accuracy rules (the owner spot-checks)
- Every factual claim (version, price, star count, feature, license) must come from a source you opened today. Put the source link
  inline. If you can't verify something, leave it out.
- Don't claim you installed or ran a tool unless you actually did in this session. "The README says" / "per the docs" is fine.
- Pricing changes often: say "as of December 5, 2026".

## Report back (final message)
- Path of the file, word count, title, description.
- The table of picks with the data and its source.
- A list of every claim you could NOT fully verify, or that you inferred.
- A one-line cover idea: 3-5 real logos/objects that belong on the cover (the designer uses Simple Icons and real project logos).

