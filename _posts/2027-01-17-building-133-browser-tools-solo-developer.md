---
title: "What I Learned Building 133 Browser Tools as a Solo Developer"
seo_title: "Building 133 Free Browser Tools as a Solo Developer: Lessons"
description: "A solo developer on building ToolKnit's 133 free browser tools: why an aim trainer beat the PDF tools, local PDF-to-Word with OCR, and what a $140/month site taught him."
author: henry
guest: true
date: 2027-01-17 09:00:00 +0530
categories: [Developer Platforms, tools]
tags: [indie development, browser tools, local-first, pdf to word, ocr, open-source, developer productivity, side projects]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-17-building-133-browser-tools-solo-developer-images@main/2027-01-17-building-133-browser-tools-solo-developer.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-17-building-133-browser-tools-solo-developer-images@main/thumb-800w.webp
  alt: "A vending machine whose slots hold small browser tools such as PDF to Word, an aim trainer and a QR code maker, every price tag reading free"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
I work at an interior-design company during the day. At night, I build ToolKnit, a free collection of small online tools. It now has 133 tools, from PDF conversion and image compression to JSON formatting, QR codes and an aim trainer for FPS players. The companion desktop app is MIT-licensed open source, with 92 tools across 12 categories.

> *Guest post by Henry (Zihang Dong), the solo developer behind ToolKnit. The numbers are his own, from the site's analytics and hosting bills. ScriptXeno checked the public figures (tool count, repository stars) and edited for house style only.*

> **In short:** the tool nobody planned (an aim trainer) became the most used; keeping files on the user's device cost weeks but is the product; a toolbox that is too broad gets rejected by directories; and the whole site runs on about $140 a month.
{: .prompt-tip }

Nobody asked me to build a toolbox. I started because I kept needing the same small utilities and kept landing on sites that wanted an account, a subscription or an upload before doing something trivial. So I made my own versions, one at a time. A year of evenings later, the list had quietly become a product. Here is what that taught me, including the parts that did not work.

## Small tools beat big platforms for everyday tasks

Most people do not wake up wanting a "productivity platform." They want to merge two PDFs before a meeting, shrink an image so a form accepts it, or check whether a JSON payload is valid. The job takes thirty seconds. If your tool needs onboarding, a tutorial or a pricing page before it helps, you have already lost to the search result below you.

That changed how I design every page. The tool itself is the landing page. The input is visible immediately, the main action is one obvious button, and the result appears without a detour. Explanations and FAQs go underneath, for the people who want them, instead of in front of the people who do not.

## Story one: the aim trainer I built for myself became the most-used tool

The clearest lesson came from a tool I almost did not ship. I play FPS games with a controller after work, and my aim was honestly bad. I built a tiny aim trainer (small targets appear, you click them, it tracks your speed and accuracy) mostly for myself, and put it on the site without thinking much about it.

It is now the single most-visited tool I have, ahead of every PDF converter I expected to lead. Players apparently search for exactly this, practise for a few minutes, and come back the next day. That taught me something uncomfortable: my roadmap instincts were worse than real usage data. I had spent months polishing document tools because they felt like "serious" software, while a weekend toy quietly brought in the most people. These days I check what people actually use before deciding what to build next, and I am much less embarrassed about shipping small, playful things.

## Story two: PDF to Word, and why "just upload it" was not an option

PDF to Word is my second most-used tool, and it was the hardest to build honestly. The easy version of this tool uploads your file to a server, converts it and sends it back. The problem is what people convert: contracts, invoices, resumes, scanned ID documents. Asking strangers to upload those to a one-person website felt wrong, and I would not have trusted it myself.

So the converter runs in the browser. Text-based PDFs are read locally, page by page, and rebuilt as editable Word documents. Scanned pages are harder: they need OCR, which normally means a server. I ended up packaging a local OCR engine that downloads once, stays in the browser, and recognises English and Chinese text on the user's own machine. It took far longer than the upload version would have. It also breaks in ways a server version would not: very large files strain phone memory, and complex layouts still need manual fixing afterwards.

Was it worth it? I believe so. "Your file never leaves your device" is a sentence I can say truthfully, and for a free tool asking people to process personal documents, that sentence is the product. Privacy here was not a policy page. It was an architecture decision that cost me weeks.

### What runs under the hood

