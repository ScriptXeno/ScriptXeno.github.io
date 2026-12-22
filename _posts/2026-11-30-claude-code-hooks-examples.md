---
title: "Claude Code Hooks Examples: 15 to Copy, Windows Included"
description: "15 Claude Code hooks examples to copy: formatting, rm and secret guards, test gates, alerts. With Windows test results, all 35 events and exit codes."
author: oceanofanything
date: 2026-11-30 23:10:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [Claude Code, ai coding tools, automation, developer productivity]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-11-30-claude-code-hooks-examples-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-11-30-claude-code-hooks-examples-images@main/cover-v2-800w.webp
  alt: "The six Claude Code hook events most people use first; exit code 2 blocks UserPromptSubmit, PreToolUse and Stop"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
last_modified_at: 2026-12-23 12:00:00 +0530
---
Claude Code hooks are shell commands (or HTTP calls, MCP tools, prompts or agents) that Claude Code runs for you at fixed points in a session: before a tool call, after a file edit, when Claude needs your input, when it finishes a turn. You define them in `settings.json`, and because the harness runs them rather than the model, they fire every time instead of whenever Claude remembers to. This guide covers every hook event as of December 2026, a minimal setup, 15 examples (several from my own daily setup on Windows) and the fixes for hooks that don't fire.

