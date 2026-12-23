---
title: "OpenCode 2 Guide: Install, Safer Defaults, Free Models and Costs"
description: "OpenCode 2 runs almost any command without asking and no longer stops at your project folder. How to install the right version, lock it down and pick a model."
author: oceanofanything
date: 2026-06-13
categories: [Vibe Coding, AI Agents, AI]
tags: [OpenCode, GitHub Copilot, Claude Code, local llm]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-06-13-opencode-open-source-ai-agent@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-06-13-opencode-open-source-ai-agent@main/cover-v2-800w.webp
  alt: "Constructivist poster for OpenCode, the open source agent that works with any model"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---

> **In short:** OpenCode is a free, MIT-licensed coding agent that works with almost any AI model, including ones running on your own computer. Two things to know before you start. The old npm package, `opencode-ai`, still installs version 1, so use `@opencode/cli`. And version 2 runs shell commands, and opens files outside your project, without asking. A few lines of config, given below, change that.
{: .prompt-tip }

OpenCode reads your code, edits files and runs commands from a plain-English request. You can use it in the terminal, as a desktop app or in the browser ([intro docs](https://opencode.ai/docs/)). The software is open source under the MIT licence, and its [GitHub repository](https://github.com/anomalyco/opencode) has more than 235,000 stars.

What you pay for, if anything, is the model behind it. That choice also decides who sees your code, so it gets its own section below.

## Install version 2, not version 1

The project now has two npm packages, and the names don't tell you which is which:

| Package | Version it installs | Downloads in one week |
| --- | --- | --- |
| [`@opencode/cli`](https://www.npmjs.com/package/@opencode/cli) | 2.6.7 | [1,106,429](https://api.npmjs.org/downloads/point/2026-12-16:2026-12-22/@opencode/cli) |
| [`opencode-ai`](https://www.npmjs.com/package/opencode-ai) | 1.19.6 | [4,023,147](https://api.npmjs.org/downloads/point/2026-12-16:2026-12-22/opencode-ai) |

The old package is still downloaded far more often, and npm shows no deprecation warning on it. Many of those downloads will be automated builds, so this isn't a count of people. But if you copied an install command from an older guide, you probably have version 1.

Any of these installs version 2 ([intro docs](https://opencode.ai/docs/)):

```bash
# macOS or Linux
curl -fsSL https://opencode.ai/v2/install | bash

# Homebrew
brew install anomalyco/tap/opencode-v2

# npm, on any system
npm install -g @opencode/cli
```

On Windows, use npm or download the program from the same page. The docs say Windows package managers aren't supported.

Then open your project folder, run `opencode`, and type `/connect` to choose a model provider.

![OpenCode in a terminal, searching a codebase for a homepage button and then asking which one to change](https://cdn.jsdelivr.net/gh/ScriptXeno/2026-06-13-opencode-open-source-ai-agent@main/opencode.webp)
_OpenCode asked to make a homepage button blue. This screenshot shows version 1._

### Moving from version 1

Both versions use the `opencode` command, so remove version 1 first if a package manager installed it. Your settings, agents and commands should carry over. Plugins won't: they [have to be rewritten](https://opencode.ai/docs/migrate-v1/) for version 2.

## Change these defaults first

Every OpenCode agent starts with one broad rule: allow everything. The only exception in that shared rule is that it asks before reading `.env` files ([permission defaults](https://opencode.ai/docs/permissions/#defaults)).

Version 1 had one more safeguard. It [asked before touching anything outside your project folder](https://opencode.ai/v1/docs/permissions/). Version 2 doesn't, and the [migration guide](https://opencode.ai/docs/migrate-v1/) says so in a warning box. If you upgraded and kept your old config, that prompt has gone unless you had set the rule yourself.

To bring it back, and to approve shell commands as well, put this in `~/.config/opencode/opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    { "action": "external_directory", "resource": "*", "effect": "ask" },
    { "action": "shell", "resource": "*", "effect": "ask" },
    { "action": "shell", "resource": "git status *", "effect": "allow" },
    { "action": "shell", "resource": "git diff *", "effect": "allow" },
    { "action": "shell", "resource": "git push *", "effect": "deny" }
  ],
  "policies": [
    { "action": "tool.use", "resource": "shell:sudo *", "effect": "deny" }
  ]
}
```

The order matters, because the last rule that matches wins. Keep the broad rules at the top and the exceptions below them.

### Four gaps to know about

- **A project can loosen your rules.** Projects can carry their own OpenCode config, and it is read after yours. Anything that must never run belongs under `policies`, because a global policy [overrides the project's settings](https://opencode.ai/docs/permissions/#policies).
- **The `.env` rule covers the read tool.** The docs list no matching check for the shell, so by their description a command such as `cat .env` is judged only by your shell rules. That is one more reason to set shell to "ask".
- **The plan agent isn't read-only.** It blocks file edits, but the [table of built-in agents](https://opencode.ai/docs/permissions/#defaults) doesn't take away its shell access. With your shell rule on "ask", you'll see each command first.
- **`--auto` skips the questions.** `opencode run --auto` [approves anything you haven't explicitly denied](https://opencode.ai/docs/cli/commands/). Use it only in a container or on a machine you can afford to lose.

The docs are frank about the limits of all this: shell commands run with your own user's access to files and the network, and working out which folders a command touches is "best effort". For code you don't trust, use a container.

## Pick a model: free, paid or local

| Option | Cost | Who receives your code |
| --- | --- | --- |
| [Local model](https://opencode.ai/docs/providers/#ollama) (Ollama, LM Studio, vLLM) | Your hardware | Nobody, if the server is on your machine |
| [Free hosted models](https://opencode.ai/docs/console/models/#free-models) | $0, "for a limited time" | OpenCode and the model's provider |
| [OpenCode Go](https://opencode.ai/docs/console/go/) | $10 a month, or $40 for Go Plus | OpenCode and the model's provider |
| [Console credits](https://opencode.ai/docs/console/billing/) | Per use, plus 4.6% + $0.31 on each top-up | OpenCode and the model's provider |
| [Your own API key](https://opencode.ai/docs/providers/) | Your provider's prices | Your provider |

### Free models: read the data terms

The free models work without an account, but their terms differ a lot. This is what OpenCode's [privacy section](https://opencode.ai/docs/console/models/#privacy) says about them:

| Free model | What happens to your data |
| --- | --- |
| DeepSeek V4.1 Flash 1214, Hy4 flash | Not kept and not used for training |
| Muse Ember 1.1 | Not used for training, kept for 30 days |
| SubQ Savant 1.4 | Not used for training, but kept and may be reviewed for misuse |
| Big Pickle, Flint 1.1 | May be used to improve the model |
| Tidepool Alpha, Iceman | Kept and used to improve the model |
| Nemotron 3.5 Lightning, Nemotron 3.5 Super VL | Logged by NVIDIA. The terms say not to submit personal or confidential data |

MiMo-V2.6-Flash is also free. The page says its team is collecting feedback, but doesn't list it among the exceptions to the no-training rule, so I'd treat it as unclear.

For client work, choose from the first row, use a paid model, or run one locally. To hide the free models completely, set `OPENCODE_DISABLE_FREE_MODELS=1`.

### Local models

Start Ollama, download a model, and OpenCode [finds it by itself](https://opencode.ai/docs/providers/#ollama):

```bash
ollama serve
ollama pull qwen3:8b
```

It then appears under `/models`, with no account needed. LM Studio and vLLM are detected too, but vLLM models [start with tools turned off](https://opencode.ai/docs/providers/#runtimes), because OpenCode can't tell whether they support them.

Don't expect hosted-model quality on ordinary hardware. I gave eight local setups the same 12 coding tasks, and the best one passed 8. The details are in [the local LLM coding test](/posts/local-llm-for-coding-tested/).

### What Go's $10 covers

Go is a monthly allowance with two brakes on it. You can use [20% of it in any five-hour window and 50% in a week](https://opencode.ai/docs/console/go/), so one long session can leave you waiting, or using a free model, until the window resets. Most of the models are open ones, plus a few smaller closed ones such as Claude Haiku 5.5 and GPT 6 Luna. How far $10 goes depends on which you pick, because each has its own monthly limit. For per-token prices, see the [OpenCode Zen cost calculator](/posts/claude-code-opencode-zen-cost-calculator/).

## Three features worth setting up

**Project instructions.** Put an `AGENTS.md` file in your repository with your build commands and rules. If there isn't one, OpenCode [reads `CLAUDE.md` instead](https://opencode.ai/docs/instructions/), so a project already set up for Claude Code works as it is. The two formats are compared in [AGENTS.md vs CLAUDE.md](/posts/agents-md-vs-claude-md/).

**A reviewer that can't edit.** Save this as `.opencode/agents/reviewer.md`, then ask OpenCode to use the reviewer. It is the example from the [agents docs](https://opencode.ai/docs/agents/), without the model line, so you can add whichever model you use:

```md
---
description: Reviews changes for correctness and regressions
mode: subagent
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: shell
    resource: "*"
    effect: deny
---

Review the current changes. List findings in severity order with file and line references.
```

**Undo, within limits.** `/undo` rolls back the last message and the files it changed. It [needs a Git repository](https://opencode.ai/docs/snapshots/), and it doesn't cover ignored files, files outside the folder you started in, or side effects such as database changes. Commit before any big request.

## OpenCode or Claude Code?

| | OpenCode 2 | Claude Code |
| --- | --- | --- |
| Models | [Many providers, plus local models](https://opencode.ai/docs/providers/) | Claude. Anthropic [doesn't support other models](https://code.claude.com/docs/en/llm-gateway) through a gateway |
| Before it runs a command | [Allowed by default](https://opencode.ai/docs/permissions/#defaults), until you add rules | [A second model reviews actions](https://code.claude.com/docs/en/permission-modes) in auto mode, the usual starting mode. Manual mode asks you |
| Instruction file | [`AGENTS.md`, then `CLAUDE.md`](https://opencode.ai/docs/instructions/) | [`CLAUDE.md`, then `AGENTS.md`](https://code.claude.com/docs/en/memory) |

Choose OpenCode if you want to switch models, run one locally, or read the source of the tool itself. Choose Claude Code if you're happy with Claude and would like more checks in place from the start. For prices per seat, see [Copilot vs Claude Code vs OpenCode for small teams](/posts/github-copilot-vs-claude-code-vs-opencode/).

## Common questions

### Is OpenCode free?

The software is. You can use it at no cost with a local model or with the free hosted models, which are temporary and often collect data. Other hosted models cost money, either through OpenCode or through your own provider.

### Can OpenCode work offline?

The model can run entirely on your machine through Ollama, LM Studio or vLLM. I haven't tested OpenCode with the network disconnected.

### Does OpenCode work with GitHub?

Yes. You can run it in GitHub Actions with `opencode run --standalone`, and the [command reference](https://opencode.ai/docs/cli/commands/) has a workflow that reviews pull requests. The `/opencode` comment command is described in the [version 1 docs](https://opencode.ai/v1/docs/github/). I didn't find a matching page for version 2.

### How do I check which version I have?

Run `opencode --version`. If the number starts with 1, remove that package and install `@opencode/cli`.

## How I checked this

I read OpenCode's documentation in its repository at version 2.6.7, the version 1 permission page, Claude Code's documentation, and the npm registry, on 23 December 2026. I didn't run OpenCode 2 for this guide, so the behaviour described here is what the documentation says, not something I measured. Defaults and free models change often, so check the linked page before relying on one.

**Correction:** an earlier version of this page included three "case studies" and some developer opinions without naming a source. I couldn't support them, so they are gone, along with a comparison table that had no references.
