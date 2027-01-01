# Results

## 2026-11-30 — SEO growth week 1–2 (commits d928245, fedf3f7)

Shipped: 4 topic hubs + hub boxes, 21 posts noindexed, bulk-email post retargeted to open-source intent, comparison tables, internal links, JSON-LD normaliser, real lastmod, eager LCP cover, deferred GA4, AI discovery files, generated llms.txt/llms-full.txt. Time: one session (~3 h with 4 parallel content agents).

Baseline (before, measured 2026-11-30):

| Metric | Value | Source |
|---|---|---|
| SEO health score | 70/100 (was 63 on 2026-08-19) | claude-seo audit, scriptxeno-audit-2026-11-30/ |
| GEO score | homepage 77, sitemap avg 76.6 (127 URLs) | geo-optimizer 4.31.0 |
| Pages with Google impressions (90 d) | 20 | GSC |
| Key posts "URL is unknown to Google" | 9 of 17 inspected | GSC URL Inspection |
| Google clicks / month | 50–71 (Sep–Nov 2026) | GSC |
| Organic Search users / month (GA4) | Oct 188, Nov 140 | GA4 488085470 |
| Organic sessions by engine (90 d) | google 240, bing 209, duckduckgo 55 | GA4 |
| Mobile Lighthouse (home / post) | perf 50 / 59, LCP 6.7 s / 6.4 s, TBT 1,271 / 671 ms | local Lighthouse 13.6 |
| Sitemap URLs | 127 (incl. stats PDFs, Naver file) | live sitemap.xml |

After: re-measure ~2026-12-14 (indexing) and ~2027-01-25 (traffic), same sources. Note GA4 user totals will drop because gtag now loads on interaction (bots no longer counted); compare Organic Search engaged sessions only.

## 2026-11-30 — Post: Trending GitHub Repos, Fall 2026 (commit 62004cc)

Data-backed roundup (11,223 new repos, top 300 activity-checked, 14 picks). Time: ~2 h including two ThinkPad studies. Live GEO score 87 (excellent; site sitemap average 80.1 the same day). Indexing requested in GSC and IndexNow 200 on 2026-11-30. Measure: GSC impressions/indexing ~2026-12-14; Bing/DDG organic sessions vs the June trending post (52 bing + 22 ddg sessions in the 90 days to 2026-11-30).

## 2026-11-30 — Engine modernisation + Chirpy 7.6.0 (commits ef41d39..8e32cc6)

