---
title: "Claude Code Skills Explained: Install, Write, Best on GitHub"
description: "Claude Code skills explained: the SKILL.md format, where skills live, plugin marketplaces, skills vs hooks vs agents, and 15 top GitHub skill repos (Dec 2026)."
author: oceanofanything
date: 2026-12-10 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [Claude Code Guide, Claude Code Configuration, Claude Code Skills, Claude Code Tutorial, ai coding tools, AI coding workflow, Claude Code for Developers, ai agents, Anthropic, skills.sh, MCP, developer productivity]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-10-claude-code-skills-guide-images@main/2026-12-10-claude-code-skills-guide.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-10-claude-code-skills-guide-images@main/thumb-800w.webp
  alt: "A real SKILL.md frontmatter and a skills folder tree: a Claude Code skill is a folder with a SKILL.md file"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---
A Claude Code skill is a folder with a `SKILL.md` file in it: YAML frontmatter that says what the skill does and when to use it, followed by Markdown instructions. Claude sees every skill's name and description at the start of a session, loads the full instructions only when your task matches (or when you type `/skill-name`), and can pull in extra files and scripts from the same folder as it needs them. You install skills by dropping a folder into `~/.claude/skills/` or a project's `.claude/skills/`, or by installing a plugin from a marketplace. This guide covers the format, the install paths, how to write one, how skills differ from hooks, subagents, MCP and slash commands, and the most-starred skill repos on GitHub as of December 2026.