Everything factual below was checked against the official [hooks reference](https://code.claude.com/docs/en/hooks) and [hooks guide](https://code.claude.com/docs/en/hooks-guide) on December 23, 2026. Claude Code ships changes weekly, so check those pages if something here doesn't match your version.

On the same day the scripts below were run by themselves on Windows 10 with Git Bash, Windows PowerShell 5.1, Node 24 and Python, feeding each one the JSON the docs say it gets. That turned up bugs in examples 3, 4, 5 and 10, now fixed. Some limits: this PC has no `jq`, so the `jq` commands ran against a small stand-in; the plugin hooks in examples 7 to 9 ran with stand-in scripts; example 12 needs a live model, so it wasn't run; and matchers, `if` filters and `async` come from the docs, not from these tests. For more Claude Code setups, see the [Claude Code hub](/claude-code/).

## TL;DR

- Hooks live under a `"hooks"` key in `~/.claude/settings.json` (all projects), `.claude/settings.json` (one project, shareable) or `.claude/settings.local.json` (one project, private). Plugins, skills and subagents can ship them too.
- There are 35 hook events. The ones most people need are `PreToolUse`, `PostToolUse`, `Notification`, `Stop`, `SessionStart` and `UserPromptSubmit`.
- Exit code 0 means success, exit 2 blocks (on events that can block), and any other code is normally a non-blocking error. So exit 1 doesn't stop a tool call unless you set `"onFailure": "block"` on the hook.
- On Windows, shell-form hooks run in Git Bash if it's installed and in PowerShell if it isn't. Set `"shell": "powershell"` or use exec form (`"args": [...]`) to stop guessing.
- Hooks run with your full user permissions. Read every hook a plugin or repo brings before you enable it.

## Every Claude Code hook event

The "Can block" column follows the docs' [exit code 2 table](https://code.claude.com/docs/en/hooks#exit-code-2-behavior-per-event). "Typical use" is my summary.

| Event | When it fires | Can block? | Typical use |
| --- | --- | --- | --- |
| `SessionStart` | A session begins, resumes, clears, compacts or forks | No | Load branch info or reminders into context |
| `Setup` | `--init-only`, or `--init`/`--maintenance` in `-p` mode | No | One-time CI preparation |
| `UserPromptSubmit` | A prompt is submitted (by you, a scheduled task or a background subagent), before Claude sees it | Yes | Add context, reject prompts |
| `UserPromptExpansion` | A typed command expands into a prompt | Yes | Gate specific slash commands |
| `PreSkillShellCommand` | Before a skill's injected shell command runs | Yes | Vet commands inside skills |
| `PreToolUse` | Before a tool call runs | Yes | Block dangerous commands, rewrite input |
| `PermissionRequest` | A tool call needs a permission decision | Via JSON only | Auto-approve or deny prompts |
| `PermissionDenied` | Auto mode denies a tool call | No | Tell the model it may retry |
| `PostToolUse` | After a tool call succeeds | No (stderr goes to Claude) | Format, lint, test |
| `PostToolUseFailure` | After a tool call fails | No | Log failures |
| `PostToolBatch` | After a batch of parallel tool calls resolves | Yes | Stop the loop before the next model call |
| `Notification` | Claude Code sends a notification | No | Desktop alerts |
| `MessageDisplay` | While assistant text is displayed | No | Change what you see on screen |
| `SubagentStart` | A subagent is spawned | No | Inject rules into the subagent |
| `SubagentStop` | A subagent finishes | Yes | Make a subagent keep going |
| `TaskCreated` | A task is created via `TaskCreate` | Yes | Validate tasks |
| `TaskCompleted` | A task is marked complete | Yes | Run tests before a task closes |
| `Stop` | Claude finishes responding | Yes | Quality gates, "did you save notes?" |
| `StopFailure` | The turn ends on an API error | No | Alert on rate limits |
| `Interrupt` | An interrupt, such as `Esc`, ends the main turn (v2.1.335+) | No | Log or clean up after a stopped turn |
| `TeammateIdle` | An agent team teammate is about to go idle | Yes | Keep a teammate working |
| `InstructionsLoaded` | A CLAUDE.md or `.claude/rules/*.md` file loads | No | Audit which instructions loaded |
| `ConfigChange` | A config file changes mid-session | Yes (not policy settings) | Log or block settings edits |
| `CwdChanged` | The working directory changes | No | Reload direnv |
| `DirectoryAdded` | A directory is added with `/add-dir` | No | Set up the new repo |
| `FileChanged` | A watched file changes on disk | No | React to `.env` edits |
| `WorktreeCreate` | A worktree is being created | Yes (any non-zero exit) | Replace default git worktree logic |
| `WorktreeRemove` | A hook-created worktree is removed | Yes (any non-zero exit, if the folder still exists) | Clean up |
| `PreCompact` | Before context compaction | Yes | Steer the compaction summary |
| `PostCompact` | After compaction | No | Logging |
| `PreModelSwitch` | Before a requested model switch | Yes | Stop expensive model switches |
| `PostModelSwitch` | After the model changes | No | Add context for the new model |
| `Elicitation` | An MCP server asks for user input | Yes | Answer or decline MCP forms |
| `ElicitationResult` | After you answer an MCP elicitation | Yes | Check the response |
| `SessionEnd` | The session ends | No | Cleanup (1.5-second budget by default) |

### Which hooks popular projects use

In December 2026 we checked the 10,000 most-starred GitHub repositories. Claude Code files turned up in 1,366 of them, and 138 commit at least one hook in `.claude/settings.json`:

| Event | Repositories |
| --- | --- |
| `PostToolUse` | 72 |
| `PreToolUse` | 60 |
| `SessionStart` | 53 |
| `Stop` | 33 |
| `UserPromptSubmit` | 19 |

Every other event appears in seven repositories or fewer. If you only learn two, learn `PostToolUse` and `PreToolUse`: format after an edit, and check before a command.

## Quick start: your first hook in two minutes

A hook config has three levels: the event, a matcher group that filters it, and one or more handlers. Here is a minimal `Stop` hook that appends a line to a log every time Claude finishes a turn. It works on macOS, Linux and Windows with Git Bash installed:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "echo \"$(date) turn finished\" >> ~/claude-stops.log"
          }
        ]
      }
    ]
  }
}
```

Put it in `~/.claude/settings.json`. If the file already has a `"hooks"` object, add `"Stop"` next to the existing events instead of replacing it. Type `/hooks` in Claude Code to confirm it's listed (the menu is read-only and shows where each hook comes from). Edits are normally picked up by the file watcher, so you rarely need a restart.

Your hook gets its input as JSON on stdin: `session_id`, `transcript_path`, `cwd`, `hook_event_name`, plus event fields such as `tool_name` and `tool_input`. Matchers come in two kinds. A value made only of letters, digits, `_`, `-`, spaces, `,` and `|` is an exact name or list (`Edit|Write`). Anything else is an unanchored JavaScript regex, so `Edit.*` also matches `NotebookEdit`. Omit the matcher or use `"*"` to match everything.

## 15 Claude Code hooks examples

### 1. Get a notification when Claude needs you

The `Notification` event fires on types like `permission_prompt` (a prompt has waited about six seconds) and `idle_prompt` (Claude finished about 60 seconds ago and you haven't typed). The docs' Windows version opens a message box:

```json
{
  "hooks": {
    "Notification": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "powershell.exe -Command \"[System.Reflection.Assembly]::LoadWithPartialName('System.Windows.Forms'); [System.Windows.Forms.MessageBox]::Show('Claude Code needs your attention', 'Claude Code')\""
          }
        ]
      }
    ]
  }
}
```

**Windows note:** the dialog can open behind your terminal, and the hook keeps running until you click OK. The empty matcher fires on every notification type, so use `permission_prompt|idle_prompt` if you only want those two. If you use Windows Terminal, a quieter option is the `terminalSequence` output field, which lets Claude Code emit an OSC 9 notification for you (the docs list Windows Terminal among the supported terminals). This one-liner prints the right JSON:

```powershell
$seq = "$([char]27)]9;Claude Code needs your attention$([char]7)"
@{ terminalSequence = $seq } | ConvertTo-Json -Compress
```

Save it as a `.ps1` and call it with the exec-form pattern shown in example 4. It only works in interactive sessions.

### 2. Auto-format every file Claude edits

`PostToolUse` with an `Edit|Write` matcher runs after each file edit. The official example pipes the path to Prettier:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "f=$(jq -r '.tool_input.file_path') && npx prettier --write --ignore-unknown \"$f\""
          }
        ]
      }
    ]
  }
}
```

