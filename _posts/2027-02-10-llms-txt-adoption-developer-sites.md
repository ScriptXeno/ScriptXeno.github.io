---
title: "llms.txt Adoption: Which Developer Sites Have One"
seo_title: "llms.txt Adoption on 2,088 Developer Sites, Measured"
description: "36% of the sites behind top npm and PyPI packages publish an llms.txt, against 11% of big domains. React, Vite and Stripe have one. ESLint and NumPy don't."
author: oceanofanything
date: 2027-02-10 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [ai coding tools, original research, npm, python]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-10-llms-txt-adoption-developer-sites-images@main/2027-02-10-llms-txt-adoption-developer-sites.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-10-llms-txt-adoption-developer-sites-images@main/thumb-800w.webp
  alt: "Eleven milk bottles on a doorstep against a blue wall. Four have a yellow note in the neck that says llms.txt, and the other seven have coloured caps"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
An llms.txt is a short Markdown file that tells an AI model what a site contains and where the useful pages are. Jeremy Howard [proposed it in September 2024](https://llmstxt.org/), mostly with software documentation in mind.

So I checked software documentation. I took the homepage and docs links of the 15,000 most-downloaded packages on npm and the same number on PyPI, removed the ones that only point to GitHub or another code host, and asked every remaining site for its llms.txt.

> **In short:** 36% of the developer sites on their own domain have an llms.txt (754 of the 2,088 that answered). npm package sites are ahead of PyPI ones, 44% to 34%. In a September scan of the 100,000 biggest domains, 11% of those that answered had one. Google Search ignores the file. Coding agents do request it, so it makes most sense on documentation.
{: .prompt-tip }

## Developer sites are well ahead of the rest

![Bar chart of sites with an llms.txt at the root of the domain: 41% for top npm packages, 32% for top PyPI packages, 28% for Ahrefs Web Analytics customers and 11% for the top 100,000 domains that answered](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-10-llms-txt-adoption-developer-sites-images@main/chart.webp){: width="1200" height="558" }

The two orange bars come from other people's studies. [SEOmator](https://seomator.com/blog/llms-txt-adoption) tested the 100,000 biggest domains in September 2026. [Ahrefs](https://ahrefs.com/blog/llmstxt-study/) looked at 137,210 sites that use its analytics tool, and says those customers are more technical than most.

The chart counts files at the root of the domain only, because that's what the other two counted. Some sites keep the file one folder down, for example at `/docs/llms.txt`. With those included, my numbers go up a little:

| Sites on their own domain | Answered | Have an llms.txt | Share |
|---|---|---|---|
| Linked from npm packages | 594 | 259 | 44% |
| Linked from PyPI packages | 1,544 | 528 | 34% |
| Linked from both | 50 | 33 | 66% |
| All | 2,088 | 754 | 36% |

The sites linked from both registries are mostly companies with an SDK in each language, and two thirds of them have the file.

## The most popular packages are behind

I expected the biggest projects to lead. On PyPI it's the other way round:

| Best rank of the package | npm sites | PyPI sites |
|---|---|---|
| Top 1,000 | 35% (16 of 46) | 25% (41 of 163) |
| 1,001 to 5,000 | 44% (73 of 165) | 34% (151 of 448) |
| 5,001 to 15,000 | 44% (170 of 383) | 36% (336 of 933) |

The npm top row has only 46 sites in it, so don't read much into that one.

The very top of PyPI is full of older, volunteer-run libraries whose docs were set up long before anyone thought about AI models. Further down there are more companies and more new projects. That's my reading of the list, and I didn't test it.

These are well-known names on each side, checked by hand on 23 December 2026:

| Has an llms.txt | No llms.txt found |
|---|---|
| React, Zod, Vite, Vitest | ESLint, Tailwind CSS, Babel, TypeScript |
| Prettier, Express, Fastify | pnpm, Playwright, Jest, Axios |
| Pydantic, PyTorch, Streamlit | NumPy, pandas, FastAPI, scikit-learn |
| Stripe, MongoDB, DuckDB, Ollama | Hugging Face |

Missing doesn't mean the project got something wrong. It's an optional file, and a model can still read the ordinary pages.

## GitHub Pages projects mostly don't have one

Documentation on GitHub Pages usually sits in a folder, like `name.github.io/project/`. I tested that folder for 784 projects, and 59 had an llms.txt. That's 8%.

If your docs are there, put the file inside your docs output so it ends up at `name.github.io/project/llms.txt`. The [spec](https://llmstxt.org/) only requires one thing in it, a heading with the project's name.

## What's inside the files

I downloaded every root file and read 726 different ones with a script.

| | Developer sites | Whole web |
|---|---|---|
| Follow the full layout (title, summary, sections with links) | 82% | 50% |
| Contain no links at all | 4% | 23% |

The "whole web" column is [Common Crawl's analysis](https://commoncrawl.org/blog/a-content-analysis-of-llms-txt-files-from-the-july-2026-crawl-archive) of 584,107 files. About two thirds of those came from a template, with the website builder Wix alone behind 41%. Developer sites look like they put more thought into theirs.

**Size is where some go wrong.** The middle file is 12 KB, roughly 3,000 tokens, which is a fair price for a table of contents. But 44 files are over 100 KB, and SourceForge's is 3.4 MB. At about four characters per token that's more than 800,000 tokens, too much for a model to read before it has even started on the question.

For the complete text there's a second file, `llms-full.txt`. Of the 701 sites with a root llms.txt, 406 publish that too.

And 14 sites publish an llms.txt while their robots.txt blocks at least one AI crawler. That can be deliberate. [Scrapy's robots.txt](https://scrapy.org/robots.txt) explains it in its comments: assistants that answer a user's question are welcome, and crawlers that collect training data aren't. If you don't remember making that choice on your own site, check the file.

## Does anything read it?

Sometimes, and it depends on who you ask about.

- **Google Search doesn't.** Its [guide to AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) says Search doesn't use the file, and that having one won't help or hurt you there.
- **Most files get no visitors.** Ahrefs found that 97% of the files in its sample had no requests at all in May 2026.
- **Coding agents do ask for it.** In the same study, Claude Code requested llms.txt more often than any AI search bot or assistant did. Only GPTBot and one indexing bot asked for it more.

That fits the split in my numbers. Someone using a coding agent wants it to find the right page of your API docs, and an index helps with that. A restaurant's website has no such reader.

## Should you add one?

Add one if you maintain documentation that people point coding agents at. It takes a few minutes, and many docs tools can do it for you:

- **Mintlify** [creates and updates it automatically](https://www.mintlify.com/docs/ai/llmstxt).
- **VitePress** has a [plugin](https://github.com/okineadev/vitepress-plugin-llms).
- **Read the Docs** [serves the file](https://docs.readthedocs.com/platform/stable/reference/llms-txt.html) if your build puts one in the output. Its page lists Sphinx and MkDocs options for generating it.

By hand, this is enough:

```markdown
# Project name

> One sentence on what it does and who it's for.

## Docs

- [Quick start](https://example.com/docs/start.md): install and first call
- [API reference](https://example.com/docs/api.md): every function

## Optional

- [Changelog](https://example.com/changelog.md): what changed in each version
```

Keep it to an index, and link to Markdown versions of your pages if you have them. Of the 726 files, 441 link to at least one.

Then check that it really works:

```bash
curl -sL https://example.com/llms.txt | head -5
```

You should see your heading. If you see `<!DOCTYPE html>`, your site is answering with an ordinary web page, and a tool that only looks at the status code will think the file is fine. More than 120 sites in this study do that.

Skip it if your site is a blog, a shop or a company page and you're hoping for better rankings. This blog has one, and I wouldn't expect anything from it in Google.

It also doesn't replace an instructions file inside your repository. That's a different job, covered in [AGENTS.md vs CLAUDE.md](/posts/agents-md-vs-claude-md/).

## How I counted

- **The list:** the 15,000 most-downloaded packages on [npm and PyPI](/posts/npm-vs-pypi-every-package/), with the homepage and docs links from their package pages. That gave 4,617 different sites.
- **When:** the sites were crawled in December 2026, and the folder checks were made on 23 December.
- **What counts:** a real text file. Web pages, empty files and copies of robots.txt served at that address were thrown out.
- **Own domain:** the main figures leave out free hosting such as GitHub Pages and Read the Docs, where one platform's setup would decide the result for hundreds of projects.
- **Read the Docs is mostly unknown.** It limited my requests, so 1,332 of its 1,466 sites gave no answer. I didn't push past that. Of the 134 that did answer, one had the file.
- **Others that refused:** 240 sites on their own domain blocked the request and 71 didn't respond. They aren't in the percentages.
- **What I could miss:** I looked at the root, `/docs/` and the first folder of each linked page. A file anywhere else counts as not found.

Every site, its result and the scripts are in [ScriptXeno/llms-txt-developer-sites](https://github.com/ScriptXeno/llms-txt-developer-sites). If yours is listed wrong or has changed since, open an issue there.

## FAQ

### What is llms.txt?

A Markdown file at the root of a website that lists its main pages with a short note on each, written for AI models. It's a proposal, not an official web standard.

### Is llms.txt the same as robots.txt?

No. robots.txt says which crawlers may visit which pages. llms.txt doesn't allow or block anything. It only points to content.

### Does llms.txt help SEO?

Not in Google. Its documentation says Search doesn't use the file.

### What's the difference between llms.txt and llms-full.txt?

llms.txt is the index, with links. llms-full.txt holds the text of the documentation itself in one file, so it can be very large.