- Accessibility (Lighthouse, posts): 92 -> 100. Homepage CLS: 0.28 (late font swap) -> 0.002 live (PSI mobile, 2026-11-30 17:52 UTC); homepage PSI mobile 94 / 100 / 100 / 100.
- Hooks post LCP (local Lighthouse, live URL): 4.6 s -> 3.9 s after responsive 800w covers.
- Chirpy 7.2.4 -> 7.6.0 via three-way merge; 624 built pages, 0 broken internal links.
- Posts: hooks guide + refreshed free AI coding tools live Nov 30; local LLM Dec 2, email server Dec 4, AI code review Dec 6 via scheduled build. Measure GSC indexing ~2026-12-14.
- 2026-12-07 content health pass: GEO audit (geo-optimizer 4.31, 112 sitemap URLs) avg 80.4, every post >= 80, archives/pagination 69-76. sitemap.xml 112 -> 67 URLs (tag/category/pagination dropped). 18 stale Sept-20 posts fact-refreshed (4 agents, ~8 min each), 2 duplicate merges with redirect stubs (silicon-workforce -> agentic-ai-small-business-workflows, picoclaw-vs-mac-mini -> PicoClaw guide). GSC: 18 indexed / 9 not indexed before; sitemap resubmitted, ~9 indexing requests. Re-measure indexed count ~2026-12-21.
- 2026-12-08 homepage card images (b92448c, follow-up commit): object-fit: cover in a fixed 40:21 box cropped every feature image (sides of 40:21 covers on md+, where the box was 329x193 = 1.70; top/bottom of 3:2 covers everywhere). Now shown whole at their own ratio, box grows to fit; checked at 390/820/1100/1920 px and /page2/, /page3/: 10/10 images per page at natural ratio, live.
- 2026-12-08 ranking work: bulk email post (51 of 60 Google clicks in 28 days; ranks 3.8 for "bulk email sender open source", ~10 for "free bulk email sender software", near-zero CTR) got seo_title "Free Bulk Email Sender Software: Best Open-Source Tools (2026)" and a link to the Dec 8 email marketing post. Trending GitHub repos 2026 (2nd traffic page, Bing; not indexed by Google) refreshed for December: 15 repos with API star counts, table, method note. GSC 28d baseline: 60 clicks, 2.93K impressions, avg position 20.5. Re-measure CTR on the bulk email post ~2026-12-29.
- 2026-12-08 Semrush keyword push (owner's Semrush exports, 90k US keywords): rewrote 3 indexed posts that had impressions but no clicks. Gemini caching (243 impr/90d, 0 clicks; "gemini prompt caching" pos 54, "gemini cached input" pos 46) now targets prompt caching, implicit vs explicit, Dec 2026 cached-input prices, code, FAQ (7c34fd2). Google Antigravity (231 impr/90d, 0 clicks; "google vscode fork" pos 23) now answers "is it a VS Code fork", the official VS Code extension, Antigravity 2.0 and browser setup (4c68f2d). Bulk email post got an official free-download table ("bulk email sender software free download" pos 40/54). Live GEO 85 on both rewrites; IndexNow 200. New low-KD posts scheduled: best free email clients Dec 26 (KD 25, 40.5K/mo), best open-source AI coding agents Dec 28 (KD 31-35, 4.3K/mo), best email client for Linux Dec 30 (KD 6-24 cluster). Time: ~2.5 h with 3 draft agents in parallel. Measure: positions for those queries in GSC ~2027-01-08.
- 2026-12-15 indexing diagnosis: URL Inspection API on all 71 sitemap URLs = 14 indexed, 55 'URL is unknown to Google', 2 crawled-not-indexed; every indexed post was discovered via an external link (Pinterest, Reddit, startupecosystem.ca), none via sitemap or internal links. Actions: indexing queue (knowledge/indexing-queue.md, ~10/day from 2026-12-15), Pinterest bulk CSV for 52 unknown posts (docs/pinterest-bulk-2026-12.csv, upload needs the ScriptXeno Pinterest login), limit-boost news post merged into the Zen guide + redirect (00f1e4c), 8 broken covers repointed to jsDelivr (5ce8898). Baseline: 14/71 known. Re-inspect 2026-12-22 and 2026-12-29. Time: ~1.5 h.
- 2026-12-16 AGENTS.md vs CLAUDE.md original-data post, scheduled for 2026-12-18 (target 'agents.md vs claude.md'), with a public dataset repo. Before: no page on this query. agy drafted from a checked facts sheet; review corrected the counts and 5 claims. Schedule change: browser automation Dec 18 -> Dec 30, Linux email clients Dec 30 -> Jan 7 (refresh its versions and title first). Measure: indexed or not on 2026-12-29; external links to the post or dataset on 2027-01-18.
- 2026-12-17 new covers for 68 older posts (48 indexable, 20 noindexed), one design each, with an 800w version for phones on all of them; alt text rewritten (4767a0e, tagged skip-lastmod so dates did not move). Files are cover-v2.webp in each image repo; 8 new image repos for posts that used project-repo images. IMF post title corrected from $7 billion to $1.4 billion. Not measured yet: compare CTR and image-search impressions around 2027-01-17.
- 2026-12-19 GSC health check (owner request via the CBD session). Pages: 18 indexed, 9 not: 7 'crawled, not indexed' (3 off-niche posts already noindex, waiting for a recrawl; 3 tag pages; privacy policy) and 2 tag pages 'excluded by noindex' (intended). No manual actions, no security issues, HTTPS 9 OK / 0 bad, Breadcrumbs 4 valid / 0 invalid, Core Web Vitals: not enough data. Crawl stats (90 days): 453 requests, host OK, 99% refresh / 1% discovery; 404s only favicon.ico and apple-app-site-association. sitemap.xml and sitemap.txt: still 'Couldn't fetch', never read. A post requested on 17 Dec (cursor-vs-claude-code-comparison) is still 'URL is unknown to Google', but the live test passes (fetchable, indexable, breadcrumbs valid). Fixed: root /favicon.ico (5306ba2); sitemap.xml resubmitted. Root cause is low crawl demand on the host, not a page error; external links are the lever. Re-check Pages and that URL on 2026-12-26. Time: ~25 min.

## 2026-12-20 Go-live fix and guest post
- number-systems guest post was 404 at 10:57 IST because GitHub skipped the 00:35 and 03:35 UTC scheduled builds; manual deploy fixed it, and pages-deploy.yml now also runs at 09:22 and 09:47 IST (810c0be). Measure: next go-live days (22, 24, 26 Dec) should answer 200 without a manual run.
- ToolKnit guest post formatted and scheduled for 2027-01-17 with its own cover (de71993). No measurement yet. Time about 40 min.

## 2026-12-23 Weak pages rewritten from primary sources
- OpenClaw overview (d4da8db), agentic AI guide (b4118a9), vibe coding (e001473), Manus timeline (c642e59), low-code portal costs (66490bf, noindex removed), smart tech savings (66490bf, still noindex). Unsourced claims removed: "70% less" (vibe coding), "10x faster" (portals), "15-30%" and "10-30%" plus an invented example shop (smart tech); three covers changed to match.
- Before: only the Manus page had Google impressions (95 since September, average position 10.1). Measure again 2027-01-20 with GSC and the landing-page table. Time about 2 hours for the six.
- Evening, two more: OpenClaw security (now a settings and incident guide from the project's 2026.12.18 docs; a leftover "keywords" section removed) and the vibe-coding security checklist (no outside links before; three wrong figures corrected and declared on the page). The 2026.8.1 post no longer says 2026.4.23 fixed prompt injection. Both pages were unknown to Google before; measure with the others on 2027-01-20.
- Night, one more: OpenCode guide rewritten from the docs at v2.6.7. Three invented case studies, unsourced opinions and duplicate FAQs removed, and declared on the page. New: version 2 dropped the "outside the project" prompt, and the old npm package still installs version 1. Unknown to Google before; measure 2027-01-20.
- Late night, one more: OpenClaw skills guide rewritten around five named skills with their live ClawHub audit results. Corrected on the page: 1,467 is Snyk's count of flawed skills, not malicious ones (76); the claims that ClawHub isolates skills and encrypts keys had no source. Measure 2027-01-20.
- 24 December, one more: leaked system prompts rewritten with our own accuracy test (nine captured Claude prompts hold 73% to 95% of the official text; 18 of 39 files in the collection came from Anthropic's own page) and the growth of the Opus prompts. Invented prompt quotes removed and declared on the page. 3 outside links before, 13 now. Unknown to Google before; measure 2027-01-20.
- 24 December: the "How I run this blog" page corrected. Statements about who writes the posts that were no longer true came out, the post count and cover process were brought up to date, and six source links were added (none before).

## 2026-12-25 — Post: contribute to open source without coding (scheduled 2027-01-07)

16 tasks for people who don't write Rust, from the 38 open tasks of our four tools, plus one ShoutingToad rule written and tested with 1.4.1 (first version flagged 2 of 2 test pages, the corrected one 1 of 2). The Linux email client post moved from 7 January to 20 February. No measurement yet. Time: about 1 h.

## 2026-12-26 — Pre-publication recheck: open-source AI coding agents (goes live 2026-12-28)

Figures were from 8 December. The recheck found that Cline is joining Replit (sign-ups closed 16 December, credits and ClinePass end 15 January 2027), so the VS Code pick changed to Kilo Code; Kilo's 5% credit fee is gone; stars, releases and the cover now show 26 December. The two live posts that recommend Cline got a note. No measurement. Time: about 15 min.

## 2026-12-27 — Fact corrections in seven older posts

A check of 664 facts in the 65 posts dated before 28 October found 29 that differ from the maker's page and 42 out of date. Eight of them, in seven posts, were confirmed at the source and fixed: Google Maps scraper kit (now its own engine and AGPL-3.0, update note only), Claude Code 2.0 date, n8n licence, n8n Cloud behaviour at the cap, retired Hetzner CX22, GPT-5.6 names in OpenClaw, Grok 4.5 date in Cursor, WHOOP's upgrade rule. The rest, and a rewrite of the Google Maps post, are still open. No measurement. Time: about 15 min.

## 2026-12-28: Fact corrections in 23 posts, docker-mailserver guide moved to version 18

Second part of the 27 December fact check. Each fact was confirmed at the maker's page or GitHub first. The largest: the docker-mailserver guide now covers 18.0.1 (security fix for every version since 10.3.0), and its config download works again (the project removed `mailserver.env` from master on 26 December). Also corrected: Zapier's app count and default AI tier, n8n's integration count and licence wording, Make's plan names (its pricing page refuses scripts, so the 3 December figures stay, with a note that the help centre still lists Core, Pro and Teams), stars and releases of 11 coding agents, ClawHub's free-skills rule, HyperFrames HDR limits. Not adopted: "25 MB message limit" for docker-mailserver; the 18.0.1 source still says 10 MB. No measurement. Time: about 40 min.

## 2026-12-28: Google Maps Scraper Kit review rewritten for version 2

The September review described a Docker wrapper around gosom's scraper. Version 2 has its own engine, no Docker, AGPL on the main branch (release 2.3.2 is still MIT), and has merged outside fixes. Rewritten from the repo, licence files and pull requests; about 1,500 words instead of about 3,000, new cover text. Not hands-on, and the page says so. Compare Google and Bing landings on 2027-01-25. Time: about 20 min.

## 2027-01-01: Bulk email post updated, three smaller fixes

`best-bulk-email-sender-free`: SendPortal added (table, short answer, own section), stars and releases of 1 January, a table of nine hosted free plans with their sending limits, the Gmail, Yahoo and Outlook.com rules, CAN-SPAM, no more advice to collect addresses for bulk mail. Corrected: phpList's hosted trial does everything a paid account does and is limited only to 300 messages a month; we had said it withholds features. Search title now "Free Open-Source Bulk Email Software, PHP and More (2027)". Before: 9 to 28 December 43 clicks, 1,889 impressions, position 12.8; "open source bulk email software php" 138 impressions in 28 days, position 3.0, 0 clicks. Compare on 2027-01-20 and 2027-01-31.
Also: ChatGPT Go post (Google's student year closed on 31 December), achievements post links the README cards study, author link in the Bangla sales agent post taken out until the site's certificate works. Time: about 25 min.
