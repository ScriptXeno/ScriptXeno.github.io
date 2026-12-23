---
title: "npm and PyPI Packages That Are No Longer Maintained"
seo_title: "npm and PyPI Packages No Longer Maintained: 27,130 Checked"
description: "bleach, cross-env, css-loader and prop-types are archived, and npm and PyPI don't say so. See the best-known ones, what to use instead, and how to check yours."
author: oceanofanything
date: 2027-02-18 09:00:00 +0530
categories: [Developer Platforms]
tags: [npm, python, open-source, original research]
hub: github-projects
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-18-npm-pypi-packages-no-longer-maintained-images@main/2027-02-18-npm-pypi-packages-no-longer-maintained.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-18-npm-pypi-packages-no-longer-maintained-images@main/thumb-800w.webp
  alt: "A cardboard parcel labelled your-lib 1.0.0 under a glass bell jar, on a dark red museum plinth with a brass plate that reads Archived"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
Bleach cleans untrusted HTML for a lot of Python websites. Since June 2026 its README has said there will be "no future releases including for security issues". It still gets about 74 million downloads a month, and its PyPI page still lists it as active.

It isn't the only one. I took the 15,000 most downloaded packages on npm and the same number on PyPI, found the GitHub repository behind each, and checked which of those repositories are archived. "Archived" means the owner has made it read-only: no fixes, no new issues, no pull requests.

> **In short:** on 23 December 2026, 910 of 27,130 popular packages (3.4%) pointed to an archived repository. 117 of them had moved somewhere else. For the other 793, npm or PyPI showed no warning in 631 cases, so installing them tells you nothing.
{: .prompt-tip }

## Well-known packages that are archived

Downloads are for about 30 days, counted in December 2026. "Use instead" is what the project itself recommends, unless I say otherwise.

**npm**