The converter is assembled from a few named pieces rather than a cloud API. PDF reading uses [pdfjs-dist](https://www.npmjs.com/package/pdfjs-dist), the DOCX file is written with the [docx](https://www.npmjs.com/package/docx) library, and scanned pages go through PP-OCRv5 models running locally via [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/). The layout reconstruction on top of those pieces (reading order, columns, and deciding which tables are safe to rebuild as real Word tables) is ToolKnit's own engine, derived from the desktop app.

The core difficulty is that a PDF has no paragraphs, only glyphs with coordinates. A simplified version of the line-grouping logic at the heart of the converter looks like this:

```js
const TOL = 2.5; // points: a fraction of the font size
function groupIntoLines(items) {
  const lines = [];
  for (const item of items) {
    const y = item.transform[5]; // baseline
    let line = lines.find(l => Math.abs(l.y - y) <= TOL);
    if (!line) { line = { y, parts: [] }; lines.push(line); }
    line.parts.push(item);
  }
  return lines
    .sort((a, b) => b.y - a.y) // top of page first
    .map(l => l.parts
      .sort((a, b) => a.transform[4] - b.transform[4])
      .map(p => p.str).join(' '));
}
```

Everything after that (columns, tables, headings) is inference layered on top of grouped lines like these, and every inference can be wrong. That is why the tool reports what it rebuilt instead of claiming a perfect conversion.

## Story three: the document scanner, born from a photo of a quotation

The third story is newer. At my day job I kept seeing people photograph paper quotations and tables, then retype them into Word by hand. I built a document scanner that takes a photo, lets you align the four corners to straighten the page, cleans up the lighting, and exports an editable Word file with real tables, a searchable PDF or a cropped JPG, again entirely in the browser.

The first version was humbling. Straightening a page is geometry; reconstructing a table from a photo is guesswork. Numbers in pricing tables have to be exactly right, so I added a spot-check step where the user verifies amounts side by side before downloading. That extra step felt like friction, but it was the difference between a demo and a tool someone can trust with a real quotation. I learned that for document tools, honest verification beats confident automation.

## The failure: being rejected for building too much

Not everything worked. When I tried to list ToolKnit on AlternativeTo, a well-known software directory, it was rejected. The reason, in effect, was that a toolbox with over a hundred tools is too broad to categorise. The very thing I was proudest of, breadth, was the reason the door closed.

That stung more than I expected. I had assumed more tools automatically meant more value, and that directories and reviewers would see it the same way. They do not. A reviewer needs to answer "what is this, in one sentence?" and "a bit of everything" is a weak answer. I have not solved this. I still believe a toolbox is genuinely useful (people bookmark it and come back for different jobs) but I now understand the cost: breadth is hard to explain, hard to categorise and easy to dismiss. If I were starting again, I would still build the toolbox, but I would lead with two or three hero tools in every pitch instead of the full list.

A smaller failure sits behind that one: for months I emailed bloggers asking them to recommend the whole toolbox, and most never replied. The replies improved when I started recommending one specific tool that fit their article, and mentioning the rest only in passing. People say yes to a concrete favour, not to a catalogue.

## Open source turned users into collaborators

Releasing the desktop app under the MIT licence was the single best distribution decision I made. The repository has grown to about 3,000 stars, and the project was selected for AtomGit's G-Star programme, where it has now graduated. ToolKnit has also been recommended by FMHY, a well-known index of free resources. None of that came from advertising. I have no advertising budget; my salary covers the server, the CDN and the domain.

What open source really gave me was trust I could not have bought. People can read the code, check what the desktop app does with their files, and suggest fixes. Several improvements came from users who would never have filed a support ticket but happily opened an issue. For a free tool that asks people to process personal files, being inspectable is the whole point.

## Consistency compounds; launches do not

The usage numbers still surprise me. Over the last 27 days, the aim trainer drew about 5,150 tool-page views and PDF to Word about 3,040, roughly 5,700 and 3,400 a month at the current pace. (These are page views, not unique visitors or completed conversions.) Running the whole thing (server, CDN and domain) costs me about 1,000 yuan (roughly $140) a month out of my salary, which is exactly why the architecture stays boring: static pages, local processing, and no per-request server bill that grows with every user.

| What | Figure |
|---|---|
| Tools on the site | 133 |
| Aim trainer, last 27 days | about 5,150 tool-page views |
| PDF to Word, last 27 days | about 3,040 tool-page views |
| All tool-page views so far | more than 134,000 |
| Monthly running cost | about 1,000 yuan (roughly $140) |
| Desktop app repository | about 3,000 GitHub stars, MIT licence |

There was no launch day that made ToolKnit. There were hundreds of small evenings: one more tool, one bug fixed, one page rewritten so it loads faster and reads clearer. The site has passed 134,000 tool-page views, which is modest by internet standards and enormous to me, because almost all of it arrived through search and word of mouth.

If you are building something similar, my advice is unfashionable: pick a narrow job, make the first screen do that job, keep the user's data on the user's machine when you can, tell people honestly where your tool struggles, and ship the next small improvement before you redesign anything. Tools earn their place one saved minute at a time.

ToolKnit will stay free to use, and the desktop app will stay free and open source. If you try it and something annoys you, that message is genuinely welcome. That is how most of the 133 tools got better.

---

**About the author:** Henry (Zihang Dong) is a solo developer in China who builds [ToolKnit](https://toolknit.com/){:rel="nofollow"}, a free toolbox of 133 online tools, and its MIT-licensed desktop companion. He works in interior design by day and ships small tools at night.
