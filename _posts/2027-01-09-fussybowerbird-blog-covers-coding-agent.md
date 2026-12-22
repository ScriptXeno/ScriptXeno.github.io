---
title: "FussyBowerbird: Blog Covers Your Coding Agent Draws and a Rust CLI Checks"
seo_title: "FussyBowerbird: Open-Source Blog Cover Skill for Claude Code and Codex"
description: "An open-source agent skill and Rust CLI for blog covers and share images: the agent builds each cover around one object from the post, and the CLI renders it, checks the layout and refuses repeats. No image model, no API key."
author: oceanofanything
date: 2027-01-09 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [Claude Code, ai coding tools, ai agents, open-source]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-09-fussybowerbird-blog-covers-coding-agent-images@main/2027-01-09-fussybowerbird-blog-covers-coding-agent.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-09-fussybowerbird-blog-covers-coding-agent-images@main/thumb-800w.webp
  alt: "A library card-catalogue drawer on dark green: index cards for an egg grading line, an iceberg, a station barrier and a carbon order pad, and a front card from covers.json for a travel adapter stamped ALREADY USED, beside the headline Covers that never repeat"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: github-projects
---
Ask a coding agent for a blog cover and you tend to get the same picture: a dark gradient, a glowing shape, the title in a geometric sans. Ask for ten and they start to look like one cover. Hand-made covers fail in a different way: a word runs off the edge, a label hides behind a shape, or the web font never loads and the browser quietly swaps in Arial.

**FussyBowerbird** is our answer to both. It's an open-source agent skill plus a small Rust command-line program. The skill tells Claude Code, Codex, OpenCode and other coding agents how to design a cover: take one real object from the story and build the picture around it in plain HTML and SVG. The program renders that file in headless Chrome, checks the layout, refuses an object you've already used and builds a sign-off page.