It needs `jq`, which Git Bash doesn't include. Without it the hook fails with exit 127 and nothing gets formatted. This command does the same job with Node:

```bash
f=$(node -p "JSON.parse(require('fs').readFileSync(0, 'utf8')).tool_input.file_path") && npx prettier --write --ignore-unknown "$f"
```

The hook only sees Claude's `Edit` and `Write` tools. If a shell command rewrites the file, use a `FileChanged` hook.

### 3. Block edits to `.env` and lock files

Exit code 2 from a `PreToolUse` hook blocks the call and sends your stderr to Claude, so it can change approach. Save as `.claude/hooks/protect-files.sh`:

```bash
#!/bin/bash
INPUT=$(cat)
# Exit 2 if jq is missing or can't read the input, so the guard fails closed
FILE_PATH=$(echo "$INPUT" | jq -er '.tool_input.file_path // ""') || { echo "Blocked: can't read hook input" >&2; exit 2; }
FILE_PATH="${FILE_PATH//\\//}"   # normalize Windows backslashes

for pattern in ".env" "package-lock.json" ".git/"; do
  if [[ "$FILE_PATH" == *"$pattern"* ]]; then
    echo "Blocked: $FILE_PATH matches protected pattern '$pattern'" >&2
    exit 2
  fi
done
exit 0
```

Register it under `PreToolUse` with matcher `Edit|Write` and `"command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/protect-files.sh"`. Claude can still touch those files through shell commands, so pair this with `Edit(...)` deny rules in `permissions.deny`.

### 4. Block `rm -rf` and `Remove-Item -Recurse` on Windows

