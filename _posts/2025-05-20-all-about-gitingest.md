---
title: "Gitingest: Convert GitHub Repos into AI-Ready Text Digests"
description: "Gitingest turns a GitHub repo or folder into one text file for an LLM. Install steps, every flag, real limits, what the website stores, and Repomix compared."
author: oceanofanything
date: 2025-05-20
categories: [AI, tools, news, github]
tags: [python, github, ai coding tools, docker]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-20-all-about-gitingest-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-20-all-about-gitingest-images@main/cover-v2-800w.webp
  alt: "Worn purple paperback titled Gitingest: a whole GitHub repo your LLM can read in one text file"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: github-projects
last_modified_at: 2026-12-28 02:00:00 +0530
---

Gitingest turns a Git repository or a local folder into one text file you can paste into an AI chat. The fastest way to use it is in the browser: change `hub` to `ingest` in a GitHub URL, so `github.com/owner/repo` becomes `gitingest.com/owner/repo`.

It still works, but it's no longer being developed. The last release was on 31 July 2025, and the last change to its main code was on 16 August 2025.

> **Which one to use:** for a quick look at a public repo, use gitingest.com. For regular work, use [Repomix](https://github.com/yamadashy/repomix), which does the same job and is still maintained. For private code, don't use the website. Clone the repo yourself and run either tool on the folder.
{: .prompt-tip }

## What you get

Gitingest gives you three things:

1. **A summary:** the repo name, the number of files and an estimated token count.
2. **A file tree.**
3. **The contents** of every included file, each with its path.

We ran the website on Gitingest's own repo on 22 December 2026. It read 109 files and estimated 99,400 tokens. The text file was 423 KB.

The command-line tool saves the tree and the contents to `digest.txt`. The summary only appears in your terminal, so note the token count before you close it.

That count uses OpenAI's `o200k_base` tokenizer. Claude and Gemini count tokens differently, so leave some room if you're close to a model's limit.

## Install

You need Python 3.8 or later, and Git if you want to fetch remote repos. The current version on [PyPI](https://pypi.org/project/gitingest/) is 0.3.1.

```bash
# keeps Gitingest separate from your other Python packages
pipx install gitingest

# or with pip
pip install gitingest
```

There are also browser extensions for [Chrome](https://chromewebstore.google.com/detail/adfjahbijlkjfoicpjkhjicpjpjfaood), [Firefox](https://addons.mozilla.org/firefox/addon/gitingest) and [Edge](https://microsoftedge.microsoft.com/addons/detail/nfobhllgcekbmpifkjlopfdfdmljmipf).

## Common commands

```bash
# current folder, writes digest.txt
gitingest .

# a public repo
gitingest https://github.com/coderamp-labs/gitingest

# one folder of a repo
gitingest https://github.com/coderamp-labs/gitingest/tree/main/src/gitingest

# only Python files, without tests
gitingest . -i "*.py" -e "tests/*"

# print the digest instead of saving it
gitingest . -o -
```

## Every flag

These come from the [source of version 0.3.1](https://github.com/coderamp-labs/gitingest/blob/v0.3.1/src/gitingest/__main__.py). The file on the main branch is identical.

| Flag | What it does |
|---|---|
| `-i`, `--include-pattern` | Include only files that match. Repeat it for more patterns |
| `-e`, `--exclude-pattern` | Skip files that match. Repeatable |
| `-s`, `--max-size` | Largest file to read, in bytes. Default 10485760 (10 MB) |
| `-o`, `--output` | Output file. Use `-` to print instead |
| `-b`, `--branch` | Branch to read. See the bug below |
| `-t`, `--token` | GitHub token for private repos. Also reads `GITHUB_TOKEN`. See the bug below |
| `--include-gitignored` | Include files listed in `.gitignore` or `.gitingestignore` |
| `--include-submodules` | Include the repo's submodules |

Gitingest also skips some files without being asked, including images, `node_modules`, `.env` and lock files such as `package-lock.json`. If a file is missing from your digest, check the [default ignore list](https://github.com/coderamp-labs/gitingest/blob/main/src/gitingest/utils/ignore_patterns.py) first.

## Two bugs to know before you use it

Both were reported on GitHub. A bot closed the reports for inactivity, and neither is fixed in 0.3.1. We confirmed both by reading the source, not by running the tool.

**`--branch` can give you the wrong branch.** With a plain repo URL, version 0.3.1 looks up the latest commit on the default branch first and then ignores your `-b` value ([issue 574](https://github.com/coderamp-labs/gitingest/issues/574)). Put the branch in the URL instead: `github.com/owner/repo/tree/branch-name`. That form returned the right files when we tried one branch on gitingest.com. A [later report](https://github.com/coderamp-labs/gitingest/issues/606) says it can fail too, so check the file tree.

**`--token` can leak your token.** When you clone with a token, 0.3.1 writes it to the log in base64, which anyone can decode. It also appears in the error message if the clone fails ([issue 605](https://github.com/coderamp-labs/gitingest/issues/605)). In a CI job, that can put your token in saved build logs.

One step avoids both:

```bash
git clone --depth 1 --branch my-branch https://github.com/you/private-repo
gitingest private-repo
```

## Limits

| Limit | Command line | gitingest.com |
|---|---|---|
| Largest file | 10 MB, change with `-s` | 5 MB by default |
| Number of files | 10,000 | 10,000 |
| Folder depth | 20 levels | 20 levels |
| Total size | 500 MB | 500 MB |
| Clone time | 60 seconds | 60 seconds |
| Text shown on the page | n/a | First 300,000 characters, then download |
| API requests | n/a | 10 a minute |

These are the defaults in the [tool's config](https://github.com/coderamp-labs/gitingest/blob/main/src/gitingest/config.py) and the [server's code](https://github.com/coderamp-labs/gitingest/tree/main/src/server). The live site can be set differently. We only confirmed its 5 MB default.

In practice you'll hit your model's context window long before 500 MB. If the token count is too high, use `-i` to keep only the folders that matter.

## What the website receives and keeps

**The command-line tool works on your machine.** It contacts the Git host to fetch a remote repo, and it may download a tokenizer file for the token count. It doesn't send your code to Gitingest.

**The website is different.** It receives the repo address, your filters and, for a private repo, your GitHub token. It then clones the repo on its own server.

The form says your token is never stored and that cloned repos are deleted after processing. The published server code does delete the clone. But it says nothing about the finished digest, and that is kept:

- We requested a digest of Gitingest's own repo on 22 December 2026. The site returned a file **created on 16 August 2025**, 16 months earlier.
- That file opened from a public web address with no login.
- The code we read sets no expiry date and has no delete option.
- Private repos go through the same code path. We didn't test one.

The address includes the commit ID, so a stranger is unlikely to guess it. Still, it's a full copy of your code on someone else's storage. We also found no privacy policy linked on the homepage, and the page loads PostHog analytics.

So use the website for public repos only.

## Gitingest vs Repomix and others

Checked on 22 December 2026 against each project's repo and docs. We didn't install or time them.

| | Gitingest | Repomix | code2prompt | files-to-prompt |
|---|---|---|---|---|
| Stars | 16,397 | 30,073 | 7,800 | 2,813 |
| Last release | 0.3.1, Jul 2025 | 1.19.0, Nov 2026 | 4.4.0, 27 Dec 2026 | 0.6, Feb 2025 |
| Last commit | 16 Aug 2025 | 20 Dec 2026 | 22 Dec 2026 | 19 Feb 2025 |
| Licence | MIT | MIT | MIT | Apache-2.0 |
| Install with | pip | npm, Homebrew | cargo, Homebrew | pip |
| Output | Plain text | XML, Markdown, JSON, text | Markdown, JSON, XML | Text, Markdown, XML |
| Reads a remote repo | Yes | Yes | Not in its CLI options | No |
| Website version | Yes | Yes | None listed | None listed |
| Token count | Yes | Yes | Yes | No |
| Scans for secrets | No | Yes | Not in its README | No |
| MCP server | No | Yes, run locally | Yes | No |

**Repomix is the better default.** It leaves out files where it detects credentials, and `--compress` keeps only the main code structure to save tokens. It needs Node.js 22 or later:

```bash
npx repomix@latest --remote owner/repo
```

[Repomix's privacy page](https://repomix.com/guide/privacy) says its command-line tool collects nothing. It says uploads to its website are deleted right after processing. We didn't verify that.

**code2prompt** suits you if you want custom prompt templates or git diffs in the output.

**files-to-prompt** is the simplest, but it hasn't changed since February 2025 either.

**Gitingest's advantage** is the URL trick, plus a Python library with no Node.js needed.

If you ask questions about the same codebase every day, a one-off digest is the wrong tool. A code graph such as CodeGraph or Graphify stays with the project. Both are in our [trending GitHub repositories list](/posts/best-trending-github-repositories-2026/).

## Use it from Python

```python
from gitingest import ingest

summary, tree, content = ingest("path/to/folder")
```

In async code or a Jupyter notebook:

```python
from gitingest import ingest_async

summary, tree, content = await ingest_async("path/to/folder")
```

Nothing is saved unless you pass `output="digest.txt"`.

One more bug: `max_file_size` is ignored when you pass a single file instead of a folder ([issue 609](https://github.com/coderamp-labs/gitingest/issues/609)).

## Run your own copy of the website

These are the README's steps. They give you the browser version without sending code to gitingest.com:

```bash
git clone https://github.com/coderamp-labs/gitingest.git
cd gitingest
docker build -t gitingest .
docker run -d --name gitingest -p 8000:8000 gitingest
```

Then open `http://localhost:8000`. Digests stay inside the container unless you set up S3 storage.

## Is Gitingest abandoned?

Its owners haven't said so, but nothing has been merged since 16 August 2025. On 22 December 2026 it had 16 open pull requests: 10 from an update bot and 6 from people, mostly bug fixes. A bot closes reports after about 55 days without a reply.

People still use it. It gained 177 stars between 3 and 22 December, and [PyPI Stats](https://pypistats.org/packages/gitingest) counted 117,798 downloads in the past month. Downloads include automated installs, so that isn't a user count.

## Frequently asked questions

### Is Gitingest free?

Yes. The tool is MIT licensed, and gitingest.com is free to use.

### Does Gitingest work with private repositories?

Yes, with a GitHub token. The safer way is to clone the repo yourself and run `gitingest` on the folder, because version 0.3.1 can write your token to its logs.

### Is it safe to use gitingest.com?

For public repos, yes: the code is already public. For private code, no. The site keeps finished digests, and the one we checked was 16 months old and open without a login.

### Can it handle a very large repo?

Up to 10,000 files and 500 MB, but no AI model can read that much at once. Use `-i` to pick the folders you need.

### Can my coding agent use it?

An agent with a terminal can run `gitingest . -o -` and read the result. For a proper tool connection, Repomix has an MCP server. Our [MailGrab write-up](/posts/mailgrab-v2-mcp-server-ai-coding-agents/) shows what that looks like in practice, and [how we run this blog](/posts/how-i-run-this-blog-claude-code-mcp-server/) shows a custom one. Agents like [OpenCode](/posts/opencode-open-source-ai-agent/) and [Claude Code](/posts/cursor-vs-claude-code-comparison/) can also read a local repo directly, so you may not need a digest at all.

## Sources

- [Gitingest repo](https://github.com/coderamp-labs/gitingest), [README](https://github.com/coderamp-labs/gitingest/blob/main/README.md) and [server code that stores digests](https://github.com/coderamp-labs/gitingest/blob/main/src/server/s3_utils.py)
- [Gitingest on PyPI](https://pypi.org/project/gitingest/)
- [Repomix README](https://github.com/yamadashy/repomix) and [privacy page](https://repomix.com/guide/privacy)
- [code2prompt](https://github.com/mufeedvh/code2prompt)
- [files-to-prompt](https://github.com/simonw/files-to-prompt)

More repo write-ups are in our [GitHub projects hub](/github-projects/).
