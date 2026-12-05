---
title: Write For Us
layout: page
permalink: /write-for-us/
author: oceanofanything
seo_title: "Write for Us: AI, Dev Tools & Self-Hosting Guest Posts"
description: "Write for ScriptXeno: guest posts on AI coding tools, developer tools, self-hosting and automation. Topics, guidelines, how to submit, and partnership contact."
image:
  path: /assets/logo/logo.png
  alt: ScriptXeno logo
icon: fas fa-pen-nib
order: 7
---

ScriptXeno publishes hands-on guides on AI coding tools, self-hosted software, automation and developer tools. If you've built, tested or run something our readers use, we'd like to publish your guest post. Readers come mostly from Google, Bing and DuckDuckGo, looking for guides they can follow.

## Topics we want

Each topic matches one of our hubs, and accepted posts are linked from the hub page.

- **[AI coding agents and Claude Code](/claude-code/)**: Claude Code, Cursor, Codex, OpenCode, MCP servers, skills and hooks, agent reliability and security, local LLMs for coding.
- **[Self-hosted automation](/self-hosted-automation/)**: n8n, Activepieces, Node-RED, Docker setups, AI assistants you run yourself, workflow recipes with exported JSON.
- **[Email outreach and deliverability](/email-outreach/)**: self-hosted mail servers, SPF, DKIM and DMARC, bulk email tools, lead pipelines.
- **[GitHub projects](/github-projects/)**: deep dives into open-source tools, comparisons, and repos worth a developer's time.
- **Developer fundamentals**: debugging, performance, web development, DevOps and cloud, written for working developers.

## Recent guest posts

{% assign guest_posts = site.posts | where: 'guest', true %}
{% if guest_posts.size > 0 %}
<ul>
  {% for p in guest_posts limit: 10 %}
    <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
  {% endfor %}
</ul>
{% else %}
The first posts from our contributor program are on the publishing schedule now. Yours could be next.
{% endif %}

## What a good submission looks like

- **Original**: not published anywhere else, and not spun from an existing article.
- **Hands-on**: commands, configs, code, screenshots or numbers from something you actually did. Say what you tested and when.
- **At least 800 words**, 1,500+ for tutorials and comparisons.
- **Sourced**: link to the docs, repos or data behind your claims.
- **Clear structure**: short intro that answers the question, headings, and code blocks with a language tag.

We don't accept plagiarised or spun content, articles that are mainly a sales pitch, gambling, adult or pharma topics, or AI-generated text that nobody has checked.

## How to submit

1. **Pitch first** (optional but faster): email [oceanofanything@gmail.com](mailto:oceanofanything@gmail.com) with the subject `[ScriptXeno Contribution] Your topic` and two or three lines on what you'll cover.
2. **Send the article** as Markdown or a Google Doc by email, or open a pull request on [github.com/ScriptXeno/ScriptXeno.github.io](https://github.com/ScriptXeno/ScriptXeno.github.io) with your post in `_posts/` named `YYYY-MM-DD-title-of-post.md`.
3. **Include** a 2-3 sentence bio, and your website or social links if you want them in your author note.

Front matter template for pull requests:

```markdown
---
title: Your Article Title
date: YYYY-MM-DD HH:MM:SS +0530
categories: [Category1, Category2]
tags: [tag1, tag2, tag3]
description: "One or two sentences that answer what the post is about"
---

Your content here...
```

## Review and publishing

1. We reply to pitches within 2 working days.
2. We edit for house style and may ask for revisions.
3. You get a preview of the finished post before it goes live.
4. We publish on our schedule and send you the live link.

## Rights

You keep the copyright. By submitting, you give ScriptXeno a non-exclusive licence to publish and promote the article. If you republish it elsewhere, add a canonical link back to the ScriptXeno version.

## Partnerships

For commercial partnerships, email [oceanofanything@gmail.com](mailto:oceanofanything@gmail.com) with the subject `[ScriptXeno Partnership]`.

---

*Last updated: December 2026*
