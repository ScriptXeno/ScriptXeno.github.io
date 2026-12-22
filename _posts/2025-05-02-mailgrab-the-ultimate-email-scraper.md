---
title: "MailGrab: What Our Open-Source Python Email Scraper Does, and How to Run It"
seo_title: "MailGrab: Open-Source Python Email Scraper on GitHub"
description: "MailGrab is a free, MIT-licensed Python email scraper on GitHub. What it finds, what it misses, the install that works, the flags to use, and the legal limits."
author: oceanofanything
date: 2025-05-02
categories: [automation, email-scraping]
tags: [email-scraper, python, open-source, automation]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-02-mailgrab-the-ultimate-email-scraper-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-02-mailgrab-the-ultimate-email-scraper-images@main/cover-v2-800w.webp
  alt: "MailGrab, the email scraper that finds its own URLs: an @ sign drawn as a fishing hook, with the MailGrab logo"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: email-outreach
last_modified_at: 2026-12-23 12:00:00 +0530
---

[MailGrab](https://github.com/OCEANOFANYTHING/MailGrab) is a free, MIT-licensed Python email scraper. You give it a website address. It follows the links it finds, up to a page limit you set, and saves every email address it sees along with the page it was on. It runs from the command line on Windows, Linux and macOS, and it can also run as an MCP server so an AI agent can call it.

It reads plain HTML only. It doesn't run JavaScript, open PDFs, log in to anything or search Google for you. If the addresses you want sit behind any of those, use a different tool.

I wrote MailGrab, so this isn't an independent review. Everything below was checked against the current code, including the parts that don't work well.

## Quick start

You need Git and Python 3.10 or newer.

```bash
git clone https://github.com/OCEANOFANYTHING/MailGrab
cd MailGrab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r install/requirements.txt
```

Then crawl up to 50 pages of one site, with at least a second between requests:

```bash
python MailGrab.py --url https://example.com --depth 50 --same-domain --delay 1
```

Run `python MailGrab.py` with no flags and it asks for the URL and the page limit instead.

### Install problems you may hit

- **Skip `install.py` and `install.bat` for now.** The script sends pip's output to a `log` folder that isn't in the repository. The shell can't open that path, so pip never runs, yet the script still prints "Successfully installed". Use the `pip` command above.
- **The README says Python 3.9. That's out of date for a full install.** The `mcp` package in the requirements needs 3.10. The pinned `requirements.txt` in the repo root needs 3.12, because of its NumPy version. The shorter list in `install/` is easier to satisfy.
- **`python -m MailGrab.py` fails.** The README shows it, but `-m` takes a module name, not a file name. Use `python MailGrab.py`.
- **"Internet Not Connected" when you are online.** MailGrab contacts `oceanofanything.github.io`, our GitHub Pages site, each time it starts. If your network blocks that host, or blocks ping on Windows, it stops. [No flag skips the check](https://github.com/OCEANOFANYTHING/MailGrab/wiki/FAQ-and-Troubleshooting).

## What it finds

For each page, MailGrab collects:

- addresses written in the page source
- addresses in `mailto:` links
- addresses hidden by Cloudflare's email protection, which it decodes
- addresses written like `name [at] company [dot] com`
- links to LinkedIn, X, Facebook, Instagram and contact pages, saved separately

Addresses are lowercased and de-duplicated. Obvious placeholders such as `you@example.com` are dropped.

It writes these files to the folder you run it from:

| File | What's in it |
|---|---|
| `_emails.csv` | One row per email and page, in the columns `email` and `found_on_url` |
| `_results.json` | Emails, pages visited, sources, and social and contact links |
| `_emails.txt` | A plain list with a short header |
| `_scrappedUrls.txt` | The pages it visited |
| `_MailGrabLog.txt` | A debug log of the run |

**Each run overwrites the last one** unless you add `--append` or `--resume`. Use the CSV if you plan to contact anyone, because you may have to say where you got their address.

## The flags that matter

| Flag | Default | Why you'd use it |
|---|---|---|
| `--depth` | asks you | Total pages to fetch, not link levels. 1 to 500 for one site, 1 to 200 per site with a list |
| `--same-domain` | off | Stay on one site. Without it, the crawl follows links to other sites |
| `--max-hops` | no limit | How many clicks away from the first page to go |
| `--delay` | 0 | Seconds between requests to the same domain |
| `--concurrency` | 10 | Pages fetched at once |
| `--use-sitemap` | off | Also start from the pages in `sitemap.xml` |
| `--verify-mx` | off | Drop addresses whose domain has no mail server record |
| `--resume` | off | Keep earlier results and skip pages already visited |

The [CLI reference](https://github.com/OCEANOFANYTHING/MailGrab/wiki/CLI-Reference) lists the rest.

Two settings catch people out:

- **`--same-domain` compares the exact host name.** `example.com` and `www.example.com` count as different sites. Start from the address the site really uses, or its links may be skipped.
- **The default speed is up to 10 pages at once with no delay.** That's a lot for a small site. Set `--delay 1` and a lower `--concurrency` on servers you don't own.

### Crawl a list of websites

Put one URL per line in a text file:

```bash
python MailGrab.py --input my-seeds.txt --depth 100 --quiet
```

`--quiet` prints a single JSON summary line at the end, which suits scripts.

If you don't have a list yet, business listings are a common source. A Google Maps scraper returns each business's website. Doing that breaches Google's terms, as our [review of google-maps-scraper-kit](/posts/google-maps-scraper-kit-claude-code-review/) explains.

## What it misses or gets wrong

- **Pages built with JavaScript.** MailGrab downloads the HTML and never opens a browser. If an address only appears after scripts run, it won't be found.
- **PDFs and other files.** Links to PDFs, images and archives are skipped.
- **False matches.** An image name like `logo@2x.png` looks like an email address to the pattern. `--verify-mx` removes most of these, since the "domain" doesn't exist.
- **Dead mailboxes.** `--verify-mx` checks that the domain can receive mail. It can't tell you whether that person's mailbox exists.
- **Contact forms.** Many sites publish a form and no address. There's nothing there to scrape.

SOCKS proxies need one more package: `pip install PySocks`. A proxy also doesn't cover everything. The startup check uses your normal connection.

## robots.txt: on by default, with a gap

MailGrab reads each site's `robots.txt` before fetching pages, skips what's disallowed, and follows whole-number `Crawl-delay` values. `--ignore-robots` turns that off. If the file can't be fetched, the site is treated as allowed.

The gap is in the name matching. MailGrab's default user agent starts with `Mozilla/5.0`, and Python's robots.txt parser only compares the part before the first slash. So a rule for all crawlers (`User-agent: *`) works, but a rule that names MailGrab is missed. You can fix that and identify yourself at the same time:

```bash
python MailGrab.py --url https://example.com --depth 30 --same-domain --user-agent "MailGrab/2.0 (+https://yoursite.com/contact)"
```

## Use it from Claude Code or another AI agent

The repo includes an MCP server with one tool, `crawl_website`. It stays on one domain and stops at 30 pages unless told otherwise, which is safer than the command-line defaults. To add it to Claude Code:

```bash
claude mcp add mailgrab --scope project -- python /absolute/path/to/mailgrab_mcp_server.py
```

If you installed into a virtual environment, replace `python` with the full path to that environment's Python. The [wiki page](https://github.com/OCEANOFANYTHING/MailGrab/wiki/MCP-Server) covers Claude Desktop, Cursor, Copilot and Codex.

[The MailGrab v2.0.0 post](/posts/mailgrab-v2-mcp-server-ai-coding-agents/) explains how the server works, and our list of the [best MCP servers for Claude Code](/posts/best-mcp-servers-claude-code/) covers others worth adding.

## Is it legal to scrape email addresses?

It depends on where you and the people are, what the site's terms say, and what you do next. An address being public doesn't make it free to use. This is general information, not legal advice.

- **United States (CAN-SPAM).** Commercial email needs a real postal address and a working opt-out, honoured within 10 business days. Business-to-business mail isn't exempt. Penalties run up to $53,088 per email, according to the [FTC's guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business). [The law also treats harvesting as an aggravating factor](https://www.law.cornell.edu/uscode/text/15/7704): sending unlawful mail to addresses collected automatically from a site that said it won't share them is a separate violation.
- **European Union (GDPR).** An address that identifies a person is personal data, even on a public page. If you collect it from somewhere other than that person, [Article 14](https://gdpr-info.eu/art-14-gdpr/) says you must tell them who you are, why you have it and where you got it. The deadline is one month, or your first message if that's sooner, with limited exceptions. You also need a lawful basis to hold it.
- **EU marketing email.** The [ePrivacy Directive](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02002L0058-20091219) requires prior consent before you send marketing email to individuals, with a narrow exception for existing customers. Rules for company addresses vary by country.
- **Site terms.** Many sites ban scraping in their terms. Breaking them can get you blocked or sued, whatever privacy law says.
- **robots.txt.** It's a request to crawlers, and [the standard says](https://www.rfc-editor.org/rfc/rfc9309) its rules "are not a form of access authorization". Respect it, but don't read an open robots.txt as permission to use the data.

Safer uses are auditing which addresses your own site exposes, or finding the published contact address of a few organisations you'll write to one at a time. Scraping thousands of people into a newsletter is the use most likely to break the law, and to get your domain marked as spam.

If you do have permission to email a list, our [comparison of bulk email senders](/posts/best-bulk-email-sender-free/) covers the sending side, and the [BillionMail guide](/posts/self-host-billionmail-bulk-email-guide/) explains SPF, DKIM, DMARC and warm-up.

## Should you use MailGrab or something else?

| You want to | Use |
|---|---|
| Collect addresses from websites you can name | MailGrab |
| Let an AI agent look up a site's contact address | MailGrab's MCP server |
| Research a domain from public sources, including subdomains and hosts | theHarvester |
| Scrape pages that need JavaScript | A browser automation tool such as Playwright |

MailGrab is a small project, with 11 GitHub stars as of 23 December 2026. Its latest release is v2.0.0, from September 2026, and commits since then have mostly been dependency updates. Our [roundup of email scraper projects on GitHub](/posts/best-email-scraper-projects-github/) compares it with six others.

## FAQ

### Is there a free email scraper on GitHub?

Yes, several. MailGrab is free under the MIT licence and crawls websites you choose. theHarvester is much better known and gathers addresses from public sources for security research.

### How do I scrape emails from a website with Python?

Install MailGrab with the steps above and run `python MailGrab.py --url https://example.com --depth 50 --same-domain --delay 1`. The results are in `_emails.csv`.

### Can MailGrab scrape emails from LinkedIn, Facebook or Instagram?

No. It has no login support. It only records links to those sites when it sees them on a page.

### Does MailGrab send my data anywhere?

Your results stay in local files. MailGrab does contact our GitHub Pages site at startup to check your connection, without sending it your target URLs or results. The sites you crawl see your IP address unless you use a proxy.

### How many websites can it crawl at once?

There's no limit on the number of URLs in the list. It works through them one site at a time, up to 200 pages each, and fetches up to 10 pages at once by default.

### Where can I report a bug or see releases?

Report bugs in [GitHub issues](https://github.com/OCEANOFANYTHING/MailGrab/issues). Releases are listed there and on the [MailGrab project page](https://ndcompany.in/open-source/mailgrab). More guides like this are in our [email outreach hub](/email-outreach/).