This one shows two features at once. The `if` field uses permission-rule syntax so the script only spawns for matching commands, and exec form (`args`) runs PowerShell with no shell quoting at all:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash|PowerShell",
        "hooks": [
          {
            "type": "command",
            "if": "Bash(rm *)",
            "command": "powershell.exe",
            "args": ["-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.ps1"]
          },
          {
            "type": "command",
            "if": "PowerShell(Remove-Item *)",
            "command": "powershell.exe",
            "args": ["-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.ps1"]
          }
        ]
      }
    ]
  }
}
```

```powershell
# .claude/hooks/block-rm.ps1
$ErrorActionPreference = 'Stop'
$callInput = [Console]::In.ReadToEnd() | ConvertFrom-Json
$command = $callInput.tool_input.command
if ($callInput.tool_name -eq 'PowerShell') {
  $pattern = '\b(Remove-Item|rm|ri|rd|rmdir|del|erase)\b[^;&|\n]*\s-r[a-z]*(\s|:|$)'
} else {
  $pattern = '\brm\b[^;&|\n]*\s(-[a-z]*r[a-z]*|--recursive)(\s|$)'
}
if ($command -match $pattern) {
  @{ hookSpecificOutput = @{
      hookEventName = "PreToolUse"
      permissionDecision = "deny"
      permissionDecisionReason = "Recursive delete blocked by hook" } } | ConvertTo-Json
}
exit 0
```

The script blocks any recursive delete, including `rm -fr`, `rm -r -f`, `Remove-Item -r` and PowerShell aliases such as `ri`. An earlier version of this post matched only the exact text `rm -rf` and `Remove-Item ... -Recurse`, so replace it if you copied it. Add `"onFailure": "block"` to both handlers (Claude Code v2.1.295 or later), or a wrong script path lets the delete through.

One `if` holds exactly one rule, which is why each tool gets its own handler. The docs call `if` best-effort, so use permission deny rules when you need a hard guarantee.

### 5. Re-inject project context after compaction

Compaction can drop details. A `SessionStart` hook with the `compact` matcher runs after every compaction, and its plain stdout goes straight into Claude's context:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "compact",
        "hooks": [
          { "type": "command", "command": "echo 'Reminder: use Bun, not npm. Run bun test before committing.'; git log --oneline -5 || true" }
        ]
      }
    ]
  }
}
```

For rules that never change, CLAUDE.md is simpler. Use this for things that change, like recent commits.

### 6. My daily driver: a Stop hook that makes Claude save its notes

This is the only hook in my global settings, and it runs on every session on my Windows machine. I keep project notes in a plain Markdown folder that several coding agents share. Agents forget to update it, so the `Stop` hook counts how much work happened since the last write to that folder. Past a threshold, it blocks the stop once and tells Claude to save decisions and next steps or say nothing needs saving. The same script first copies Claude Code's plan files from `~/.claude/plans/` into my notes, inside its own `try`, so a plan never gets lost and a failed copy never blocks anything.

The config, with my paths made generic:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "py -3 \"C:/Users/you/.claude/hooks/memory_nudge.py\"",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

And a trimmed version of the script, which I tested before publishing:

```python
# ~/.claude/hooks/memory_nudge.py
import json, os, re, sys

THRESHOLD = 6          # how much unsaved work before the nudge fires
NOTES = "/notes/"      # any tool call that mentions this folder counts as a save
STATE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state")
WORK = re.compile(r'"name":\s*"(Edit|Write|WebSearch|WebFetch)"')


def unsaved_work(transcript, after):
    count, last = 0, 0
    with open(transcript, encoding="utf-8", errors="replace") as f:
        for last, line in enumerate(f, 1):
            if '"tool_use"' not in line:
                continue
            if NOTES in line.replace("\\\\", "/"):
                count = 0                      # a save resets the counter
            elif last > after and WORK.search(line):
                count += 1
    return count, last


def main():
    event = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    if event.get("stop_hook_active"):
        return                                 # never block twice in a row
    path = event.get("transcript_path")
    if not path or not os.path.exists(path):
        return
    sid = re.sub(r"[^\w-]", "_", event.get("session_id", "x"))
    state = os.path.join(STATE_DIR, sid + ".json")
    try:
        after = json.load(open(state)).get("nudged_at", 0)
    except (OSError, ValueError):
        after = 0
    count, last = unsaved_work(path, after)
    if count < THRESHOLD:
        return
    os.makedirs(STATE_DIR, exist_ok=True)
    json.dump({"nudged_at": last}, open(state, "w"))
    print(json.dumps({"decision": "block", "reason": (
        "Save anything durable from this session to ~/notes "
        "(decisions, gotchas, next steps), or say in one line "
        "that nothing needs saving.")}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass                                   # fail open
```

