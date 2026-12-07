---
title: "Self-Hosted or In-Browser? Free Dev Tools That Check Your Files Without Uploading Them"
seo_title: "Validate JSON, Test Regex and Decode JWTs Without Uploading Your Data"
description: "Validate JSON, test a regex and decode a JWT three ways: jq and Python on the command line, JSONLint, Regex101 and jwt.io, or a client-side browser tool, with real outputs."
author: yasir
guest: true
date: 2026-12-24 09:00:00 +0530
categories: [Developer Platforms]
tags: [developer productivity, developer-tools, python, cybersecurity, json, regex, jwt, command line]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-24-local-dev-checks-json-regex-jwt-images@main/2026-12-24-local-dev-checks-json-regex-jwt.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-24-local-dev-checks-json-regex-jwt-images@main/thumb-800w.webp
  alt: "A greenbar printout of three checks: a Python JSON error at column 33, a date regex that matches 2026-13-40, and a decoded JWT header"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
Every developer has a small set of checks they run again and again: is this JSON valid, does this regex actually match what I think it matches, and what is inside this JWT? None of these jobs needs a server, a sign-up, or an install. They can run on your own machine, or entirely in a browser tab, and the right choice depends on what you are checking and how sensitive it is.

This is a hands-on walkthrough of the three checks, done three ways: on the command line, in a well-known browser tool, and in a free client-side browser tool. Every example below was run while writing this article, with the real inputs and outputs shown.

> *Guest post by Yasir Abbas, who builds free developer tools. ScriptXeno checked the commands and outputs and edited for house style.*

## 1. Validating JSON before it breaks a deploy

A broken JSON file rarely announces itself politely. It fails at the worst moment: a deploy that dies halfway, an import that silently drops rows, an API that returns a 500 with no useful message. The usual suspects are small: a trailing comma, a single quote where a double quote belongs, an unescaped quote inside a string.

Take this file:

```json
{"name": "YATools", "tools": 89,}
```

That trailing comma after `89` is enough to kill it. Python's parser says so plainly:

```text
Expecting property name enclosed in double quotes: line 1 column 33 (char 32)
```

That is the message on Python 3.12 and older; Python 3.13 and later name the problem directly as an illegal trailing comma. Remove the comma and it parses cleanly:

```json
{
  "name": "YATools",
  "tools": 89,
  "free": true
}
```

### On the command line

If you already live in a terminal, `jq` is the fastest way to check a file:

```bash
jq . config.json
```

It pretty-prints valid JSON and points at the error when it is not. No `jq` installed? Python ships with a formatter built in:

```bash
python3 -m json.tool config.json
```

Both are excellent for scripts and CI pipelines: you can make a build fail the moment a config file is invalid, which is exactly where you want the failure to happen. The same one-liner works as a pre-commit check or an agent hook (see these [Claude Code hooks examples](/posts/claude-code-hooks-examples/) for the pattern).

The trade-off is friction. For a one-off paste from an API response, opening a terminal, saving the response to a file, and running a command is a lot of steps for a ten-second question.

### In the browser

