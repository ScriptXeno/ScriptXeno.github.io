# Lessons

- 2026-11-30: Writing a batch of ~20 posts in one day (2026-08-19) on topics an SEO audit suggested (SMB agentic AI, OpenClaw, vibe coding) produced 5-18 views each and almost no organic traffic. Real search traffic comes from concrete email-tool, GitHub-repo and Claude Code posts. Instead: pick topics from clusters that already earn organic sessions (GA4 Organic Search landing pages), publish steadily, and show first-hand proof.
- 2026-11-30: Technical SEO fixes (score 63 → 70) did not move traffic on their own. Instead: put effort into intent match, internal links and freshness.
- 2026-11-30: A bulk asset commit (b718b96, image CDN swap) changed lastmod on 47 posts via posts-lastmod-hook.rb, faking a site-wide refresh. Instead: tag asset-only commits `[skip-lastmod]` once the hook supports it.
- 2026-11-30: Analytics exports committed under stats/ were published and put in the sitemap. Instead: keep exports out of the repo.
- 2026-11-30: GA4 user totals are ~85% bot traffic (Direct, Singapore, ~0 engagement). Instead: judge growth on Organic Search engaged sessions.
- 2026-11-30: `display=optional` alone didn't stop CLS: the Google Fonts CSS was loaded async (media=print trick), so faces arrived after first paint and still swapped. Instead: load that small CSS normally with display=optional, preload the icon fonts, and keep Latin system fonts ahead of Microsoft YaHei in the stack (it drew apostrophes as CJK punctuation).
- 2026-11-30: Liquid doesn't apply filters inside a `for` tag (`for x in "a,b" | split: ","` iterates once over the whole string). Instead: `assign` the split array first.
- 2026-11-30: First cover set (shared dark template, glow dot, gradients) read as AI-made to the owner. Instead: one distinct print material per cover (tools/covers/), real artifacts and marks, no glow, gradients or drawn windows.
- 2026-12-03: GitHub's daily cron ran 18 h late and early (03:26 IST Dec 2, then 08:36 IST Dec 3), so a once-a-day schedule plus a 'dated today' IndexNow check published a post a day late and never pinged it. Instead: build every 3 hours and ping posts dated within the last 26 hours.
- 2026-12-03: GA4 data filters can't exclude by country or channel (only internal/developer traffic). Instead: cut bots at the source (gtag loads on interaction) and judge growth on the Organic Search channel.
