---
title: "OpenClaw Security: Risky Defaults, a Safe Config and What to Do If It's Hacked"
description: "Which OpenClaw settings are open by default, a locked-down config to paste, how to spot trouble, and the steps to take if your install is compromised."
author: oceanofanything
date: 2026-02-19
categories: [AI Agents, Artificial Intelligence, cybersecurity]
tags: [OpenClaw, AI safety, cybersecurity, ai agents]
hub: self-hosted-automation
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-02-19-why-openclaw-is-dengerous-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-02-19-why-openclaw-is-dengerous-images@main/cover-v2-800w.webp
  alt: "Danger sign with a claw holding a key: OpenClaw holds your keys, lock it down first"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---

> **In short:** OpenClaw keeps strangers out by default, but it doesn't limit what the assistant itself can do. The sandbox is off, and commands run without asking you. Paste the config below, run `openclaw security audit`, and give the assistant its own accounts. If you think it has been hacked, stop the Gateway first, then change every key it could reach.
{: .prompt-tip }

This guide covers the settings. For what OpenClaw is and what its 723 published security advisories show, read [What Is OpenClaw?](/posts/openclaw-ai-agent-automates-everything-for-free/)

## What can go wrong

OpenClaw can run commands, read files, use a browser and send messages as you. The project's own [threat model](https://docs.openclaw.ai/gateway/security/trust-model) says most failures aren't clever exploits. Someone messages the bot, and the bot does what they ask. These four have all happened:

