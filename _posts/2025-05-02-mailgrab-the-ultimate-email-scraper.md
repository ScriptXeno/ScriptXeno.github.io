---
title: MailGrab – The Ultimate Email Scraper That Does It All
seo_title: "MailGrab: Open-Source Python Email Scraper on GitHub"
description: "MailGrab is an open-source Python email scraper on GitHub: it finds URLs on its own, crawls them concurrently, extracts emails in bulk and saves them. Version 2.0.0 adds an MCP server for AI agents."
author: oceanofanything
date: 2025-05-02
categories: [automation, email-scraping]
tags: [email-scraper, automation, python, web-crawler, marketing, data-collection, lead-generation, mailgrab, email-harvesting, contact-extraction]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-02-mailgrab-the-ultimate-email-scraper-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-02-mailgrab-the-ultimate-email-scraper-images@main/cover-v2-800w.webp
  alt: "MailGrab, the email scraper that finds its own URLs: an @ sign drawn as a fishing hook, with the MailGrab logo"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: email-outreach
last_modified_at: 2026-12-03 12:00:00 +0530
---
## MailGrab: The Ultimate Email Scraper That Does It All

> **Update:** MailGrab v2.0.0 (September 2026) adds concurrent crawling, robots.txt compliance by default and an MCP server for AI coding agents. Read [the MailGrab v2.0.0 post](/posts/mailgrab-v2-mcp-server-ai-coding-agents/) for what changed. MailGrab is built by the author of this blog.
{: .prompt-info }

## Table of Contents