| Package | Downloads | What the project says | Use instead |
|---|---|---|---|
| `doctrine` | 725M | [No longer maintained](https://github.com/eslint/doctrine), since 2018 | Nothing named |
| `xtend` | 627M | [Deprecated](https://github.com/Raynos/xtend), "just copy & paste it" | `Object.assign` or `{ ...a }` |
| `prop-types` | 581M | [Archived](https://github.com/meta/prop-types) in September 2024, no note | TypeScript types (my suggestion) |
| `zod-to-json-schema` | 437M | [Not maintained](https://github.com/StefanTerdell/zod-to-json-schema) since November 2025 | Zod 4, which has it built in |
| `cross-env` | 154M | ["Done"](https://github.com/kentcdodds/cross-env), no new features needed | Fine to keep |
| `css-loader` | 153M | [Deprecated](https://github.com/webpack/css-loader), archived in August 2026 | [webpack's own CSS support](https://webpack.js.org/guides/native-css/) |
| `style-loader` | 117M | [Deprecated](https://github.com/webpack/style-loader), archived in August 2026 | The same guide |
| `depcheck` | 8M | [Not maintained](https://github.com/depcheck/depcheck) | Knip |

**PyPI**

| Package | Downloads | What the project says | Use instead |
|---|---|---|---|
| `backoff` | 144M | [Archived](https://github.com/litl/backoff) in August 2025, no note | Tenacity (my suggestion) |
| `async-timeout` | 114M | [Deprecated](https://github.com/aio-libs-abandoned/async-timeout) | `asyncio.timeout`, in Python 3.11 and later |
| `nest-asyncio` | 88M | [Archived](https://github.com/erdewit/nest_asyncio) in March 2024, no note | Nothing named |
| `bleach` | 74M | [No more releases](https://github.com/mozilla/bleach/issues/698), security fixes included | [nh3](https://pypi.org/project/nh3/) (suggested in that thread) |
| `oauth2client` | 27M | [Deprecated](https://github.com/googleapis/oauth2client) | google-auth and oauthlib |
| `fuzzywuzzy` | 11M | [Renamed](https://github.com/seatgeek/fuzzywuzzy) | thefuzz |
| `google-generativeai` | 8M | [Deprecated](https://github.com/google-gemini/deprecated-generative-ai-python) | The Google GenAI SDK, `google-genai` |
| `boto` | 4M | [Replaced](https://github.com/boto/boto) | boto3 |

When I checked, none of these sixteen carried a deprecation notice on npm or an "archived" mark on PyPI.

**If you use bleach, look at that one first.** Its whole job is to stop hostile HTML from reaching your users. A hole found next month won't be fixed.

## Why the install doesn't warn you

Archiving happens on GitHub. The registry doesn't hear about it, and the maintainer has to mark the package there as well.

- **On npm** that's [`npm deprecate`](https://docs.npmjs.com/cli/v11/commands/npm-deprecate). Everyone who installs the package then sees a warning.
- **On PyPI** a project can be [marked as archived](https://blog.pypi.org/posts/2025-01-30-archival/) since January 2025. The page shows a notice, but installers [don't have to say anything](https://packaging.python.org/en/latest/specifications/project-status-markers/).

Most people do the first step and skip the second.

![Stacked bar chart of archived packages that have not moved. On npm 273 of 396, or 69%, have no notice in the registry and 123 are marked deprecated. On PyPI 358 of 397, or 90%, have no notice and 39 are marked archived](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-18-npm-pypi-packages-no-longer-maintained-images@main/chart.webp){: width="1200" height="430" }

`npm audit` won't help here either. It looks for known security holes, and in mid-December only five of the 910 had one in their newest version. The trouble comes later, when a hole is found and nobody can release a fix.

## Less popular packages are archived more often

| Download rank | npm | PyPI |
|---|---|---|
| 1 to 1,000 | 1.6% | 1.6% |
| 1,001 to 5,000 | 2.5% | 2.6% |
| 5,001 to 15,000 | 3.6% | 4.1% |

None of the top 100 on either side was archived. More than a third of the 910 were archived during 2026, so a check you did last year is already out of date.

The security company Aqua did a [similar count in January 2024](https://www.aquasec.com/blog/deceptive-deprecation-the-truth-about-npm-deprecated-packages/) for npm's top 50,000. It found 8.2% officially deprecated, and 12.8% once archived repositories were added. Its list goes further down the ranking than mine, so the two don't compare directly.

## Check your own project

**One package.** On npm, ask for the deprecation notice. No output means there isn't one:

```bash
npm view inflight deprecated
```

```text
This module is not supported, and leaks memory. Do not use it. (...)
```

Then open its GitHub page. An archived repository has a yellow bar at the top.

**A whole project.** I wrote a [small script](https://github.com/ScriptXeno/archived-packages/blob/main/check_archived.py) that reads your lockfile, finds every package's repository and lists the ones that are archived or gone. It needs Python and a GitHub token with no special rights, or the `gh` command already signed in. It doesn't install or change anything.

```bash
python check_archived.py package-lock.json
python check_archived.py requirements.txt
```

This is what it printed for [Eleventy](https://github.com/11ty/eleventy), a site generator, after about a minute:

```text
@11ty/dependency-tree            archived 2026-10-13        11ty/eleventy-dependency-tree
@11ty/posthtml-urls              archived 2026-11-19        11ty/posthtml-urls
cross-env                        archived 2025-11-19        kentcdodds/cross-env
prr                              archived 2018-04-05        rvagg/archived-prr

542 packages, 4 to look at, 8 with no GitHub link to check
```

I ran it on three projects with 308 to 542 packages, and each had three to five. A handful is normal, so expect a short list and not a clean one.

For Python there are two ready-made options. [pip-abandoned](https://pypi.org/project/pip-abandoned/) does the same GitHub check and also looks for "not maintained" badges. Newer versions of uv have a `uv audit` command that lists packages marked archived on PyPI, but as the chart shows, most aren't marked.

## What to do with the ones you find

Archived isn't the same as broken. Work through the list in this order:

1. **Has it moved?** Read the top of the README. About one in eight had: CodeMirror left GitHub for its own server, and `gitdb` and `smmap` now live inside GitPython. Those are fine.
2. **Does it touch data from outside?** Anything that parses, cleans, signs or logs in goes to the front of the queue: `bleach`, `oauth2client`, and `rsa`, which PyPI does mark as archived.
3. **Did you choose it?** `npm ls doctrine` or `pip show backoff` shows what pulled it in. If another package did, update that one, because its newer versions may have dropped it.
4. **Is it tiny and finished?** `xtend` is a few lines. Copy it into your code, or leave it alone. `cross-env` calls itself done.
5. **For the rest, plan a swap** before a new Node.js or Python version forces it on you.

If the archived package is yours, please finish the job. Run `npm deprecate your-package "Use other-package instead"`, or archive the project in its PyPI settings. It takes a minute, and it's the only notice most of your users will ever see.

## How I counted

- **The packages:** the 15,000 with the most downloads on [npm](https://packages.ecosyste.ms/registries/npmjs.org) (taken 14 December 2026) and [PyPI](https://hugovk.github.io/top-pypi-packages/) (1 December 2026). 14,661 and 12,469 of them link to a GitHub repository. The rest aren't counted.
- **Archived:** GitHub's own flag, read on 23 December 2026. I checked the npm and PyPI notices for all 910 the same day.
- **Moved:** I searched the READMEs for words such as "moved" and "merged", then read each match. I also read 52 of the others at random. Two had really continued under another name, so the 793 is a little high.
- **Not included:** repositories that went quiet without being archived. Another 241 packages link to a repository that no longer exists or is private.
- **Links can be old.** A few packages point to an archived repository while the work goes on elsewhere, and their README doesn't mention it.

All 910 packages and the script are in [ScriptXeno/archived-packages](https://github.com/ScriptXeno/archived-packages). If one is wrong, please open an issue there. For how the rest of both registries look, see [npm vs PyPI: every package measured](/posts/npm-vs-pypi-every-package/).

## FAQ

### Is bleach still maintained?

No. Version 6.4.0, from June 2026, is the last one, and the maintainer says there won't be security fixes. nh3 is also an HTML sanitizer, and it had a release in November 2026.

### Is cross-env deprecated?

Not officially. Its README calls it "done", and the repository was archived in November 2025. npm shows no deprecation notice.

### Is it safe to use an archived package?

Often, for now. It depends on what the package does. A small helper can stay for years. Something that handles logins or text from strangers should be replaced.

### Does npm warn me when a package is archived?

Only if the maintainer also marked it as deprecated on npm. In December 2026 about 7 in 10 archived packages in npm's top 15,000 had no such notice.
