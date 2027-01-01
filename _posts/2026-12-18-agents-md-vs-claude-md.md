---
title: "AGENTS.md vs CLAUDE.md: What 10,000 Repos Show (Dec 2026)"
description: "AGENTS.md vs CLAUDE.md: keep AGENTS.md as the real file and import it from CLAUDE.md. Of 963 popular repos with both, 209 have one Claude skips."
author: oceanofanything
date: 2026-12-18 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [GitHub Copilot, Claude Code, ai coding tools, ai agents]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-17-agents-md-vs-claude-md-images@main/2026-12-17-agents-md-vs-claude-md.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-17-agents-md-vs-claude-md-images@main/thumb-800w.webp
  alt: "Workshop wiring diagram joining an AGENTS.md connector to a CLAUDE.md connector: 290 import, 238 symlink, 142 import plus extra lines, 84 same text, 209 not connected"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---
Use `AGENTS.md` as your one real instruction file. Keep `CLAUDE.md` only if you need Claude-only lines, and start that file with an `@AGENTS.md` import so Claude Code still loads the shared rules. In a check of 9,998 popular GitHub repositories, 963 repos have both files, and 209 of those 963 have an `AGENTS.md` that Claude Code does not load on its own at default settings.

I pulled the repo list on December 13, 2026, checked root instruction files through the GitHub GraphQL API on December 15, 2026, verified symlinks through the git trees API on December 16, 2026, and read the tool docs on December 16, 2026. You can find more guides like this in the [Claude Code hub](/claude-code/).

## TL;DR

- Keep one real file, `AGENTS.md`, at your repo root so Codex, GitHub Copilot, Cursor, and Claude Code can all read the same instructions.
- Since Claude Code v2.1.277 (released to npm on September 18, 2026), Claude Code reads `AGENTS.md` directly, but only when no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` exists in your working directory or above it.
- Out of 9,998 top GitHub repos, 2,063 have `AGENTS.md` (20.6%) and 1,242 have a root `CLAUDE.md` (12.4%). Among the 6,265 active repos, `AGENTS.md` reaches 32.2%.
- Out of 963 repos with both files, 528 (55%) have a `CLAUDE.md` that is only an `@AGENTS.md` import or a symlink. Current Claude Code no longer needs it.
- Another 209 of those 963 repos (22%) have a `CLAUDE.md` that never imports `AGENTS.md`, so Claude Code skips `AGENTS.md` by default.
- Aim for under 200 lines per file, put shared build and test commands in `AGENTS.md`, and run `/memory` inside Claude Code to verify what loaded.

## What each file is

`AGENTS.md` is an open format stewarded by the [Agentic AI Foundation under the Linux Foundation](https://agents.md/), which reports that over 60,000 open-source projects use it. It works on a nearest-file rule in nested directories, though Claude Code is still missing from the site's listed tools. `CLAUDE.md` is Anthropic's own instruction file for Claude Code.

Claude Code's behavior changed in [v2.1.277 on September 18, 2026](https://www.npmjs.com/package/@anthropic-ai/claude-code). Per the [Claude Code memory docs](https://code.claude.com/docs/en/memory), v2.1.277 and newer read `AGENTS.md` directly only when there is no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` in the current directory or any parent directory. Your personal `~/.claude/CLAUDE.md` does not block `AGENTS.md`, while a local `CLAUDE.local.md` switches `AGENTS.md` off. Before v2.1.281, some sessions on Amazon Bedrock or with telemetry disabled still read `CLAUDE.md` only.

