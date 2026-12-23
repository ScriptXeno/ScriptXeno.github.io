---
title: "Leaked LLM System Prompts: Which Are Real and Where to Read Them"
description: "Many leaked system prompts are public. Where to read the official ones, how accurate the leaked copies are, and what it means for your AI app."
author: moon
date: 2025-05-17
categories: [Artificial Intelligence, LLMs, news]
tags: [Claude Code, AI safety, AI news]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-17-leaked-llm-system-prompts-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-17-leaked-llm-system-prompts-images@main/cover-v2-800w.webp
  alt: "Typewritten page with black redaction bars that spell out Leaked LLM system prompts"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: github-projects
---

> **In short:** a good share of what gets called "leaked" is public. Anthropic publishes the core prompt of its Claude apps, xAI publishes Grok's, and OpenAI's and Google's coding tools are open source. In the best-known collection, 18 of the 39 Anthropic files were copied from Anthropic's own page. The real captures are fairly accurate, and they show one thing the official pages leave out: the tool instructions.
{: .prompt-tip }

A system prompt is the text an AI app sends to the model before your first message. It sets the tone, the limits, and what the model should say about itself. You don't see it in the chat window, so people extract it and post it on GitHub.

This page covers where to read those prompts, how far to trust the copies, and what they mean if you build an AI app. I compared the copies with the official text to find out.

## Which system prompts are official?

Check these first. They come from the companies themselves, so there is nothing to doubt.