- [MailGrab: The Ultimate Email Scraper That Does It All](#mailgrab-the-ultimate-email-scraper-that-does-it-all)
  - [Table of Contents](#table-of-contents)
  - [What is MailGrab?](#what-is-mailgrab)
  - [What's New in MailGrab v2.0.0](#whats-new-in-mailgrab-v200)
  - [Why Email Scraping Matters Today](#why-email-scraping-matters-today)
  - [Key Features of MailGrab](#key-features-of-mailgrab)
    - [Auto URL Discovery](#auto-url-discovery)
    - [Bulk Email Harvesting](#bulk-email-harvesting)
    - [Automatic Data Storage](#automatic-data-storage)
  - [Who Can Benefit from MailGrab?](#who-can-benefit-from-mailgrab)
  - [Supported Platforms](#supported-platforms)
  - [Requirements Before Installation](#requirements-before-installation)
  - [How to Install MailGrab](#how-to-install-mailgrab)
    - [Windows](#windows)
    - [Linux](#linux)
    - [macOS](#macos)
  - [Step-by-Step Python 3.9 Setup for Beginners](#step-by-step-python-39-setup-for-beginners)
    - [macOS](#macos)
    - [Ubuntu/Linux](#ubuntulinux)
  - [How MailGrab Works Behind the Scenes](#how-mailgrab-works-behind-the-scenes)
  - [Best Practices for Email Scraping](#best-practices-for-email-scraping)
  - [Is It Legal to Use MailGrab?](#is-it-legal-to-use-mailgrab)
  - [Security and Privacy Considerations](#security-and-privacy-considerations)
  - [Tips to Maximize Your Scraping Results](#tips-to-maximize-your-scraping-results)
  - [MailGrab in Action: Real-World Use Cases](#mailgrab-in-action-real-world-use-cases)
  - [MailGrab Alternatives](#mailgrab-alternatives)
  - [Conclusion](#conclusion)
  - [Frequently Asked Questions](#frequently-asked-questions)

---

## What is MailGrab?

Have you ever needed to collect a bunch of email addresses from websites but didn't want to manually copy and paste them one by one? Enter **MailGrab**, your new best friend in web scraping! Built using Python, MailGrab is a powerful, multi-platform tool that automatically finds and extracts email addresses from a list of URLs, and even digs into sub-URLs to make sure nothing's missed.

---

## What's New in MailGrab v2.0.0

I shipped MailGrab v2.0.0 on September 3, 2026, and it's a bigger update than a quick note here can do justice to: concurrent crawling, robots.txt compliance by default, email de-obfuscation, structured CSV/JSON output, and an MCP server that lets AI coding agents like Claude Code, Cursor, and GitHub Copilot crawl a site and pull emails directly instead of you shelling out to the CLI by hand.

I wrote up the full technical rundown separately, including why the MCP server runs each call in its own isolated subprocess and what changed under the hood for crawling and correctness, in [a dedicated v2.0.0 post](/posts/mailgrab-v2-mcp-server-ai-coding-agents/). If you're adding MailGrab to Claude Code, our list of the [best MCP servers for Claude Code](/posts/best-mcp-servers-claude-code/) covers the other servers worth installing next to it.

---

## Why Email Scraping Matters Today

Emails are digital currency. Whether you're doing outreach, lead generation, market research, or building contact lists, having access to the right emails is crucial. **MailGrab** makes the process fast, automatic, and efficient.

---

## Key Features of MailGrab

### Auto URL Discovery

MailGrab will crawl through sub-URLs too! If the main page links to blog posts or product pages, it digs in.

### Bulk Email Harvesting

Give it a huge list of URLs and it works through all of them, using the concurrency and rate-limit settings described above so a large list doesn't overwhelm a target site.

### Automatic Data Storage

Results are stored in:

- `_emails.txt`: All collected email addresses
- `_scrappedUrls.txt`: All scanned URLs

---

## Who Can Benefit from MailGrab?

- Digital marketers expanding email lists  
- Researchers collecting contact info  
- Developers learning or building scrapers  
- Students practicing automation  
- Startups doing outreach

---

## Supported Platforms

MailGrab runs on:

- Windows  
- Linux  
- macOS

---

## Requirements Before Installation

- Python 3.9 or newer for the crawler (the [README](https://github.com/OCEANOFANYTHING/MailGrab#requirements) asks for 3.9+). The v2.0.0 MCP server needs Python 3.10 or newer, because the [`mcp` package](https://pypi.org/project/mcp/) it depends on requires 3.10+
- Internet connection
- pip3 installed

---

## How to Install MailGrab

```bash
git clone https://github.com/oceanofanything/MailGrab
cd MailGrab/install
```

The installer scripts (`install.bat` and `install.py`) live in the repo's [`install/` folder](https://github.com/OCEANOFANYTHING/MailGrab/tree/main/install), not the root, so run the commands below from there. MailGrab itself (`MailGrab.py`) sits one level up, in the repo root.

### Windows

```bash
install.bat
```

Or manually:

```bash
python -u install.py
```

### Linux

```bash
sudo python -u install.py
```

### macOS

1. Download Python 3.9: [Python 3.9 Download](https://www.python.org/downloads/release/python-390/)
2. Install it
3. Run:

```bash
sudo python -u install.py
```

---

## Step-by-Step Python 3.9 Setup for Beginners

### macOS

- Download and run Python 3.9 `.pkg` installer
- Add Python to PATH if needed

### Ubuntu/Linux

```bash
sudo apt install software-properties-common
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.9
python3.9 --version
```

---

## How MailGrab Works Behind the Scenes

MailGrab:

1. Accepts a list of URLs
2. Parses HTML and finds email patterns
3. Recursively visits sub-links
4. Stores data into simple `.txt` files

If you don't have a URL list yet, local business listings are a common source. A Google Maps scraper returns each business's website, which you can then feed to MailGrab to find addresses the listing doesn't show. Our [review of google-maps-scraper-kit](/posts/google-maps-scraper-kit-claude-code-review/) covers one such setup and the Terms of Service risk that comes with it.

---

## Best Practices for Email Scraping

- Scrape only public pages
- Avoid login-required areas
- Respect `robots.txt`
- Use throttling to avoid getting blocked

---

## Is It Legal to Use MailGrab?

Scraping public data is legal in most cases, but **how you use** that data must comply with laws like **GDPR** and **CAN-SPAM**.

---

## Security and Privacy Considerations

MailGrab is open-source and runs locally. No data is sent anywhere. You're in control.

---

## Tips to Maximize Your Scraping Results

- Use proxies if needed
- Focus on high-content domains
- Validate emails after scraping (v2.0.0 adds `--verify-mx` for this)
- Filter duplicates with Python (v2.0.0 does case-insensitive dedup for you)

Once you have a clean list, the next step is sending. Our [comparison of open-source bulk email senders](/posts/best-bulk-email-sender-free/) covers the self-hosted options, and the [BillionMail setup guide](/posts/self-host-billionmail-bulk-email-guide/) explains the SPF, DKIM, DMARC and warm-up work you need before sending at any volume. Both are part of our [open-source email outreach hub](/email-outreach/).

---

## MailGrab in Action: Real-World Use Cases

- Marketers scraping leads
- Students extracting faculty contacts
- Researchers building databases
- Startups building contact networks

---

## MailGrab Alternatives

MailGrab isn't the only open-source email scraper worth knowing about. theHarvester is a longer-established OSINT tool that pulls emails alongside subdomains and hostnames from public sources, with a much bigger security-community track record behind it. EmailHarvester takes a narrower, search-engine-only approach to one domain at a time. GHunt is a different tool altogether, built for OSINT on Google accounts rather than general web crawling.

For a fuller comparison, including how each one stacks up and who it actually fits, see [our roundup of the best email scraper projects on GitHub](/posts/best-email-scraper-projects-github/).

---

## Conclusion

If you're tired of the manual grind of email collection, MailGrab is your shortcut to automation. Whether you're doing research, marketing, or development, MailGrab's ease of use and power make it a must-have.

---

## Frequently Asked Questions

**Q1: Can MailGrab extract emails from PDFs or docs?**
No. It's only for web pages.

**Q2: What's the max number of URLs?**
No fixed limit. Break large lists into chunks for best results.

**Q3: Is MailGrab safe?**
Yes. It runs locally and doesn't share your data.

**Q4: Mobile support?**
Not at this time.

**Q5: Can I contribute to MailGrab?**
Yes! Fork it on GitHub and submit your pull requests.

**Q6: Where can I see every version and release?**
On the [MailGrab project page](https://ndcompany.in/open-source/mailgrab), which lists every release with its notes and explains how to use the tool responsibly.