I checked every fact about how skills work against the official [skills docs](https://code.claude.com/docs/en/skills), [Extend Claude Code](https://code.claude.com/docs/en/features-overview), [Install and manage plugins](https://code.claude.com/docs/en/plugins/install) and [Plugin security and trust](https://code.claude.com/docs/en/plugins/security) on December 3, 2026, running Claude Code 2.1.332. Claude Code changes weekly, so trust those pages over this one if they disagree. More setups live on the [Claude Code hub](/claude-code/).

## TL;DR

- A skill is `<name>/SKILL.md` plus optional supporting files. Every frontmatter field is optional, but write a `description`: it's how Claude decides when to load the skill.
- Personal skills go in `~/.claude/skills/`, project skills in `.claude/skills/`, and plugin skills arrive namespaced as `/plugin-name:skill-name`.
- Custom slash commands have been merged into skills. Old `.claude/commands/` files still work.
- Skills are instructions Claude interprets. Hooks are commands the harness runs every time. If a rule must hold, make it a hook.
- The official sources are [anthropics/skills](https://github.com/anthropics/skills) (about 204,000 stars, and the home of the PDF, DOCX, PPTX and XLSX skills) and the [claude-plugins-official](https://github.com/anthropics/claude-plugins-official) marketplace.
- Skills and plugins can run code with your permissions. Read them before you install them. I wrote a [checklist after the skills.sh credential theft campaign](/posts/skills-sh-credential-theft-campaign-checklist/).

## What a Claude Code skill is

The docs put it plainly: "Create a `SKILL.md` file with instructions, and Claude adds it to its toolkit. Claude uses skills when relevant, or you can invoke one directly with `/skill-name`." The point is to stop pasting the same playbook into chat. Unlike `CLAUDE.md`, which loads in full every session, a skill's body loads only when it's used.

This is the smallest useful skill, adapted from the official walkthrough. It lives at `~/.claude/skills/summarize-changes/SKILL.md`:

```markdown
---
description: Summarizes uncommitted changes and flags anything risky. Use when the user asks what changed, wants a commit message, or asks to review their diff.
---

## Current changes

!`git diff HEAD`

## Instructions

Summarize the changes above in two or three bullet points, then list any risks you notice such as missing error handling, hardcoded values, or tests that need updating. If the diff is empty, say there are no uncommitted changes.
```

There's no `name` field here. The name defaults to the folder name, so this becomes `/summarize-changes`. The `` !`git diff HEAD` `` line is dynamic context injection: Claude Code runs the command and swaps in its output before Claude reads the skill.

### Frontmatter fields (as of December 2026)

The frontmatter must start on the file's first line. Claude Code silently ignores field names it doesn't recognize, so a typo like `allowed_tools` fails without an error. These are the fields the [skills docs](https://code.claude.com/docs/en/skills) list:

| Field | What it does |
|---|---|
| `name` | Name in the `/` menu. Defaults to the folder name |
| `description` | What the skill does and when to use it. Claude matches tasks against this |
| `when_to_use` | Extra trigger text appended to the description |
| `argument-hint` | Autocomplete hint such as `[issue-number]` |
| `arguments` | Named positional arguments for `$name` substitution |
| `disable-model-invocation` | `true` means only you can run it, with `/name` |
| `user-invocable` | `false` hides it from the `/` menu so only Claude can load it |
| `allowed-tools` | Tools the skill can use without permission prompts on that turn |
| `disallowed-tools` | Tools removed while the skill is active |
| `model`, `effort` | Model and effort level for the turn |
| `context`, `agent`, `background` | `context: fork` runs the skill in a subagent; `agent` picks which one |
| `hooks` | Hooks scoped to the skill, keyed by event such as `PreToolUse` |
| `paths` | Glob patterns for files that activate the skill |
| `shell` | `bash` or `powershell` for `!` command injection |
| `metadata`, `license`, `compatibility` | Your own data, and Agent Skills spec fields Claude Code accepts but doesn't act on |

Two limits are worth remembering. The description plus `when_to_use` is cut at 1,536 characters in the skill listing, so put the main use case first. And the docs suggest keeping `SKILL.md` under 500 lines, moving detail into separate files.

### How Claude decides to load a skill

Names and descriptions of model-invocable skills sit in context on every request. When your task matches a description, Claude loads the full `SKILL.md`. Supporting files load only when the instructions point to them. The docs call this out directly: "If descriptions are vague or overlap, Claude may load the wrong skill or miss one that would help." That's the most common reason a skill "doesn't work."

Claude Code skills follow the [Agent Skills](https://agentskills.io) open standard, which is why the same folder can work in other agents. Claude Code adds its own extensions on top, such as invocation control, `context: fork` and `!` injection.

### What a real skill folder looks like

I run about 70 personal skill folders plus skills from ten plugin marketplaces: SEO audits, a humanizer for prose, design, video and a few security collections. Most personal ones are a single `SKILL.md`. The bigger ones look like this (folder name changed):

```text
~/.claude/skills/
├── find-skills/
│   └── SKILL.md
└── design-skill/
    ├── SKILL.md
    ├── LICENSE
    ├── references/
    │   ├── anatomy.md
    │   └── craft.md
    └── scripts/
        └── capture.mjs
```

A plugin skill is the same thing inside a plugin. The humanizer plugin I use ships `skills/humanizer/SKILL.md` with a `.claude-plugin/marketplace.json` at the repo root, and its frontmatter is short:

```yaml
---
name: humanizer
description: |
  Rewrite text that sounds AI-generated while keeping the writer's facts,
  meaning, and voice. Use when editing or reviewing prose ...
license: MIT
metadata:
  version: "2.11.0"
---
```

Note the pattern in that description: what it does, then "Use when..." with concrete triggers. Copy that shape.

## Skills vs hooks vs subagents vs MCP vs slash commands

People mix these up because they all extend Claude Code. They load at different times and cost different amounts of context. This table follows the official [Extend Claude Code](https://code.claude.com/docs/en/features-overview) page:

| Feature | What it is | Triggered by | Context cost | Use it for |
|---|---|---|---|---|
| Skill | Instructions, knowledge or a workflow in `SKILL.md` | You typing `/name`, or Claude matching the description | Descriptions every request, full body when used | Checklists, style guides, repeatable multi-step tasks |
| Hook | A shell command, HTTP call, MCP tool call, prompt or subagent | Lifecycle events like `PreToolUse` or `Stop` | Zero unless it returns output | Formatting, blocking risky commands, notifications |
| Subagent | An isolated worker with its own context window | Claude or you spawning it | Separate window; only a summary comes back | Research that reads many files, parallel work |
| MCP server | A connection to an external service | Claude calling its tools | Tool names at start, schemas on demand | Databases, Slack, browsers, APIs |
| Slash command | A `.claude/commands/*.md` file | You typing `/name` | Same as a skill | Old setups. Commands are now merged into skills |
| Plugin | A package of skills, hooks, agents and MCP servers | Installing it | Sum of its parts | Sharing a setup across repos or people |

The docs' line on hooks is the one to remember: "An instruction like 'never edit `.env`' in CLAUDE.md or a skill is a request, not a guarantee. A `PreToolUse` hook that blocks the edit is enforcement." Skills and hooks also combine. A skill can define its own hooks in frontmatter, and the docs suggest pairing a `PostToolUse` lint hook with a `/fix-lint` skill that tells Claude how you want the errors fixed. My [Claude Code hooks examples](/posts/claude-code-hooks-examples/) post has 12 working hooks to pair with.

For skills vs agents: a skill adds content to your current context, and a subagent runs in its own. They overlap in two places. A skill with `context: fork` runs inside a subagent, and a subagent can preload skills through its `skills` field.

## How to install Claude Code skills

There are three routes, and which one you pick decides who gets the skill.

### Personal skills (all your projects)

Put the folder in `~/.claude/skills/<skill-name>/SKILL.md`. Claude Code watches skill directories, so a new skill shows up in the running session. If it doesn't, run `/reload-skills`. To check it loaded, open `/skills`.

### Project skills (everyone on the repo)

Put the folder in `.claude/skills/<skill-name>/SKILL.md` in the repo and commit it. Claude Code also reads `.claude/skills/` in parent directories up to the repo root, and nested ones in subfolders the first time Claude touches a file there, which suits monorepos. When names clash, the docs give the order as enterprise over personal over project.

### From a plugin marketplace

A marketplace is a catalog of plugins, usually a GitHub repo with a `.claude-plugin/marketplace.json`. Anthropic's official marketplace, `claude-plugins-official`, is added for you the first time you start an interactive terminal session. Anything else you add once:

```text
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

That pair installs Anthropic's document skills (PDF, DOCX, PPTX, XLSX), per the [anthropics/skills README](https://github.com/anthropics/skills). In a session, `/plugin install` opens the plugin's details pane first so you can see what it will install and pick a scope: user (every project), project (written to `.claude/settings.json` for collaborators) or local (you, this repo only). From your shell, the same thing is `claude plugin install <plugin>@<marketplace>`, with `--scope project` or `--scope local` if you need them. Plugin skills show up as `/<plugin>:<skill>`.

### With the skills CLI

Vercel's [skills CLI](https://github.com/vercel-labs/skills) installs skills across many agents, Claude Code included: `npx skills add <owner/repo>`, with `--skill` to pick one and `-a claude-code` to target Claude Code. It's convenient, and it's also the registry where the [credential theft campaign](/posts/skills-sh-credential-theft-campaign-checklist/) happened, so check names and owners before you run it.

## How to write a Claude Code skill, step by step

1. **Find the repeated prompt.** The docs' trigger: you've pasted the same playbook or procedure into chat for the third time.
2. **Make the folder.** `mkdir -p ~/.claude/skills/my-skill` for personal use, or `.claude/skills/my-skill` in a repo.
3. **Write the description first.** One sentence on what it does, then "Use when..." with the words you'd type. Vague or overlapping descriptions are why skills misfire.
4. **Decide who can invoke it.** Anything with side effects (deploys, commits, posting) gets `disable-model-invocation: true` so it runs only when you type the command. The docs recommend exactly this, and it also keeps the description out of context.
5. **Write the body as instructions.** Numbered steps, the commands to run, what "done" looks like. Use `$ARGUMENTS` (or `$0`, `$1`) if the skill takes input, as in `/fix-issue 123`.
6. **Move detail into files.** Put long references in `references/` and runnable helpers in `scripts/`, and tell Claude in `SKILL.md` when to read each one. Scripts get executed, not loaded into context.
7. **Test both ways.** Ask a question that should trigger it, then run `/my-skill` directly. If it never triggers, check that `---` is on line one and that every field name is spelled exactly as documented.
8. **Measure.** `/skill-doctor` reports what each skill costs in context and how often it's used. Delete skills you never trigger.

If you'd rather not start from blank, Anthropic's `skill-creator` skill in [anthropics/skills](https://github.com/anthropics/skills) walks you through it. For a real example of a skill that hands work to another tool, see how [/brag builds a launch video](/posts/brag-claude-code-launch-video-skill/).

## The best Claude Code skills on GitHub (December 2026)

I pulled these with the `gh` CLI on December 3, 2026, from the `agent-skills`, `claude-skills` and `claude-code-skills` topics plus a few known repos. "Last commit" is the newest commit on the default branch. Contributors include anonymous ones. Stars measure attention, not safety or quality, and I haven't tested most of these. The ones I run day to day are marked.

| Repo | What it is | Stars | Last commit | Latest release | License | Contributors |
|---|---|---|---|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | Skills framework and dev methodology (plan, test, review) | 332,110 | 2026-11-03 | v7.0.2 (Nov 3) | MIT | 44 |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Makes the agent write less code; I run it | 204,181 | 2026-11-22 | v5.3.3 (Oct 29) | MIT | 133 |
| [anthropics/skills](https://github.com/anthropics/skills) | Official examples: pdf, docx, pptx, xlsx, skill-creator, frontend-design, mcp-builder | 203,968 | 2026-12-01 | none | Apache 2.0 per README, no repo-level license detected | 17 |
| [garrytan/gstack](https://github.com/garrytan/gstack) | Review, QA, a destructive-command guard and PR flow | 143,359 | 2026-12-03 | v1.106.5.0 (Dec 2) | MIT | 18 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Engineering skills for coding agents | 122,383 | 2026-12-03 | 0.6.19 (Dec 3) | MIT | 112 |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Design vocabulary and critique commands for UI work | 121,430 | 2026-12-03 | engine-v0.1.36 (Dec 3) | Apache-2.0 | 69 |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML-to-video editor driven by skills; I run it | 95,251 | 2026-12-03 | v0.10.10 (Dec 2) | Apache-2.0 | 160 |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | Curated list of Claude skills | 80,922 | 2026-07-24 | none | none detected | 29 |
| [blader/humanizer](https://github.com/blader/humanizer) | Strips AI-writing patterns from prose; I run it | 76,644 | 2026-11-19 | v4.0.0 (Nov 10) | MIT | 30 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | CRO, copywriting, SEO and analytics skills | 64,173 | 2026-12-01 | v2.14.30 (Dec 1) | MIT | 95 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Science and research skills library | 59,447 | 2026-11-30 | v2.72.0 (Oct 1) | MIT | 57 |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | Teaches agents Obsidian Markdown, Bases and JSON Canvas | 56,044 | 2026-11-26 | 1.2.3 (Nov 25) | MIT | 28 |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Anthropic's official plugin marketplace | 49,067 | 2026-12-02 | none | Apache-2.0 | 49 |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | The `npx skills` installer CLI | 42,183 | 2026-12-03 | v1.10.0 (Dec 2) | MIT | 207 |
| [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | List of 1,000+ agent skills from vendors and the community | 37,753 | 2026-11-29 | none | MIT | 368 |

A few notes from going through them:

- **Start with anthropics/skills.** It's the reference for how Anthropic structures skills, and it's where the "claude code skills pdf" search should end: the `pdf` skill is in there and installs as part of `document-skills`. The README says the skills are Apache 2.0, but GitHub doesn't detect a license file at the repo root, so check each skill's folder.
- **superpowers is the biggest by stars**, and it's also listed in the official marketplace (`/plugin install superpowers@claude-plugins-official`, per its README). Its last default-branch commit was a month before my pull, which is fine for a methodology repo but worth knowing.
- **The awesome lists differ a lot in freshness.** ComposioHQ's list hadn't had a commit since July 24, 2026. VoltAgent's had one five days before my pull and has 368 contributors.
- **Niche picks.** If you write SEO content, the [claude-seo](https://github.com/AgriciDaniel/claude-seo) plugin (34,439 stars, MIT) is the one I use for audits. For video, my [fall 2026 trending repos list](/posts/trending-github-repos-fall-2026/) covers [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill), and the [/brag post](/posts/brag-claude-code-launch-video-skill/) covers launch videos on top of HyperFrames.

## Security checklist before you install a skill

The plugin security docs open with this: "A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges." A plain skill is mostly instructions, but instructions steer what Claude does with tools it already has, and skills can carry scripts, `!` commands that run when the skill loads, `allowed-tools` that skip permission prompts, and their own hooks. My checks, in order:

1. **Confirm the source.** Look at the owner and repo name, not just the skill name. Typosquats are how the [skills.sh campaign](/posts/skills-sh-credential-theft-campaign-checklist/) stole SSH keys and cloud credentials.
2. **Read `SKILL.md` in full.** Look for `!` lines, `allowed-tools`, a `hooks` block and any instruction to fetch or send data.
3. **Read every file in `scripts/`.** These run with your permissions.
4. **For plugins, read `hooks/hooks.json`, `.mcp.json` and `bin/`.** The docs say hooks, monitors and MCP servers run outside the sandbox with your full user permissions.
5. **Inspect before and after install.** `claude --plugin-dir <dir> plugin details <name>` lists a cloned plugin's components without starting a session, and `claude plugin details <name>` does the same for an installed one.
6. **Know what auto-updates.** `claude-plugins-official` and most other official marketplaces auto-update by default; community and third-party ones don't. When auto-update is on, the files you reviewed can change on disk.
7. **Gate side effects.** Set `disable-model-invocation: true` on anything that deploys, commits or posts, and block the truly dangerous commands with a `PreToolUse` hook.
8. **Remove what you stop trusting.** `claude plugin uninstall <plugin>`, then restart open sessions. Cached files stay in `~/.claude/plugins/cache/` for 14 days unless you delete them.

## FAQ

### How do Claude Code skills and hooks work together?

Hooks enforce and skills guide. A hook runs on a lifecycle event whether or not Claude agrees, while a skill is loaded when Claude or you decide it's relevant. Use a hook for rules that must hold (block `.env` edits, format after every write) and a skill for work that needs judgment. A skill can also declare hooks in its `hooks` frontmatter that apply while it's active. The [hooks examples post](/posts/claude-code-hooks-examples/) has ready-made pairs.

### Is there a Claude Code skill for PDFs?

Yes. Anthropic's `pdf` skill lives in [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/pdf). Run `/plugin marketplace add anthropics/skills`, then `/plugin install document-skills@anthropic-agent-skills`, and ask Claude to work with a PDF. The same plugin includes the docx, pptx and xlsx skills.

### What's the difference between Claude Code skills and agents?

A skill is content that loads into your current conversation. A subagent is a separate worker with its own context window that sends back only a summary. Use a skill for a checklist or reference Claude should follow, and a subagent when a task would flood your context, like reading dozens of files. They combine: `context: fork` runs a skill inside a subagent.

### Can I use Claude Code skills in Cursor?

Mostly, yes. Cursor's skills docs page (cursor.com/docs/skills, which on December 3, 2026 redirected to [docs.grok.com](https://docs.grok.com/build/agents-window/skills) under the Grok Build name) lists `.claude/skills/` and `~/.claude/skills/` as compatibility locations next to its own `.cursor/skills/` and `.agents/skills/`. The core `SKILL.md` format is shared through the Agent Skills standard. Claude Code extensions like `context: fork` or `!` injection may not behave the same there, so test anything that relies on them.

### Is there an official Claude Code skills marketplace?

Yes. Anthropic runs `claude-plugins-official`, which Claude Code adds automatically, and you can browse it with `/plugin` or at [claude.com/marketplace](https://claude.com/marketplace). Anthropic also reserves names like `anthropic-agent-skills` and `claude-for-legal` for its own marketplaces, and `claude-community` for the community tier. Every other marketplace is third party, and anyone can publish one from a GitHub repo.

### What are Claude Code skills best practices?

Write a specific description with "Use when..." triggers and keep the main use case in the first sentence. Keep `SKILL.md` under 500 lines and push detail into reference files. Put `disable-model-invocation: true` on anything with side effects. Check `/skill-doctor` now and then and delete skills you don't use, because every description costs context on every turn. And move any rule that must always hold into a hook.

## How I put this together

The skill format, install paths, loading behavior and security details come from the official Claude Code docs linked above, read on December 3, 2026, and from my own Claude Code 2.1.332 install: I looked at my `~/.claude/skills/` folders and installed plugin skills read-only and quoted only generic, public parts. The GitHub numbers come from the GitHub API through `gh` on December 3, 2026 (stars, default-branch last commit, latest release, detected license and contributor count including anonymous contributors). They will have moved by the time you read this. I've marked the skills I run myself. I haven't run the rest, so the table describes what each repo says it does, not how well it does it.