| Company | What it publishes | Where |
|---|---|---|
| Anthropic | The core prompt for its Claude apps, with a dated entry for each change since July 2024 | [System prompts release notes](https://platform.claude.com/docs/en/release-notes/system-prompts) |
| xAI | Prompt templates for Grok 3, 4 and 4.1 | [xai-org/grok-prompts](https://github.com/xai-org/grok-prompts) (last updated in November 2025) |
| OpenAI | The prompt files of its Codex coding tool, not of ChatGPT | [openai/codex](https://github.com/openai/codex/tree/main/codex-rs/core) (files ending in `_prompt.md`) |
| Google | How the Gemini CLI prompt works and how to replace it, not the Gemini app's prompt | [Gemini CLI docs](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/system-prompt.md) |

Anthropic's page has two limits, and it states both. The text is one version of the core prompt, so a given chat may use another. It also doesn't apply to the API, where the developer writes the system prompt.

## Where are the leaked ones collected?

Star counts and dates are from late December 2026.

| Collection | Stars | Last update | Licence | Good for |
|---|---|---|---|---|
| [x1xhlol/system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | 145,000 | October 2026 | GPL-3.0 | Coding tools and app builders |
| [asgeirtj/system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks) | 75,000 | December 2026 | CC0 | The most current; keeps official and captured Claude prompts in separate places |
| [elder-plinius/CL4R1T4S](https://github.com/elder-plinius/CL4R1T4S) | 54,000 | December 2026 | AGPL-3.0 | Captures that other collections copy |
| [jujumilk3/leaked-system-prompts](https://github.com/jujumilk3/leaked-system-prompts) | 15,000 | September 2026 | None stated | A dated history, with a source line in most files |

The last one is the collection this page first covered in May 2025. It holds 180 prompt files, and [its README](https://github.com/jujumilk3/leaked-system-prompts#readme) asks contributors for a source that can be verified or a prompt that reproduces the result. It also asks them to leave out commercial source code, to avoid takedown notices. [Our fork](https://github.com/oceanofanything/leaked-system-prompts) keeps the May 2025 snapshot.

To search a whole collection with a model, [Gitingest turns a repo into one text file](/posts/all-about-gitingest/).

## How accurate are the leaked prompts?

Because Anthropic publishes its text, its prompts can be checked. I took the 39 files in the jujumilk3 collection whose names start with `anthropic` and read where each came from.

| Source given in the file | Files |
|---|---|
| Anthropic's own documentation | 18 |
| The CL4R1T4S collection | 11 |
| Posts on X, other repos, or no clear source | 10 |

So 18 of the 39 aren't leaks at all.

I then compared nine extracted prompts with the text Anthropic published for the same model and release. The score is the share of the official text's eight-word phrases that also appear in the capture.

| Captured prompt | Official text found in it | Length compared with the official text |
|---|---|---|
| Claude 4 (May 2025) | 95% | 5.7 times |
| Claude Sonnet 3.7 (February 2025) | 90% | 1.1 times |
| Claude Opus 4.5 (November 2025) | 86% | 5.7 times |
| Claude Opus 4.6 (February 2026) | 83% | 5.2 times |
| Claude Sonnet 4.5 (September 2025) | 82% | 6.5 times |
| Claude Opus 4.1 (August 2025) | 82% | 3.1 times |
| Claude Sonnet 3.7 (May 2025) | 81% | 4.9 times |
| Claude Fable 5 (June 2026) | 77% | 5.2 times |
| Claude Opus 4.7 (April 2026) | 73% | 5.9 times |

Long word-for-word matches like these mean the captures are real, not made up by a model asked to "reveal its instructions". A missing phrase doesn't prove a bad copy either, since the app may have been running another version that day.

The length column matters more. Most captures are three to six times longer than the official text, and the extra part covers tools: when to search the web, how to create files, when to show images, how to build artifacts. [Simon Willison made the same point](https://simonwillison.net/2025/May/25/claude-4-system-prompt/) about Claude 4. The published prompts leave out the tool descriptions, and the leaked ones fill that gap.

I can't check that extra part, because there is no official text to compare it with. I also can't score prompts from companies that publish nothing, such as those behind most of the smaller apps in these collections.

## How long are system prompts now?

They have grown a lot. These are word counts of the first version Anthropic published for each Opus model, all from [the same page](https://platform.claude.com/docs/en/release-notes/system-prompts).

| Model | First published | Words |
|---|---|---|
| Claude Opus 3 | July 2024 | 353 |
| Claude Opus 4 | May 2025 | 1,708 |
| Claude Opus 4.1 | August 2025 | 2,881 |
| Claude Opus 4.5 | November 2025 | 2,363 |
| Claude Opus 4.6 | February 2026 | 2,810 |
| Claude Opus 4.7 | April 2026 | 3,667 |
| Claude Opus 4.8 | May 2026 | 3,337 |
| Claude Opus 5 | July 2026 | 3,216 |
| Claude Opus 5.5 | September 2026 | 4,108 |
| Claude Opus 5.6 | December 2026 | 6,416 |

That is 18 times longer in two and a half years. The shortest on the page is Claude Haiku 3, at 117 words. The longest first version I counted is Claude Sonnet 5.6, at 7,330.

It doesn't grow every time. Opus 4.5, 4.8 and 5 each started shorter than the model before.

## What do the prompts tell the model to do?

Much of it is plain product writing. These rules are paraphrased from the published Claude Opus 5.6 prompt:

- **Formatting:** write normal prose, and use lists only when asked or when the content needs them.
- **Questions:** ask no more than one per reply, and try to answer an unclear request first.
- **Word limits:** aim for about 70% of a maximum, because replies come out longer than the model expects.
- **Arithmetic:** think before giving a result, even if the person wants only the answer.
- **Attachments:** check that a file is really there, since people forget to upload it.
- **Money and law:** give the facts someone needs to decide, not a confident recommendation.
- **Pricing and account questions:** say it doesn't know, and point to the support site.

The rest covers safety, health, wellbeing, politics, and how to handle mistakes and criticism.

If you write prompts yourself, the word limit rule is worth copying. It names a known weakness and gives the model a number to correct for it. "Be concise" does neither.

## What if you build an AI app?

Assume your system prompt will be read. OWASP lists [system prompt leakage](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/) among its top risks for LLM applications, and its advice is direct: don't treat the prompt as a secret, and don't use it as a security control.

In practice:

1. **Keep credentials out of it.** API keys, database names and internal addresses belong in your server code.
2. **Enforce permissions in code.** "Only admins may see this" is a request to a model. An access check on the server is a rule.
3. **Check input and output outside the model**, so one clever message can't switch the check off.
4. **Write it as if it were public.** If a line would embarrass you on GitHub, change it.

A leaked prompt does more harm when the app can act on your behalf. Our [OpenClaw security article](/posts/why-openclaw-is-dengerous/) covers that case. If you want full control of the prompt, [run a model on your own machine](/posts/local-llm-for-coding-tested/) and write it yourself.

## Frequently asked questions

**Are leaked system prompts real?**
The Claude ones I could test are. Nine captures contained 73% to 95% of the official text, word for word. For companies that publish nothing, look for a source line and for two captures that agree.

**Are the prompts in these collections still in use?**
Many aren't. Apps change their prompts often, and [older Claude models have been retired](https://platform.claude.com/docs/en/about-claude/model-deprecations). Check the date in the file name.

**Does Anthropic publish Claude's full system prompt?**
It publishes the core prompt for its apps. Tool descriptions aren't included.

**Is the ChatGPT system prompt public?**
I didn't find an official page for it. The ChatGPT prompts in these collections are captures. OpenAI does publish the prompt files of Codex, its coding tool.

**Can I reuse a leaked prompt in my own product?**
Read it for ideas, but don't paste it in. A licence on a collection covers what its maintainer can license, and that may not include another company's text. Ask a lawyer if it matters to your business.

**Does a leaked prompt make an AI easier to attack?**
It shows an attacker which rules exist. That is why OWASP says the real controls should sit outside the model.

## How I checked this

- I read the prompts on Anthropic's page and counted words by splitting the text on spaces. Counts include two or three words of page formatting. I left out Claude Sonnet 3.5 and Haiku 3.5, because some of their entries hold two versions of the prompt.
- For the comparison, I removed links and punctuation, ignored capital letters, and matched runs of eight words. Claude 4 was compared with the Sonnet 4 text.
- The 180 files are the Markdown files in the collection, without its README.
- I didn't extract any prompts myself, and I didn't test prompts from OpenAI, Google, xAI or Perplexity for accuracy.
- Claude helped with the comparison script and the writing. It is Anthropic's model, and Anthropic's prompts are the main subject here, so I've linked the sources for you to check.

> **Correction:** an earlier version of this page presented several lines as quotes from Claude's prompts. When I searched for them, some weren't in the leaked files or in Anthropic's published text. It also called the collection's maintainer a whistleblower and made claims about regulation and encrypted prompts without a source. All of that is gone.
{: .prompt-info }