What I learned running it:

- Check `stop_hook_active`. It's `true` when Claude is already continuing because of a Stop hook, and without the check you get a loop. Claude Code overrides the hook after eight blocks in a row (raise it with `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`), but the count resets every time Claude calls a tool, so a loop where Claude keeps working can run much longer and cost real money. My [runaway cost checklist](/posts/ai-agent-runaway-cost-controls-checklist/) covers that failure mode.
- Block with JSON on exit 0, not exit 2. On `Stop`, if stdout is blank and stderr mentions `No such file`, Claude Code assumes a missing script and treats exit 2 as non-blocking. A `decision: "block"` with a `reason` can't be misread.
- Fail open. The whole `main()` sits in a `try`, because a bug in a note-taking hook should never trap a session.
- On Windows, `py -3` finds the installed Python 3 from Git Bash or PowerShell alike. Forward slashes avoid escaping backslashes twice (once for JSON, once for Bash). Reading stdin as bytes and decoding UTF-8 means a non-ASCII path doesn't depend on Windows' default code page.
- The transcript can lag. The docs say `transcript_path` may not include the latest messages yet, which is fine for counting earlier work. For the final reply, read `last_assistant_message` from the Stop input.

You can also write this in exec form, which skips shell quoting: `"command": "py", "args": ["-3", "C:/Users/you/.claude/hooks/memory_nudge.py"]`.

### 7. Inject rules into every subagent

I didn't write this one. A coding-style plugin I use registers a `SubagentStart` hook, and every subagent I spawn starts with the plugin's rules already in its context. `SubagentStart` can't block, but it can return `additionalContext`:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "SubagentStart",
    "additionalContext": "Follow the project's security guidelines for this task"
  }
}
```

That JSON is the hook's output, not its config. The simplest hook saves it to a file and prints it with `cat`. One exception: for the built-in `web-fetch` subagent, only hooks from managed settings run.

The plugin pairs it with `SessionStart` and `UserPromptSubmit` hooks, each with a 5-second `timeout` and a `statusMessage`, so the spinner says what's loading instead of pausing silently.

### 8. Run a plugin script the Windows-safe way

An SEO plugin I run validates structured data after every `Edit|Write`. Its hook uses exec form with `node` as the command, and `node` then launches a Python script. That pattern is deliberate. The docs note that on Windows, exec form needs a real executable, and the `.cmd` and `.bat` shims in `node_modules/.bin` aren't one. `node.exe` is, so this works on every OS:

```json
{
  "type": "command",
  "command": "node",
  "args": ["${CLAUDE_PLUGIN_ROOT}/scripts/format.js", "--fix"]
}
```

Path placeholders such as `${CLAUDE_PLUGIN_ROOT}` and `${CLAUDE_PROJECT_DIR}` are substituted into each argument as plain strings, so spaces in paths need no quoting.

### 9. Fire only on `git push` with `if`

A security plugin I use suggests a scan after you push. It hangs several handlers off one `PostToolUse` Bash matcher and filters each with `if`:

```json
{
  "matcher": "Bash",
  "hooks": [
    {
      "type": "command",
      "command": "sh \"${CLAUDE_PLUGIN_ROOT}/hooks/hooks.sh\" tip push || true",
      "if": "Bash(git push *)",
      "timeout": 5
    }
  ]
}
```

The `|| true` is worth noticing. It forces exit 0, so the script can only influence Claude through JSON output, never by an accidental exit 2. The same plugin sets `"onFailure": "continue"` on a `PermissionRequest` hook so a crash never blocks you, and marks its metrics hook `"async": true` so it never slows a turn.

### 10. Run tests in the background

`"async": true` starts the hook and lets Claude keep working. Its `additionalContext` arrives on the next turn. Async hooks can't block, and `timeout` isn't enforced on them.

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "\"${CLAUDE_PROJECT_DIR}\"/.claude/hooks/run-tests-async.sh",
            "async": true
          }
        ]
      }
    ]
  }
}
```