- **An email gave away a private key.** The head of Archestra.AI sent an email with hidden instructions to an inbox that OpenClaw was connected to, then asked the bot to check the mail. It handed over a private key from the computer, [Kaspersky reports](https://www.kaspersky.com/blog/openclaw-vulnerabilities-exposed/55263/).
- **Installs were left open to the internet.** In late January 2026 a researcher found nearly a thousand that anyone could reach without a password, according to the same Kaspersky article. Another researcher reportedly got into some and found API keys, bot tokens and chat histories.
- **One click could take over a private install.** [CVE-2026-25253](https://github.com/advisories/GHSA-g8p2-7wf7-98mq) let a malicious link steal the Gateway's access token. It worked even when the Gateway only listened on your own computer, because your browser made the connection. Version 2026.1.29 fixed it.
- **Add-ons carried malware.** Koi Security documented 341 malicious skills on ClawHub, the add-on site. Between February and May 2026, [Palo Alto Networks' Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) found five more that hadn't been blocked, two of which installed password stealers on Macs.

An update fixes the third one. The other three depend on your settings and on what you connect.

## What OpenClaw allows out of the box

I read the security docs that ship with version 2026.12.18, released on 22 December 2026. These are the defaults that matter most:

| Setting | Default | What it means for you |
|---|---|---|
| Who can reach the Gateway | Only your own computer | Good. In a container it listens on every network interface instead |
| Who can message it | Strangers get a pairing code and are ignored until you approve them | Good |
| Tools it can use | All of them | Setup picks the "full" profile unless you've set another one |
| Sandbox | Off | Commands run directly on your computer |
| Approval before running a command | None | It won't ask first |
| Reading other agents' sessions | Allowed | One agent can read another agent's chats |
| Sending messages to other apps | Allowed | A request from one app can send a message in another |

Sources: [network exposure](https://docs.openclaw.ai/gateway/security/network-exposure), [access control](https://docs.openclaw.ai/gateway/security/access-control), [sandboxing](https://docs.openclaw.ai/gateway/sandboxing), [trust model](https://docs.openclaw.ai/gateway/security/trust-model), [tool profiles](https://docs.openclaw.ai/gateway/config-tools/tool-policy) and [tool permissions](https://docs.openclaw.ai/gateway/security/tool-permissions).

The first two rows control who gets in. The last five decide how much damage is possible once a bad instruction does get in, and all five are open. OpenClaw says this is intended for one trusted person using their own assistant. It stops being a good fit as soon as the assistant reads email, web pages or group chats.

## A locked-down config to start from

This is based on the [hardened baseline](https://docs.openclaw.ai/gateway/security/hardened-baseline) in OpenClaw's docs, with the sandbox and cross-app settings from two other pages of the same docs added. I haven't run this exact combination, so run the audit after you paste it. It goes in `~/.openclaw/openclaw.json`:

```json5
{
  gateway: {
    mode: "local",
    bind: "loopback",
    auth: { mode: "token", token: "replace-with-a-long-random-token" },
  },
  session: { dmScope: "per-channel-peer" },
  agents: {
    defaults: { sandbox: { mode: "all" } },
  },
  tools: {
    profile: "messaging",
    deny: ["group:automation", "group:runtime", "group:fs", "sessions_spawn", "sessions_send"],
    fs: { workspaceOnly: true },
    exec: { security: "deny", ask: "always" },
    elevated: { enabled: false },
    sessions: { visibility: "agent" },
    agentToAgent: { enabled: false },
    message: { crossContext: { allowWithinProvider: false, allowAcrossProviders: false } },
  },
  channels: {
    whatsapp: { dmPolicy: "pairing", groups: { "*": { requireMention: true } } },
  },
}
```

- **It's strict on purpose.** The assistant can chat, but it can't run commands or touch files. Open one thing at a time, when a task needs it.
- **If it needs to run commands**, add `alsoAllow: ["exec"]` under `tools`, take `group:runtime` out of the `deny` list, set `security` to `"allowlist"`, and keep `ask: "always"`. The "messaging" profile leaves commands out, so changing the `deny` list alone won't do it.
- **The sandbox needs Docker** unless you choose another backend. With Docker installed, `openclaw doctor --fix` builds the image it uses.
- **Using Telegram or another app?** Give it the same `dmPolicy` and `requireMention` settings as WhatsApp here.

## Six habits the config can't replace

1. **Run it somewhere that holds nothing important.** Sophos says OpenClaw is only safe in ["a disposable sandbox with no access to sensitive data"](https://www.sophos.com/en-us/blog/the-openclaw-experiment-is-a-warning-shot-for-enterprise-ai-security). A spare laptop, a small server or a separate user account all help.
2. **Give it its own accounts.** Its own email address, its own phone number for WhatsApp or Signal, and its own browser profile. If you let it use your [everyday browser profile](https://docs.openclaw.ai/gateway/security/browser-control), it can reach every site you're signed in to.
3. **Don't open the Gateway to the internet.** To reach it from elsewhere, OpenClaw's docs suggest an [SSH tunnel or Tailscale Serve](https://docs.openclaw.ai/gateway/security/exposure-runbook).
4. **Use a strong model for anything that reads outside content.** The docs warn that [smaller and older models are easier to trick](https://docs.openclaw.ai/gateway/security/prompt-injection). A strong model lowers the risk but doesn't remove it.
5. **Read a skill before you install it.** Treat it as a program, because it is one. `openclaw skills verify @owner/name --card` shows what ClawHub knows about it. My [list of checked skills](/posts/best-openclaw-agentskills-small-business-security-checked/) explains what to look for.
6. **One Gateway per group of people who trust each other.** Everyone who can message the assistant can use everything it's allowed to do. OpenClaw doesn't support sharing one Gateway between people who don't trust each other.

## Check your setup

```shell
openclaw security audit          # checks your settings
openclaw security audit --deep   # also tests the running Gateway and scans skills and plugins
openclaw security audit --fix    # repairs the simple problems
```

`--fix` is limited. It closes open group chats and tightens file permissions, and leaves the rest to you. Run the audit after every settings change, and deal with the findings in [the order the docs give](https://docs.openclaw.ai/gateway/security/running-the-audit):

1. Chats that anyone can join, combined with powerful tools
2. A Gateway that others on the network or internet can reach
3. Browser control that can be reached remotely
4. Files that other users on the computer can read
5. Plugins you didn't choose to trust

If a result isn't clear, look up its ID in the [list of checks](https://docs.openclaw.ai/gateway/security/audit-checks), which says why it matters and which setting fixes it.

## Signs that something is wrong

- **Devices you don't recognise.** Run `openclaw devices list` and `openclaw nodes list`.
- **Pairing requests from strangers.** Run `openclaw pairing list whatsapp`, or use the name of your own app.
- **Settings that changed without you.** Look at `gateway.bind`, `gateway.auth`, the chat policies and the plugin list.
- **Messages or scheduled jobs you didn't ask for.** Check the Sent folder of each connected account too.
- **A jump in your model bill.** Someone else may be using your key.

`openclaw logs` shows recent activity. Don't share the log files as they are, because they can contain private details. `openclaw status --all` gives a version with the secrets removed.

## If you think it has been hacked

This follows OpenClaw's own [incident steps](https://docs.openclaw.ai/gateway/security/operator-incident-response), in order:

1. **Stop it.** Quit the Mac app or end the `openclaw gateway` process.
2. **Close the doors.** Set `gateway.bind` to `"loopback"`, set the chat policies to `"disabled"`, and remove any `"*"` from your allowlists.
3. **Change every secret it could reach.** Start with the Gateway token. Then do the model API keys, the chat app tokens, and the passwords of any account it was signed in to. The [storage page](https://docs.openclaw.ai/gateway/security/secrets-and-storage) lists where they're kept.
4. **Remove unknown devices** with `openclaw devices remove <deviceId>`. Changing the Gateway token doesn't disconnect every paired device.
5. **Find out what happened.** Read the logs and the affected chat, and look for the message or page that started it.
6. **Run `openclaw security audit --deep`** and fix every critical finding before you switch it back on.

If a skill or plugin ran malware on the computer, these steps aren't enough. Wipe the machine and reinstall it, and change the passwords from a different device.

## FAQ

### Is OpenClaw safe to use?

It can be reasonably safe on a separate machine, with the sandbox on, few permissions and its own accounts. It isn't safe on your main computer with everything connected and the default tool settings.

### Is OpenClaw safe if it only runs on my own computer?

Safer, but not safe by itself. The one-click flaw above worked on local installs, and a bad email or web page reaches a local assistant just as easily.

### Can a prompt injection be patched?

Not fully. OpenClaw's [security policy](https://github.com/openclaw/openclaw/blob/main/SECURITY.md) says to assume that content can manipulate the model, and doesn't count prompt injection alone as a vulnerability. That's why limiting what the assistant can do matters more than trying to block every bad message.

### Does the sandbox make OpenClaw safe?

It protects the computer it runs on. It doesn't protect the accounts you connect: an assistant that can send your email can still be tricked into sending it.

### Should a business use OpenClaw?

Only with a dedicated machine, dedicated accounts and someone in charge of updates. Keep it away from customer data. For work that follows the same steps every time, [a workflow tool is easier to control](/posts/n8n-vs-openclaw-vs-custom-agent/).

## How I checked this

I read OpenClaw's security documentation at the 2026.12.18 release tag on 23 December 2026, and took the defaults, commands and steps from there. Incident details come from the Kaspersky, Unit 42 and Sophos articles linked above and from GitHub's advisory database. The 341 figure is Koi Security's count, as cited by Unit 42. Defaults can change between releases, so trust the audit on your own install over any table, this one included.