[JSONLint](https://jsonlint.com) has been the default answer for years: paste the text, get a verdict and a formatted version. It works, but before you paste anything real into any web tool, check how it handles what you paste.

The alternative is a formatter that does the parsing in JavaScript inside your own tab, such as the JSON Formatter on YATools (a free tool set I built). With a client-side tool, the text you paste never leaves your machine. That distinction matters more than it sounds: API responses often contain keys, tokens, or internal URLs you would rather not hand to a third party. A client-side check gives you the same answer, valid or not with the error position, without the upload.

### When to use which

Use the command line when the check belongs in a script, a Git hook, or CI. Use a browser tool when a colleague pastes a broken response into a chat message and you need the answer in ten seconds. And whichever browser tool you pick, prefer one that does the work locally. If a page needs to send your data to a server just to tell you a comma is missing, it is doing the job the expensive way.

## 2. Testing a regex against real data before it goes into code

Regex bugs are quiet. A pattern that looks right can match too much, too little, or something subtly different from what you intended, and you usually find out from a user, not from your tests.

Say you need to check dates in the shape `YYYY-MM-DD`:

```text
^\d{4}-\d{2}-\d{2}$
```

Test it against real strings and the behaviour is clear:

| Input | Matches? |
|---|---|
| `2026-12-07` | Yes |
| `07/12/2026` | No |
| `2026-13-40` | Yes |

That third row is the lesson. The pattern checks the *shape*: four digits, dash, two digits, dash, two digits. Month 13 and day 40 do not exist, but the regex does not know that. A regex validates format, not meaning; the date check still belongs in real code, with a date parser. If you only test the happy path, you will ship the third row.

A second classic is the greedy quantifier. Given `<b>bold</b> and <i>italic</i>`, the pattern `<.+>` matches the whole line, `<b>bold</b> and <i>italic</i>`, because `.+` grabs as much as it can. Add the `?` and `<.+?>` matches just `<b>`, the first tag. Same input, same pattern family, completely different result. This is the kind of mistake you want to catch in a tester, not in production.

### On the command line

Python's `re` module makes a quick scratch test without any setup:

```bash
python3 -c "import re; print(bool(re.match(r'^\d{4}-\d{2}-\d{2}$', '2026-12-07')))"
```

It prints `True`. That works for a single check, but iterating on a pattern this way is slow: every tweak means re-running the command and re-reading the output.

### In the browser

[Regex101](https://regex101.com) is the standard here, and for good reason: pick your flavour (JavaScript, Python, PCRE), paste the pattern and the test text, and it explains every token, highlights every match, and lets you save test cases. It is the best place to *understand* a pattern someone else wrote.

For a faster check, a plain client-side tester does the same core job (pattern, test text, matches highlighted) with no account and nothing uploaded. Use Regex101 when you need the explanation and the saved tests; use a lightweight tester when you already know the pattern and just want to confirm it against five lines of real data.

One warning that applies to both: a regex tester tells you what matches, not what *should* match. Write down three inputs that must match and three that must not, before you start tweaking. If you cannot list them, you do not understand the problem yet.

## 3. Decoding a JWT to see what is actually inside it

A JSON Web Token looks like random characters, but it is three readable parts joined by dots: header, payload, signature. The first two are just Base64-encoded JSON. Anyone holding the token can read them, which is worth remembering the next time you paste a token somewhere.

Take the standard example token (the one jwt.io loads by default):

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c
```

Decoding the first two parts gives you:

```text
Header:  {"alg": "HS256", "typ": "JWT"}
Payload: {"sub": "1234567890", "name": "John Doe", "iat": 1516239022}
```

In one look you can see the signing algorithm, who the token is for, and when it was issued. That is usually enough to answer the two questions developers actually ask about a token: is it expired, and is it the token I think it is?

### On the command line

Base64 decoding is built into every system:

```bash
echo "eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ" | base64 -d
```

It works, but it is fiddly. JWTs use the URL-safe alphabet and drop the `=` padding, so GNU `base64 -d` prints the payload and then complains `invalid input`; you also have to split the token into parts by hand. Fine once; annoying the tenth time.

### In the browser

[jwt.io](https://jwt.io) is the reference decoder: paste the token, read the header and payload, and, if you paste the secret, check the signature too. That last part is the one to be careful with. Never paste a production secret into any website, including jwt.io. Decoding is safe; verifying with a real secret is not something to do in a stranger's browser tab.

A client-side decoder gives you the same header and payload without sending the token anywhere, which is the right default for anything that came out of a real system. Decode locally, always; verify signatures on your own machine or server, with the secret kept there.

And remember what decoding does *not* do: it does not verify anything. A decoded token is not a valid token. Anyone can write a payload that says they are an admin. The signature is the only part that proves it, and checking the signature is a separate step from reading the contents.

## Self-hosted, CLI, or in-browser: a quick comparison

| Check | Command line | Well-known browser tool | Client-side browser tool |
|---|---|---|---|
| JSON validation | `jq`, `python -m json.tool`: best for scripts and CI | JSONLint: quick paste-and-check; read how it handles your data first | Runs the parser in your tab; nothing uploaded |
| Regex testing | `python -c` with `re`: fine for one check | Regex101: best explanations and saved tests | Fastest for quick checks against real lines |
| JWT decoding | `base64 -d`: fiddly, manual splitting | jwt.io: the reference, but don't paste real secrets | Decodes locally; still verify signatures yourself |

The pattern is consistent. The command line wins when the check needs to be repeated, scripted, or enforced automatically. A full-featured browser tool wins when you need to understand something deeply. A lightweight client-side tool wins for the quick, everyday check, and it wins on privacy, because your data never leaves your machine.

## Three rules that cover all of it

**Check with real data, not the happy path.** A JSON file with one key, a regex tested against one matching string, a token you already know is valid: none of these prove anything. Bring the broken input, the edge case, the string that should *not* match.

**Keep secrets on your own machine.** API responses, tokens, and production data do not belong on a stranger's server just to get a yes-or-no answer. If a browser tool can do the job locally, use that one. If it cannot, use the command line instead. (The same rule tops our [vibe-coding security checklist](/posts/indie-hacker-vibe-coding-security-checklist/).)

**Know what the tool is actually telling you.** A formatter says the syntax is valid, not that the data is right. A regex tester says the pattern matches, not that the pattern is correct. A JWT decoder says what is inside the token, not that the token is genuine. Each tool answers one question well. Asking it a second question is how bugs ship.

None of these checks needs an install, a subscription, or an account. Pick the tool that fits the moment (terminal for automation, a deep browser tool for understanding, a local in-browser tool for the quick check) and run it against real inputs before the code that depends on it goes anywhere.

---

**About the author:** Yasir Abbas runs [YATools](https://yatools-tan.vercel.app){:rel="nofollow"}, 89 free online tools including a JSON Formatter, Regex Tester and JWT Decoder, with no sign-up and nothing uploaded. He builds the tools he writes about, and tests the examples himself.