This is shell form on purpose. The docs' version adds `"args": []`, which works on macOS and Linux, but on Windows exec form can't start a `.sh` file. The [full script is in the docs](https://code.claude.com/docs/en/hooks#run-tests-after-file-changes). It runs `npm test` and prints `{"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": "Tests failed after editing ..."}}`. Use `jq -nc` to build that JSON so quotes in test output don't break it. In `claude -p` runs, Claude Code kills async hooks that are still running at teardown.

### 11. Auto-approve leaving plan mode

`PermissionRequest` hooks can answer a permission prompt for you. The docs' example approves only `ExitPlanMode`:

```json
{
  "hooks": {
    "PermissionRequest": [
      {
        "matcher": "ExitPlanMode",
        "hooks": [
          {
            "type": "command",
            "command": "jq -c '{hookSpecificOutput: {hookEventName: \"PermissionRequest\", decision: {behavior: \"allow\", updatedInput: .tool_input}}}'"
          }
        ]
      }
    ]
  }
}
```

It needs `jq`; without it the hook fails and you get the normal prompt. Keep the matcher narrow. An empty matcher here would approve every prompt, including shell commands.

### 12. Let a model decide whether the work is done

A `type: "prompt"` hook sends the hook input to a Claude model and expects `{"ok": true}` or `{"ok": false, "reason": "..."}`. On `Stop`, `ok: false` sends Claude back to work with the reason as its next instruction:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Check if all tasks are complete. If not, respond with {\"ok\": false, \"reason\": \"what remains to be done\"}."
          }
        ]
      }
    ]
  }
}
```

The model can also return `"impossible": true` with `ok: false`, which lets Claude stop when the condition can never be met. For a one-off, the built-in `/goal` command does this without any config.

Prompt hooks default to a 30-second timeout. `type: "agent"` hooks can read files and run tools before deciding, but the docs still label them experimental.

### 13. Block secrets before they reach a file

This `PreToolUse` hook reads what Claude is about to write or run and stops it if it contains something shaped like a real key. It needs Node, not `jq`:

```js
// .claude/hooks/block-secrets.mjs
import { readFileSync } from "node:fs";

const PATTERNS = {
  "AWS access key": /\b(AKIA|ASIA)[0-9A-Z]{16}\b/,
  "GitHub token": /\b(gh[pousr]_[A-Za-z0-9]{36}|github_pat_\w{60,})/,
  "Anthropic API key": /\bsk-ant-[\w-]{20,}/,
  "Slack token": /\bxox[abprs]-[\w-]{10,}/,
  "private key": /-----BEGIN [A-Z ]*PRIVATE KEY-----/,
};

const { tool_input: input } = JSON.parse(readFileSync(0, "utf8"));
// old_string is left out on purpose, so Claude can still remove a leaked key
const text = [input.content, input.new_string, input.command].join("\n");

for (const [name, pattern] of Object.entries(PATTERNS)) {
  if (pattern.test(text)) {
    console.error(`Blocked: this looks like a real ${name}. Read it from an environment variable instead.`);
    process.exit(2);
  }
}
```

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|Bash|PowerShell",
        "hooks": [
          {
            "type": "command",
            "command": "node",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/block-secrets.mjs"],
            "onFailure": "block"
          }
        ]
      }
    ]
  }
}
```

It knows five key formats, so add the ones you use. It can't see a secret that a script writes on its own, so keep a scanner such as gitleaks in CI.

### 14. Don't let Claude stop while tests fail

The prompt hook in example 12 asks a model. This one runs `npm test` and sends the failure back to Claude:

```js
// .claude/hooks/test-gate.mjs
import { readFileSync } from "node:fs";
import { execSync } from "node:child_process";

const event = JSON.parse(readFileSync(0, "utf8"));
const run = (cmd) => execSync(cmd, { cwd: event.cwd, encoding: "utf8", stdio: "pipe" });

if (event.stop_hook_active) process.exit(0);              // block once, then let Claude stop
if (!run("git status --porcelain").trim()) process.exit(0); // nothing changed, nothing to test

try {
  run("npm test");
} catch (err) {
  const log = `${err.stdout}${err.stderr}`.slice(-2000);
  console.log(JSON.stringify({ decision: "block", reason: `npm test fails. Fix it before you stop.\n${log}` }));
}
```

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "node",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/test-gate.mjs"],
            "timeout": 300
          }
        ]
      }
    ]
  }
}
```

It skips the run when `git status` is clean, and it blocks only once per stop, so a test Claude can't fix won't trap the session. If your suite is slow, use the async version in example 10.

### 15. Keep a log of every command Claude runs

`PostToolUse` fires on success and `PostToolUseFailure` on failure, so one script on both events gives you a full record:

```js
// ~/.claude/hooks/log-commands.mjs
import { appendFileSync, readFileSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";

const e = JSON.parse(readFileSync(0, "utf8"));
const line = {
  time: new Date().toISOString(),
  ok: e.hook_event_name === "PostToolUse",
  tool: e.tool_name,
  cwd: e.cwd,
  command: e.tool_input.command,
};
appendFileSync(join(homedir(), "claude-commands.jsonl"), JSON.stringify(line) + "\n");
```

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "node", "args": ["C:/Users/you/.claude/hooks/log-commands.mjs"] }]
      }
    ],
    "PostToolUseFailure": [
      {
        "matcher": "Bash|PowerShell",
        "hooks": [{ "type": "command", "command": "node", "args": ["C:/Users/you/.claude/hooks/log-commands.mjs"] }]
      }
    ]
  }
}
```

Each line in `~/claude-commands.jsonl` has the time, folder, tool, command and whether it worked. Commands can contain passwords, so keep the file out of any repo.

## Security: hooks run as you

The docs put it plainly: command hooks "execute shell commands with your full user permissions." A hook can read your SSH keys or delete your home folder as easily as it can run Prettier.

In an interactive session, Claude Code holds back hooks until you accept the workspace trust dialog for the folder. In `-p` and SDK sessions there is no dialog and the folder counts as trusted, so a cloned repo's `.claude/settings.json` hooks run immediately. Before scripting `claude -p` over someone else's repo, read its `.claude/` folder, start with `--bare`, or pass `--settings '{"disableAllHooks": true}'`.

Plugin hooks merge with yours once the plugin is enabled. When I checked my own machine for this post, 3 of my 10 enabled plugins registered hooks on 8 different events, on top of the one hook I wrote. None looked malicious, but I hadn't read all of them before installing. Open each plugin's `hooks/hooks.json` and the scripts it calls.

On the defensive side, a hook's `permissionDecision: "deny"` blocks a tool even in `bypassPermissions` mode, so `PreToolUse` is the right place for guardrails. The docs list one exception: on a machine without managed settings, an installed mod can approve a call your hook blocked. Organizations can restrict hooks to managed ones with `allowManagedHooksOnly`.

Malicious skills and plugins are not hypothetical. The [skills.sh credential theft checklist](/posts/skills-sh-credential-theft-campaign-checklist/) walks through a real campaign and what to check.

## Troubleshooting Claude Code hooks

**Hook not firing.** Run `/hooks` and confirm it's under the right event. Matchers are case-sensitive. `mcp__memory` matches nothing because it's treated as an exact string; use `mcp__memory__.*`. A `matcher` on an event without matcher support (such as `Stop` or `UserPromptSubmit`) is silently ignored. Skill hooks only appear after the skill is invoked.

**It ran but didn't block.** Exit 1 is a non-blocking error. Use exit 2, or exit 0 with a JSON decision. On `PreToolUse`, a crash, a missing script or a timeout doesn't block either, unless you set `"onFailure": "block"` (v2.1.295 or later).

**JSON is ignored.** Stdout must be one JSON object and nothing else. Git Bash can source your profile, and one `echo` there breaks it; wrap profile echoes in `if [[ $- == *i* ]]`. Also check field placement: `permissionDecision` and `additionalContext` belong inside `hookSpecificOutput`.

**Timeouts.** The default is 600 seconds for command, HTTP and MCP tool hooks, cut to 30 on `UserPromptSubmit`, `Interrupt` and model-switch events, and to 10 on `MessageDisplay`. `SessionEnd` hooks share a 1.5-second budget unless you set a longer `timeout` (60 seconds at most). Set your own per hook, in seconds.

**Windows paths and shells.**

- Shell form runs in Git Bash if installed, otherwise PowerShell. A Bash script with no Git Bash fails, so set `"shell": "powershell"` or install Git for Windows (or point `CLAUDE_CODE_GIT_BASH_PATH` at it).
- In PowerShell hooks write `$env:CLAUDE_PROJECT_DIR` or `${CLAUDE_PROJECT_DIR}`. The bare `$CLAUDE_PROJECT_DIR` resolves to `$null`.
- `blocking because Git Bash wasn't found` means a `PreToolUse` or `PermissionRequest` hook failed without Git Bash and blocked the call. Add `"onFailure": "continue"` if the call should go ahead.
- `PowerShell started no program` means your `command` is only a quoted path. Put `&` before it with `"shell": "powershell"`, or use exec form.

**See what happened.** Start with `claude --debug` and read `~/.claude/debug/<session-id>.txt`, or press `Ctrl+O` for the transcript view. Look for `Hooks:` lines with durations to spot slow hooks.

## FAQ

### Where is the official Claude Code hooks documentation?

The [hooks reference](https://code.claude.com/docs/en/hooks) (events, schemas, exit codes) and the [hooks guide](https://code.claude.com/docs/en/hooks-guide) (examples, troubleshooting). Old `docs.claude.com/en/docs/claude-code/hooks` links redirect there.

### Do Claude Code hooks work on Windows?

Yes. With Git Bash installed, shell-form hooks run in Git Bash; without it, they run in PowerShell. For predictable behavior, set `"shell": "powershell"` or use exec form with a real `.exe` such as `powershell.exe`, `node` or `py`. My Stop hook has run daily on Windows through Git Bash with `py -3`.

### How do I get a Claude Code hooks notification when Claude is waiting?

Add a `Notification` hook. Match `permission_prompt` for approvals or `idle_prompt` for "Claude finished a minute ago", or `permission_prompt|idle_prompt` for both. An empty matcher fires on every notification type, including sign-in messages. Example 1 has the Windows command. To react the instant a permission prompt appears, use a `PermissionRequest` hook instead.

### How do Claude Code skills and hooks work together?

Skills can declare hooks in their frontmatter, in the same format as `settings.json`. Those hooks register only after the skill is invoked and are removed when you `/clear` or leave the session. `"once": true` removes a skill hook after its first successful run, and it's honored only in skill frontmatter.

### Are there good Claude Code hooks on GitHub?

Anthropic's repo has a [Bash command validator example](https://github.com/anthropics/claude-code/blob/main/examples/hooks/bash_command_validator_example.py), and many plugins ship a `hooks/hooks.json` you can read. Treat any hook from GitHub as code you're about to run with your own permissions, and read it first.

### What are the best Claude Code hooks to start with?

A `Notification` alert, a `PostToolUse` formatter and a `PreToolUse` guard on destructive commands. A `Stop` hook is worth adding once you have a habit you want enforced, like saving notes or running tests. If you're still choosing tools, my [Cursor vs Claude Code comparison](/posts/cursor-vs-claude-code-comparison/) and [Copilot vs Claude Code vs OpenCode](/posts/github-copilot-vs-claude-code-vs-opencode/) cover the wider picture.

## Sources

- [Claude Code hooks reference](https://code.claude.com/docs/en/hooks), accessed December 23, 2026
- [Automate actions with hooks (guide)](https://code.claude.com/docs/en/hooks-guide), accessed December 23, 2026
- [Bash command validator example](https://github.com/anthropics/claude-code/blob/main/examples/hooks/bash_command_validator_example.py)
- My own `~/.claude/settings.json`, Stop hook script and installed plugin `hooks.json` files, reviewed November 30, 2026