| Tool | What it reads by default | Source |
|---|---|---|
| Claude Code | `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md`; reads `AGENTS.md` only if none exist | [Claude Code memory docs](https://code.claude.com/docs/en/memory) |
| OpenAI Codex | `AGENTS.override.md` then `AGENTS.md` per directory from root down, up to 32 KiB combined | [Codex AGENTS.md docs](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| GitHub Copilot | `AGENTS.md` anywhere (nearest wins), or a single root `CLAUDE.md` or `GEMINI.md`, plus `.github/copilot-instructions.md` | [GitHub Copilot docs](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) |
| Cursor | `AGENTS.md` (including nested files) as an alternative to `.cursor/rules` | [Cursor rules URL](https://cursor.com/docs/context/rules) |
| Gemini CLI | `GEMINI.md` by default; `context.fileName` in `settings.json` can list `["AGENTS.md", "GEMINI.md"]` | [Gemini CLI docs](https://geminicli.com/docs/cli/gemini-md/) |

One detail on the Cursor link: as of December 16, 2026, `cursor.com/docs/context/rules` redirects to `docs.grok.com`, where the page calls the product Grok Build. For how Cursor and Claude Code differ in practice, see the [Cursor vs Claude Code comparison](/posts/cursor-vs-claude-code-comparison/).

## What 10,000 repos use

Out of the 10,000 most-starred GitHub repos (where the 10,000th repo has 6,392 stars), 9,998 were still accessible on December 15, 2026. Of those, 6,265 are active, meaning not archived and pushed within 90 days of December 13, 2026. Across the active set, 36.6% ship either `AGENTS.md` or `CLAUDE.md`.

| File or folder | All 9,998 repos | Active 6,265 repos |
|---|---|---|
| `AGENTS.md` | 2,063 (20.6%) | 2,016 (32.2%) |
| `CLAUDE.md` (root) | 1,242 (12.4%) | 1,179 (18.8%) |
| `.claude/CLAUDE.md` | 52 (0.5%) | 51 (0.8%) |
| Either `AGENTS.md` or `CLAUDE.md` | 2,389 (23.9%) | 2,296 (36.6%) |
| `.claude/skills` | 630 (6.3%) | 617 (9.8%) |
| `.agents/skills` | 589 (5.9%) | 582 (9.3%) |
| `.github/copilot-instructions.md` | 387 (3.9%) | 374 (6.0%) |
| `.github/instructions` | 110 (1.1%) | 108 (1.7%) |
| `.claude/settings.json` | 283 (2.8%) | 276 (4.4%) |
| `.claude/commands` | 133 (1.3%) | 123 (2.0%) |
| `.claude/agents` | 119 (1.2%) | 113 (1.8%) |
| `.mcp.json` | 131 (1.3%) | 128 (2.0%) |
| `.cursor/rules` | 128 (1.3%) | 115 (1.8%) |
| `.cursorrules` | 40 (0.4%) | 36 (0.6%) |
| `GEMINI.md` | 80 (0.8%) | 78 (1.2%) |

A few smaller tool-specific files also appeared across all 9,998 repos: `.clinerules` in 12, `.windsurfrules` in 11, `.junie` in 9, and `.windsurf/rules` in 8. Meanwhile, 131 repos already commit a `.mcp.json` for shared servers; our guide to the [best MCP servers for Claude Code](/posts/best-mcp-servers-claude-code/) covers how teams scope those safely.

Adoption rises sharply near the top of GitHub. In the top 1,000 repos by stars, `AGENTS.md` appears in 36.4% and `CLAUDE.md` in 20.4%. In the top 100, `AGENTS.md` reaches 48% and `CLAUDE.md` sits at 22%. Looking at overlap across all 9,998 repos, 1,100 carry only `AGENTS.md` (`microsoft/vscode`, `kubernetes/kubernetes`, and `torvalds/linux`, where it is a symlink to the README), 326 carry only `CLAUDE.md` (`react/react`, `anthropics/claude-code`, `electron/electron`, `denoland/deno`), and 963 carry both (`n8n-io/n8n`, `ollama/ollama`, `huggingface/transformers`, `excalidraw/excalidraw`).

## How repos with both files connect them

Before Claude Code added native `AGENTS.md` support in September 2026, teams that wanted one source of truth had to add a `CLAUDE.md` pointer or copy. By classifying the text and symlink targets of all 963 repos that carry both files, nine distinct patterns show up.

| How the two files are wired | Repos | Share of 963 | What Claude Code loads by default |
|---|---|---|---|
| `CLAUDE.md` is only `@AGENTS.md` | 290 | 30.1% | Loads `CLAUDE.md`, then pulls in `AGENTS.md` via import |
| `CLAUDE.md` is a symlink | 238 | 24.7% | Follows the link and reads the target file on macOS and Linux |
| `CLAUDE.md` imports `AGENTS.md` plus extra lines | 142 | 14.7% | Loads both `CLAUDE.md` and `AGENTS.md` |
| `AGENTS.md` is the symlink | 58 | 6.0% | Reads `CLAUDE.md` directly (the real text usually lives there) |
| Two identical copies | 17 | 1.8% | Reads `CLAUDE.md` only, which matches `AGENTS.md` anyway |
| `AGENTS.md` is a short note pointing to `CLAUDE.md` | 9 | 0.9% | Reads `CLAUDE.md`, which holds the real rules |
| Short `CLAUDE.md` tells Claude in words to read `AGENTS.md` | 43 | 4.5% | Reads `CLAUDE.md` only; opens `AGENTS.md` only if Claude chooses to |
| Longer `CLAUDE.md` mentions `AGENTS.md` without importing it | 60 | 6.2% | Reads `CLAUDE.md` only; `AGENTS.md` is not preloaded |
| `CLAUDE.md` never mentions `AGENTS.md` | 106 | 11.0% | Reads `CLAUDE.md` only; `AGENTS.md` is ignored at startup |

Two numbers stand out here. First, 528 repos (290 plus 238, or 55%) keep a `CLAUDE.md` that acts only as a bridge. On Claude Code v2.1.277 and newer you can delete it. Leave it if someone on the team still runs an older version. Second, 209 repos (43 plus 60 plus 106, or 22%) have an `AGENTS.md` that Claude Code does not preload by default.

That does not mean those 209 repos are broken. Codex, GitHub Copilot, and Cursor still read their `AGENTS.md`. In repos like `excalidraw/excalidraw` and `firecrawl/firecrawl`, maintainers may intentionally keep separate instructions for Claude. In repos like `ollama/ollama` and `mui/material-ui`, where a short `CLAUDE.md` asks Claude in prose to read `AGENTS.md`, the [Claude Code memory docs](https://code.claude.com/docs/en/memory) note that Claude only sees `AGENTS.md` if it decides to open the file, and recommend either deleting `CLAUDE.md` or switching to an `@AGENTS.md` import.

## Which setup to use

Pick one of these four setups based on your team and tools.

If every tool on your team reads `AGENTS.md` (Claude Code v2.1.277+, Codex, Copilot, Cursor), use `AGENTS.md` alone and delete any bridge `CLAUDE.md`. Here is the typical section layout seen in popular repos:

```markdown
# AGENTS.md

## Project overview
Short summary of the repo and where main modules live.

## Commands
Build, lint, and test commands contributors run locally.

## Testing
How to run unit and integration suites before pushing.

## Code style
Formatting rules, naming conventions, and types.
```

If you need rules that only apply to Claude Code, keep shared rules in `AGENTS.md` and put Claude-specific instructions in `CLAUDE.md` starting with an `@AGENTS.md` import:

```markdown
@AGENTS.md

## Claude Code notes
- Run project checks with the commands listed above before opening a PR.
- Keep new skills in `.claude/skills/` rather than adding long rules here.
```

If anyone on your team works on Windows, avoid symlinks between `CLAUDE.md` and `AGENTS.md`. Per the Claude Code docs, Git checks out symlinks as plain text files on Windows unless `core.symlinks` is enabled, so Claude sees a one-line filename instead of your rules. Two repos in this set look exactly like that: in `apache/cassandra` and `rullerzhou-afk/clawd-on-desk`, `CLAUDE.md` is a regular file whose whole content is the text `AGENTS.md`. Use the import instead:

```markdown
@AGENTS.md
```

If you already maintain separate `CLAUDE.md` and `AGENTS.md` files and want Claude Code to load both without adding an `@AGENTS.md` import, change the setting inside Claude Code rather than duplicating text:

```text
/config > Project instructions > claude-md-and-agents-md
```

The default value for that setting is `claude-md-or-agents-md`, which stops at `CLAUDE.md` whenever one exists.

## Check your repo in a minute

You can verify whether your repository hides `AGENTS.md` from Claude Code in four quick checks:

1. Run `ls -la` and `ls -la .claude` from your repo root to spot any `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md`, and check whether any of them is a symlink.
2. Open any `CLAUDE.md` you find and check the top line. If it says `@AGENTS.md`, Claude Code loads `AGENTS.md` automatically. If it only tells Claude in plain words to read `AGENTS.md`, Claude has to spend a tool call to open it and might skip it.
3. Start Claude Code in the repo and run `/memory` to print the exact list of instruction files loaded for your session. Remember that a personal `~/.claude/CLAUDE.md` does not suppress `AGENTS.md`, whereas a repo `CLAUDE.local.md` does.
4. Run `/config` and check `Project instructions` if you want `claude-md-and-agents-md` instead of the default `claude-md-or-agents-md`.

## Adoption by language

Across the 6,265 active repos, TypeScript and Rust lead `AGENTS.md` adoption at nearly half of all active repositories, while C and PHP sit near 19%. `AGENTS.md` is ahead of `CLAUDE.md` in all 13 languages with at least 100 active repos.

| Language | Active repos | `AGENTS.md` | `CLAUDE.md` |
|---|---|---|---|
| TypeScript | 1,107 | 48.8% | 32.8% |
| Rust | 403 | 48.6% | 25.6% |
| Java | 248 | 37.5% | 16.5% |
| Swift | 110 | 37.3% | 23.6% |
| Go | 584 | 33.7% | 20.9% |
| Python | 1,150 | 33.0% | 22.3% |
| Kotlin | 114 | 32.5% | 21.1% |
| C++ | 361 | 32.4% | 13.3% |
| C# | 171 | 29.8% | 12.3% |
| JavaScript | 562 | 21.0% | 13.3% |
| PHP | 151 | 19.2% | 15.2% |
| C | 226 | 19.0% | 8.8% |
| Shell | 141 | 14.2% | 8.5% |

## How long the files are and what goes in them

When symlinks and one-line pointer files are excluded, the two formats end up roughly the same length. Across 1,994 real `AGENTS.md` files, the median is 94 lines and 826 words, with a 10th to 90th percentile spread of 17 to 307 lines. Just over one in five (20.2%) exceed 200 lines, and the longest runs to 1,791 lines.

Across 620 real `CLAUDE.md` files, the median is 106 lines and 733 words, with a 10th to 90th percentile spread of 12 to 376 lines. Nearly a quarter (24.4%) exceed 200 lines, and the longest hits 1,562 lines. Anthropic's docs recommend keeping each `CLAUDE.md` under 200 lines, and about a quarter of these run past that.

Heading counts across `AGENTS.md` files show what teams actually write down. The six most common H2 headings are Testing (195 files), Project overview (194), Commands (190), Architecture (165), Code style (126), and Pull requests (111).

## Do these files help?

Researchers have tested whether repository instruction files improve coding agent runs, and two 2026 papers point in opposite directions.

A [February 2026 study on repository context files](https://arxiv.org/abs/2602.11988) tested tasks with and without context files and found that they did not generally improve task success while raising inference cost by over 20% on average. The authors also found that repository overviews were not helpful.

A [January 2026 study of AGENTS.md](https://arxiv.org/abs/2601.20404) across 10 repos and 124 pull requests reported the opposite on speed and token efficiency: `AGENTS.md` was associated with a 28.64% lower median runtime and 16.58% fewer output tokens. They measured different things on different tasks, so I wouldn't treat either as settled. My own reading: write down the commands and rules an agent can't guess, and skip the tour of the codebase. "Project overview" is the second most common heading in the files I checked, and it's the part the February paper found didn't help.

## AGENTS.md vs skills vs copilot-instructions.md

Instruction files at the root are only part of the configuration picture. Many teams split always-on repo rules from task-specific workflows and editor-specific files.

In the 9,998 repos checked, `.claude/skills` appears in 630 repos (6.3% all, 9.8% active) and `.agents/skills` appears in 589 repos (5.9% all, 9.3% active). A skill folder holds a `SKILL.md` file that loads on demand when a task matches its description, whereas `AGENTS.md` and `CLAUDE.md` load at session start. Moving long, occasional workflows out of `AGENTS.md` into skills keeps your always-loaded context short; the [Claude Code skills guide](/posts/claude-code-skills-guide/) covers how to structure them.

`.github/copilot-instructions.md` appears in 387 repos (3.9% all, 6.0% active), and scoped `.github/instructions` files appear in 110 repos (1.1% all, 1.7% active). Because GitHub Copilot now reads `AGENTS.md` directly (nearest file wins), you only need `.github/copilot-instructions.md` for rules that should reach Copilot and nothing else.

## What's in .claude/settings.json

Alongside `CLAUDE.md`, 283 repos (2.8% of all repos, 4.4% of active repos) commit a `.claude/settings.json` file. Fetching and parsing all 283 files shows how teams configure permissions and automation in shared repositories.

Hooks appear in 138 of the 283 files: `PostToolUse` in 72, `PreToolUse` in 60, `SessionStart` in 53, `Stop` in 33, and `UserPromptSubmit` in 19. For configurations you can copy, see the [Claude Code hooks examples](/posts/claude-code-hooks-examples/).

Allow rules appear in 102 files, most often for `git` (50), `gh` (38), `ls` (28), and `grep` (23). Deny rules appear in 36 files, led by `Read` (21), `git` (13), and `rm` (9). Another 43 files set `"attribution"` explicitly.

## Method and limits

This study checked the 10,000 most-starred GitHub repositories from a list pulled on December 13, 2026 (the lowest-starred repo in the set had 6,392 stars). Two repositories were no longer accessible on December 15, 2026, leaving 9,998 analysed repos, of which 6,265 were active (not archived and pushed within 90 days of December 13, 2026).

All candidate files in the root, `.claude/`, `.github/`, and `.cursor/` directories were fetched via GitHub's GraphQL API on December 15, 2026 using exact case-sensitive filenames on each repo's default branch, and symlinks were verified via the git trees API on December 16, 2026. Wiring categories were classified by script from file contents, and I read 63 samples by hand. All 283 `.claude/settings.json` files were fetched and parsed, and a 30-repo verification against live files matched 30 of 30. The full CSV dataset (one row per repo) is public at [ScriptXeno/agent-files-study](https://github.com/ScriptXeno/agent-files-study) and archived on Zenodo under the DOI [10.5281/zenodo.25873963](https://doi.org/10.5281/zenodo.25873963). You can reuse it under CC BY 4.0 with credit.

There are real limits to keep in mind. Nested `AGENTS.md` files in subdirectories were not counted, non-default branches were excluded, popular repos are not representative of typical private codebases, and having a file in git does not prove developers actively maintain or use it.

Earlier and larger work already mapped overall adoption. An [October 2026 census of 22,854 popular active repos](https://arxiv.org/abs/2610.31715) across 13 languages found agent instructions in 26.3% of repos and noted that when both files exist, `CLAUDE.md` usually points to `AGENTS.md`. This dataset is smaller than that census; what it adds is the nine-way wiring breakdown after Claude Code added native `AGENTS.md` support in September 2026.

## FAQ

### Does Claude Code read AGENTS.md?

Yes, starting in Claude Code v2.1.277 (npm release September 18, 2026), but at default settings it only reads `AGENTS.md` if there is no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` in the current directory or above it. If a `CLAUDE.md` exists, Claude Code reads `CLAUDE.md` only unless it contains `@AGENTS.md` or you set `Project instructions` to `claude-md-and-agents-md` in `/config`.

### What is the difference between AGENTS.md and CLAUDE.md?

`AGENTS.md` is a cross-tool standard stewarded by the Agentic AI Foundation under the Linux Foundation and read by Codex, GitHub Copilot, Cursor, and Claude Code. `CLAUDE.md` is Claude Code's own instruction file, and it wins over `AGENTS.md` in Claude Code when both exist. The content is plain Markdown in either case.

### Should I use AGENTS.md or copilot-instructions.md?

Start with `AGENTS.md`. GitHub Copilot reads `AGENTS.md` anywhere in a repo with nearest-file precedence, so `AGENTS.md` covers Copilot alongside Codex, Cursor, and Claude Code. Keep `.github/copilot-instructions.md` only for rules meant exclusively for Copilot.

### What is the difference between AGENTS.md and skills?

`AGENTS.md` loads at the start of a session for every task in that directory, while skills in `.claude/skills` or `.agents/skills` use `SKILL.md` files that load only when a task matches their description. Keep short repo-wide commands in `AGENTS.md` and move longer task workflows into skills.

### What are the best practices for AGENTS.md and CLAUDE.md?

Keep one real file in `AGENTS.md`, stay under 200 lines so you do not bloat every prompt, and focus on concrete commands for building, linting, and testing rather than long repo overviews. If you also keep `CLAUDE.md`, start it with `@AGENTS.md`, use the import instead of a symlink if anyone on your team uses Windows, and verify what actually loads with `/memory`.