> Disclosure: we built it. FussyBowerbird is owned by [N&D Co.](https://ndcompany.in) and made with ScriptXeno. It grew out of the scripts that draw the covers on this blog, and it's MIT-licensed.
{: .prompt-info }

## What you get

- **The skill** (`SKILL.md`, 3.7 KB). It covers the one-object rule, an idea list for when the agent is stuck, and the order of work: draw, render, fix what the check reports, look at the small copy, log it.
- **The CLI** (`fussybowerbird`). It has five commands: `render`, `check`, `log`, `used` and `preview`. Prebuilt binaries cover Windows, macOS (Intel and Apple silicon) and Linux (x86-64 and ARM64).
- **A gallery of 75 designs**, each with an ID, a name, its fonts and colours, and its HTML source. Ask for "a cover in the style of FB-012" and the agent borrows that layout for a new object.

There's no image model and no API key. Every cover is an HTML file in your repo, so you can change a word next month without starting again.

## A real run, start to finish

The [project wiki](https://github.com/NDcompany/FussyBowerbird/wiki/A-real-run) records one job unedited. Claude Code ran headless on Windows 10 in a clean folder that held only our [OpenCode post](/posts/opencode-open-source-ai-agent/), the v0.1.0 binary and the skill installed from GitHub. The whole prompt was `Make a cover for posts/opencode.md.`

**Pass 1 (83 seconds).** The agent read the post and picked its object: the post's main point is bring-your-own-model with no vendor lock-in, so the cover became a universal travel adapter. It wrote `opencode.html`, with a steel socket plate, "Bring your own model" in large type, and pin sliders labelled Anthropic, OpenAI, Gemini and Ollama. Then it stopped. `fussybowerbird` wasn't on Claude Code's allow list, and nobody was there to approve the prompt, so the agent reported a draft instead of claiming a finished cover. That's the behaviour the skill asks for: nothing counts as done until the program has checked it.

**Pass 2 (39 seconds).** With the program allowed, the render came back `opencode: clean`. Then the agent looked at the 800-pixel copy, roughly the size a cover appears at on a social card:

![The first render of the OpenCode cover: the slots in the socket plate read as an angry face](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-09-fussybowerbird-blog-covers-coding-agent-images@main/agent-before.webp){: width="800" height="420" }
_First render. The check passed, but the socket holes look like a face._

Two slanted slots read as eyebrows, two more as eyes, and a round hole as a mouth. No layout check can see that. The agent moved the holes into one row and rendered again:

![The final OpenCode cover with the socket holes in one row](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-09-fussybowerbird-blog-covers-coding-agent-images@main/agent-after.webp){: width="800" height="420" }
_Second render. Same object, and the face is gone._

**Pass 3.** It logged the cover (`--object "universal travel adapter"`) and built the sign-off page. From then on, any other cover in that folder that uses a travel adapter gets refused.

Two kinds of checking happened in that run. The program checked text, fonts and repeats. The agent checked how the picture reads. You need both.

## What the check catches

The check loads the cover at its real size and measures every line of live text: where the ink sits, what's drawn on top of it and what colour lies under it. These faults fail the check (exit code 1):

| Rule | Fails when |
|---|---|
| `cut` | Words run off the picture by more than 1 px |
| `covered` | Something drawn later hides more than 10% of the words |
| `overlap` | Two pieces of text touch |
| `spill` | Words marked `data-in="label"` escape the shape with that id |
| `font` | A web font didn't load and the browser drew a fallback |
| `repeat` | Same main colours *and* same headline face as an earlier cover |

Softer problems only warn: type under about 20 px, words too close to the edge, low contrast, and more than 45 words. The report gives one line per kind of fault, so an agent can read it cheaply. Here's a real one: the first draft of this post's cover, a library card drawer.

```text
fussybowerbird: 2 to fix, 11 to look at
  FAIL covered: "station barrier" something drawn later hides about 35% of it (+1 more)
  WARN small: "Open source, MIT" 17px type will be unreadable on a card (+9 more)
```
{: .nolineno }

The index-card tabs overlapped and hid each other's labels, and the drawer front hid half the "already used" stamp. We restacked the cards and raised the small type, and the next run had nothing to fix. When a fault is on purpose, such as type meant to bleed off the edge, you mark the element with `data-bleed`, `data-covered`, `data-crosses` or `data-ignore`.

## Why "never repeats" matters

Every logged cover goes into `covers.json` with its object, fonts and main colours. `fussybowerbird used "travel adapter"` prints the cover that already used it, or `free`. The `repeat` rule catches the quieter kind of sameness: a new object drawn with an old cover's palette and headline face. On a blog, the covers sit side by side on the home page and in every tag archive. Ten covers in one style read as one cover.

## Speed, memory and tokens

We measured it on Windows 10 against a minimal [Playwright](https://playwright.dev) script that opens the same files in one browser and saves a PNG of each. That's how four of the six public cover skills we read take their screenshots. Both used the same headless Chromium build. FussyBowerbird's times include the full check and two WebP files per cover. All figures are medians of five runs, and memory is the peak of the whole process tree, browser included.

| Covers | FussyBowerbird, first run | FussyBowerbird, fonts cached | Playwright script |
|---|---|---|---|
| 1 | 1.5 s, 114 MB | 1.2 s, 119 MB | 1.3 s, 271 MB |
| 10 | 4.7 s, 159 MB | 2.7 s, 172 MB | 5.0 s, 325 MB |
| 68 | 23.2 s, 287 MB | 12.4 s, 301 MB | 23.7 s, 505 MB |

One cover takes about as long as the script. A batch takes about half the time once fonts are cached, with 40 to 58% less memory. Most of the first-run time is spent fetching web fonts, which is why the cache matters.

Agent tokens matter too. `SKILL.md` is 3.7 KB, while the six other cover skills we read run from 5.5 to 26 KB. A 68-cover report is 5 KB. The agent only looks at the image after the check is clean, so it doesn't spend image tokens on faults the program can name.

## Install

You need Chrome, Chromium or Edge.

```sh
# 1. the CLI: pick one, or download a binary from the Releases page
brew install oceanofanything/tap/fussybowerbird        # macOS and Linux
scoop bucket add ndco https://github.com/OCEANOFANYTHING/homebrew-tap
scoop install ndco/fussybowerbird                      # Windows, after the line above
cargo install --git https://github.com/NDcompany/FussyBowerbird --locked

# 2. the skill, for any agent that reads skills
npx skills add NDcompany/FussyBowerbird
```
{: .nolineno }

Claude Code can also install it as a plugin:

```text
/plugin marketplace add NDcompany/FussyBowerbird
/plugin install fussy-bowerbird@fussy-bowerbird
```
{: .nolineno }

**Allow the program before you start.** Claude Code matches permission rules against the start of a command, so add `Bash(fussybowerbird:*)` (and `PowerShell(fussybowerbird:*)` on Windows) to your allow list and keep the binary on your `PATH`. Otherwise you'll get a draft, as in pass 1 above. Then ask: *Make a cover for posts/my-post.md.*

If you'd rather keep memory low, install `chrome-headless-shell` (`npx @puppeteer/browsers install chrome-headless-shell`) and point the `CHROME` variable at it. It needs about half the memory of full Chrome.

## Limits

- The check reads live text. Words converted to outlines or baked into an image are invisible to it.
- It finds layout faults, not bad taste or a wrong number in the headline. You still look at the result.
- Web fonts need a network connection the first time each one is used.
- The contrast check samples the blended colour, so light letters on a busy pattern can warn when the real contrast is fine.

## FAQ

**Does it work without Claude Code?** Yes. The skill is a plain `SKILL.md` that Codex, OpenCode and other agents that read skills can use, and the CLI works on its own in any script or CI job. Exit codes are 0 (clean), 1 (needs fixing) and 2 (error), and `--json` gives machine-readable output.

**Can it make square or vertical images?** Yes. Pass `--size 1080x1080` (or any size) for social formats, and `--png` on `render` for a PNG at twice the size.

**Is it free for commercial use?** Yes, it's MIT-licensed. Brand marks that appear in the sample covers belong to their owners.

The code, the 75-design gallery and the wiki are at [github.com/NDcompany/FussyBowerbird](https://github.com/NDcompany/FussyBowerbird). If the check misses a fault you hit, open an issue with the HTML file. That's the fastest way to get a new rule.
