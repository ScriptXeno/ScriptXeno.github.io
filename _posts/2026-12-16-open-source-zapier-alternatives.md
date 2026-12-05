---
title: "Open-Source Zapier Alternatives (Dec 2026): 8 Self-Hosted Picks"
description: "The best open-source Zapier alternatives in December 2026: n8n, Activepieces, Windmill, Node-RED and more, with licenses, GitHub data and 10k-task cost math."
author: oceanofanything
date: 2026-12-16 09:00:00 +0530
categories: [Self-Hosting, automation]
tags: [n8n, Zapier, workflow automation, automation tools, self-hosted, open-source, docker, pricing, ai agents, MCP, automation]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-16-open-source-zapier-alternatives-images@main/2026-12-16-open-source-zapier-alternatives.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-16-open-source-zapier-alternatives-images@main/thumb-800w.webp
  alt: "Price bill for 10,000 automation tasks a month: Zapier Pro $129, n8n Cloud Pro €50, a self-hosted Hetzner VPS €17, Make $16"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: self-hosted-automation
---
The best open-source Zapier alternative for most people in December 2026 is Activepieces if you want a real open-source license (MIT for the core) and a Zapier-style builder that non-developers can use, and n8n if you want the biggest ecosystem and don't mind that its license is fair-code, not open source. Developers who think in scripts should look at Windmill, and anyone wiring up devices, MQTT or home automation should look at Node-RED. All four run on one small VPS, which at 10,000 tasks a month costs about a sixth of Zapier Pro.

I checked every license, release and star count on GitHub on December 5, 2026, and read each project's own docs and pricing pages the same day. Prices below are as of December 5, 2026, and they change often. I didn't install these tools for this post; install commands come from the official docs, linked next to each one. More guides on running automation on your own server live in the [self-hosted automation hub](/self-hosted-automation/).

## TL;DR

- Truly open source and Zapier-like: [Activepieces](https://github.com/activepieces/activepieces) (MIT core, 778 integrations it calls "pieces").
- Biggest ecosystem: [n8n](https://github.com/n8n-io/n8n) (213k GitHub stars, "2,000+ integrations"), but its [Sustainable Use License](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) is not an OSI open-source license. Since n8n 3.0 it only ships as Docker.
- For developers: [Windmill](https://github.com/windmill-labs/windmill) (AGPLv3 core) turns Python, TypeScript and other scripts into workflows and internal apps.
- For IoT and event plumbing: [Node-RED](https://github.com/node-red/node-red) (Apache-2.0), with 6,519 community nodes.
- Code-first or data teams: Kestra (YAML), Trigger.dev (TypeScript) and, for batch data pipelines only, Apache Airflow.
- Rough monthly cost at 10,000 tasks: Zapier Pro $129 (billed annually), Make $16, a 4 GB VPS €17 to €20 or $24.

## The open-source Zapier alternatives compared

GitHub data pulled with `gh api` on December 5, 2026. "OSI?" asks whether the main license is approved by the Open Source Initiative. Integration counts are each vendor's own claim, linked in the sections below, and they count different things.

| Tool | License | OSI? | Stars | Latest release | Language | Integrations (vendor claim) | Self-host |
|---|---|---|---|---|---|---|---|
| n8n | Sustainable Use License + paid `.ee.` files | No | 213,148 | n8n@3.4.4, Dec 4, 2026 | TypeScript | 2,000+ | Docker only (3.0+) |
| Activepieces | MIT, except `ee` folders | Core yes | 25,880 | 0.94.0-hotfix.1, Dec 1, 2026 | TypeScript | 778 pieces | Docker, Compose, Helm |
| Windmill | AGPLv3 + proprietary enterprise code | Source yes | 18,987 | v1.899.0, Dec 4, 2026 | Rust | No count published | Docker Compose |
| Node-RED | Apache-2.0 | Yes | 23,934 | 5.0.10, Nov 17, 2026 | JavaScript | 6,519 community nodes | npm or Docker |
| Kestra | Apache-2.0 | Yes | 30,455 | v2.1.0, Dec 1, 2026 | Java | 2,900+ plugins | Docker |
| Sim | Apache-2.0 | Yes | 30,258 | v0.9.74, Dec 5, 2026 | TypeScript | 280+ | Docker Compose via `npx sim-setup` |
| Trigger.dev | Apache-2.0 | Yes | 16,884 | v4.9.3, Dec 4, 2026 | TypeScript | Code-first, no catalog | Docker Compose, Kubernetes |
| Huginn | MIT | Yes | 50,706 | v2026.11.30, Nov 29, 2026 | Ruby | Agent types, no count | Docker |

Zapier, for scale, says it "connects 10670+ apps" on its [app directory](https://zapier.com/apps).

## n8n: the biggest ecosystem, with a license catch

n8n is the default answer on most "Zapier alternative" lists, and the numbers explain why: 213,148 GitHub stars, frequent releases (n8n@3.4.4 shipped December 4, 2026), and an [integrations page](https://n8n.io/integrations/) that claims "2,000+ integrations". It has an AI Agent node, LLM and vector store nodes, and a Model Context Protocol category on that same page.

The license, plainly: n8n is not open source in the OSI sense. Its [LICENSE.md](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) is the Sustainable Use License, which says you may use or modify the software "only for your own internal business purposes or for non-commercial or personal use." n8n itself calls this "fair-code" on its [legal page](https://n8n.io/legal/). Running n8n for your own company is fine. Selling n8n as a hosted service to others, or building a paid product on top of it, needs a commercial deal. Files with `.ee.` in the name are under a separate enterprise license.

From n8n 3.0 the old `npm install n8n` and `npx n8n` route no longer works for new installs. The [one-line setup docs](https://docs.n8n.io/deploy/host-n8n/install-options/one-line-setup) say "From n8n 3.0, n8n is only distributed through Docker" and give this:

```bash
curl -fsSL https://get.n8n.io | sh
```

For production, the docs point you to Docker Compose. My [n8n self-hosting guide](/posts/how-to-self-host-n8n-installation-guide/) walks through that setup, including the encryption key you must back up.

The catch: the free Community edition [lacks](https://docs.n8n.io/hosting/community-edition-features/) SSO, Git-based version control, environments, external secrets and sharing of workflows and credentials, so only the owner and creator can see them. That's fine for one person and painful for a team. The bigger catch is patching: the GitHub Advisory Database lists [21 critical-severity advisories](https://github.com/advisories?query=n8n+severity%3Acritical) for the n8n package published in 2026, many of them remote code execution through nodes like XML, Merge and Git. Popular software gets more scrutiny, so this isn't proof n8n is worse than the rest, but a self-hosted n8n that you don't update is a real risk.

## Activepieces: the most open Zapier clone

[Activepieces](https://github.com/activepieces/activepieces) is the closest thing to Zapier's look and feel that you can self-host under a permissive license. Everything outside its `packages/ee/` and server `ee` directories is MIT. It claims [778 open-source pieces with 7,037 actions](https://www.activepieces.com/pieces).

On AI, Activepieces ships a [built-in MCP server](https://www.activepieces.com/docs/ai/mcp) that "lets AI assistants build flows, manage tables, test automations, and more", so Claude or Cursor can drive it. Its [pricing page](https://www.activepieces.com/pricing) lists "Agents and Chat" among the things you pay for, and the docs don't say which MCP features the free Community edition gets, so check that before you plan around it.

The single-container install from the [Docker docs](https://www.activepieces.com/docs/install/options/docker):

```bash
docker run -d --name activepieces -p 8080:80 --stop-timeout 705 \
  -v ~/.activepieces:/root/.activepieces \
  -e AP_DB_TYPE=PGLITE \
  -e AP_REDIS_TYPE=MEMORY \
  -e AP_FRONTEND_URL="http://localhost:8080" \
  activepieces/activepieces:latest
```

The catch: that one-liner uses an embedded database and an in-memory queue, and the docs say "This setup cannot be upgraded to Enterprise." For anything real, use the Docker Compose setup with PostgreSQL and Redis, which the [install overview](https://www.activepieces.com/docs/install/overview) marks as recommended. SSO starts on the $200/month Team plan, and 778 pieces is a fraction of Zapier's catalog. Releases are still 0.x (0.94.0 on November 25, 2026).

## Windmill: for developers who'd rather write code

[Windmill](https://github.com/windmill-labs/windmill) starts from scripts rather than drag-and-drop boxes. You write code, then chain scripts into flows and small internal apps. It's written in Rust and released v1.899.0 on December 4, 2026.

Its [AI agent steps](https://www.windmill.dev/docs/core_concepts/ai_agents) call OpenAI, Anthropic, Mistral or Gemini models, use your scripts as tools, can require approval before a tool runs, and connect to MCP servers (streamable HTTP only).

Install, per the [self-host docs](https://www.windmill.dev/docs/advanced/self_host):

```bash
curl https://raw.githubusercontent.com/windmill-labs/windmill/main/docker-compose.yml -o docker-compose.yml
curl https://raw.githubusercontent.com/windmill-labs/windmill/main/Caddyfile -o Caddyfile
curl https://raw.githubusercontent.com/windmill-labs/windmill/main/.env -o .env
docker compose up -d
```

The catch: the license is split. Per its [LICENSE](https://github.com/windmill-labs/windmill/blob/main/LICENSE), source built without the `enterprise` flag is AGPLv3, but the prebuilt Community Edition images "also include proprietary and non-public code". That free edition is capped, per the [pricing page](https://www.windmill.dev/pricing): 50 users, 10 with SSO, 3 workspaces, and 100 emails a day for email triggers, though executions are unlimited. And it isn't a Zapier for marketers. If nobody on your team writes code, pick Activepieces or n8n.

## Node-RED: the old reliable for events and devices

[Node-RED](https://github.com/node-red/node-red) is Apache-2.0 and the tool people reach for when the triggers are MQTT messages, sensors, Modbus or Home Assistant rather than SaaS apps. The [flow library](https://flows.nodered.org/) lists 6,519 community nodes. Version 5.0 [shipped June 9, 2026](https://nodered.org/blog/2026/06/09/version-5-0-released) with a redesigned editor and dark theme.

Install, per the [Docker guide](https://nodered.org/docs/getting-started/docker):

```bash
docker run -it -p 1880:1880 -v node_red_data:/data --name mynodered nodered/node-red
```

Or `sudo npm install -g node-red`, per the [local install docs](https://nodered.org/docs/getting-started/local).

The catch: Node-RED 5.0 needs Node.js 22.9.0 or later and dropped 32-bit ARM images, so a Raspberry Pi 3B or older is out. The 5.0 release post mentions no AI features; you call LLM APIs yourself from HTTP request or function nodes, or find a community node. Connectors for SaaS apps come from the community library, not the core project, so quality varies from node to node.

## Kestra: YAML orchestration that also does business workflows

[Kestra](https://github.com/kestra-io/kestra) describes itself as "the open-source control plane for workflows across data, infrastructure, business processes and AI agents." You write flows in YAML, version them in Git, and run any language. The [plugin catalog](https://kestra.io/plugins) claims "2,900+ plugins" and includes Agent tasks built on LangChain4j that can call tools, use memory and talk to remote agents over the A2A protocol.

Install, per the [quickstart](https://kestra.io/docs/getting-started/quickstart):

```bash
docker run --pull=always --rm -it -p 8080:8080 --user=root \
  --name kestra \
  -v kestra_data:/app/storage \
  -v kestra_db:/app/data \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v /tmp:/tmp \
  kestra/kestra:latest-slim server local
```

The catch: that quickstart runs as root and mounts the Docker socket, which is effectively root on the host. Fine on a laptop, not on a public VPS. Kestra is also more platform-engineering than Zapier: great for a team that already writes YAML, overkill for "new Typeform entry, add a row to Sheets."

## Trigger.dev: durable background jobs in TypeScript

[Trigger.dev](https://github.com/triggerdotdev/trigger.dev) (Apache-2.0) bills itself as a way to "build and deploy durable AI agents and workflows." You write tasks in TypeScript and Trigger.dev runs them as durable background jobs. It suits a SaaS team that wants Zapier-like reliability inside its own product rather than a separate tool.

Self-hosting, per the [self-hosting overview](https://trigger.dev/docs/self-hosting/overview), splits into a webapp (dashboard, Postgres, Redis) and workers, with separate guides for Docker Compose and Kubernetes.

The catch: the self-hosted version is "functionally the same as Trigger.dev Cloud with some exceptions": no warm starts, no auto-scaling, no checkpoints. Version 3 is end of life, and releases after 4.5.0 reject v3 tasks.

## Sim: the 2026 entrant built around AI agents

[Sim](https://github.com/simstudioai/sim) is the newcomer with real traction: the repo was created in January 2025 and passed 30,000 stars by December 2026. It's Apache-2.0, ships almost daily (v0.9.74 on December 5, 2026), and claims "280+ integrations (5,800+ actions, 530+ triggers)". Where n8n added AI to a workflow tool, Sim is an agent builder first, with knowledge bases, tables and an MCP server for clients like Claude.

Install, per the [self-hosting docs](https://docs.sim.ai/self-hosting) (needs Node.js 20+, Docker and Docker Compose 2.24.0+):

```bash
npx sim-setup
```

The catch: it's heavy. The docs suggest 2 cores and 12 GiB of RAM just for evaluation, and 4 cores with 16 GiB for a team, so the cheap-VPS math below doesn't apply. It's also pre-1.0.

## Huginn: the IFTTT-style veteran

[Huginn](https://github.com/huginn/huginn) (MIT, Ruby, 50,706 stars) is "a system for building agents that perform automated tasks for you online." Agents watch websites, RSS feeds, IMAP inboxes and webhooks, then pass events to other agents that email you, post to chat or move files. Its README says it can summarize, classify and translate text with OpenAI-compatible APIs.

Install, per the [Docker docs](https://github.com/huginn/huginn/blob/master/doc/docker/install.md):

```bash
docker run -it -p 3000:3000 ghcr.io/huginn/huginn
```

The catch: it's a personal monitoring tool more than a business automation platform. Its agents cover scraping, feeds, email, chat and file storage, not CRMs, and without `SEED_USERNAME` and `SEED_PASSWORD` set, the admin password is printed once in the container log.

## What I left out, and why

- **Apache Airflow** (Apache-2.0, 47,846 stars, 3.4.0 on November 6, 2026). It's a scheduler for batch data pipelines, and its [own docs](https://airflow.apache.org/docs/apache-airflow/stable/index.html) say "If you prefer clicking over coding, Airflow might not be the best fit." Use it for ETL, not for "new lead, send Slack message."
- **Pipedream.** Its component registry is public on GitHub, but under the [Pipedream Source Available License](https://github.com/PipedreamHQ/pipedream/blob/master/LICENSE), which excludes commercial competing services, and the components run on Pipedream's platform, not your server. Workday [agreed to acquire Pipedream](https://newsroom.workday.com/2025-11-19-Workday-Signs-Definitive-Agreement-to-Acquire-Pipedream) in November 2025, citing "more than 3,000 pre-built connectors."
- **Automatisch** (AGPL-3.0, 14,041 stars). The repo still calls itself "The open source Zapier alternative" but its latest release is v0.15.0 from August 8, 2025 and the last commit I found on the main branch is from January 15, 2026. I wouldn't start anything new on it.
- **Flowise.** The repo was archived on GitHub; its last release was flowise@3.1.4 on July 29, 2026. Workday's Pipedream announcement names Flowise as an earlier acquisition.

## Zapier features you'll miss

Self-hosting saves money, but be honest with yourself about what you give up:

- App coverage: 10,670+ apps on Zapier versus 2,000+ claimed by n8n and 778 pieces on Activepieces. If your stack includes niche SaaS tools, check each one before you migrate. You'll write some HTTP request steps by hand.
- Someone else's pager: Zapier runs the servers, the queue and the upgrades. On your own VPS, an outage at 3am, a full disk or a critical CVE is yours.
- Connections that keep working: When a vendor changes its API or OAuth flow, Zapier's team updates the app. With self-hosted tools you wait for a community fix or patch the connector yourself.
- AI and MCP on every plan: Zapier's [pricing page](https://zapier.com/pricing) includes Zapier Agents and Zapier MCP on all plans, Free included. MCP tool calls are free until January 5, 2027, then cost one task each.
- Tables and admin controls: Zapier Tables is on every plan (100,000 records on Pro), and Zapier has an Admin Center for members, workspaces and app policies. The open-source tools above put SSO and similar team controls in paid tiers.
- Soft limits: Zapier's pay-per-task option keeps workflows running past your quota at 1.25 times your rate on annual plans (2.5 times on monthly), up to 3 times your subscription.

## What 10,000 tasks a month costs

A Zapier task is one successful action step; triggers and filters are free, per Zapier's [task usage help page](https://help.zapier.com/hc/en-us/articles/8496196837261-How-is-task-usage-measured-in-Zapier). Make counts credits, roughly one per module, and some AI features use more. n8n Cloud counts whole workflow runs. So "10,000 tasks" isn't the same workload everywhere. Treat this as a rough guide, priced on December 5, 2026:

| Option | What 10k tasks gets you | Monthly cost | Source |
|---|---|---|---|
| Zapier Pro | 10,000 tasks | $129 billed annually, $193.50 monthly | [zapier.com/pricing](https://zapier.com/pricing) |
| Zapier Team | 10,000 tasks, team features | $169 billed annually, $253.50 monthly | [zapier.com/pricing](https://zapier.com/pricing) |
| Make Plan | 10,000 credits | $16 billed annually, $18.82 monthly | [make.com/en/pricing](https://www.make.com/en/pricing) |
| n8n Cloud Pro | 10,000 workflow executions | €50 billed annually | [n8n.io/pricing](https://n8n.io/pricing/) |
| Hetzner CPX22 + any tool above | 2 vCPU, 4 GB RAM, 80 GB NVMe, no task cap | €16.99 (Helsinki) to €19.99 (Nuremberg), excl. VAT | [hetzner.com](https://www.hetzner.com/cloud/regular-performance/) |
| DigitalOcean Basic Droplet | 2 vCPU, 4 GiB RAM, 80 GiB SSD | $24 | [digitalocean.com](https://www.digitalocean.com/pricing/droplets) |

Two things the table hides. First, Hetzner's US locations cost more: a 3 vCPU, 4 GB CPX21 in Ashburn or Hillsboro is €32.49 a month. Second, the server is the cheap part. Backups, a domain, monitoring and an hour or two a month of updates are real costs. Even so, at 10,000 tasks a self-hosted Activepieces or n8n box costs about a sixth of Zapier Pro billed annually, and the gap widens as volume grows because the VPS price doesn't move. Make is the cheapest hosted option at this volume, which is why it shows up in my [n8n vs Zapier vs Make comparison](/posts/n8n-vs-zapier-vs-make-comparison/).

## How I'd choose

- You want Zapier minus the bill, with a real open-source license: Activepieces on Docker Compose with Postgres.
- You want the most integrations and tutorials, for internal use: n8n. Read the license once, then keep it updated.
- Your team writes code and wants internal tools too: Windmill.
- Your triggers are devices, MQTT or Home Assistant: Node-RED.
- You already run data pipelines from Git and want one orchestrator: Kestra. Pure batch ETL: Airflow.
- You're building background jobs or agents into your own app: Trigger.dev.
- You're building AI agents first, workflows second, and have RAM to spare: Sim. If you're weighing a workflow tool against a fully autonomous agent, see [n8n vs OpenClaw vs a custom agent](/posts/n8n-vs-openclaw-vs-custom-agent/).
- You just want alerts when a web page changes: Huginn.

## Security checklist before you expose any of these

- Put the UI behind HTTPS and a reverse proxy, and don't expose the admin port directly. Usually only webhook paths need to be public.
- Change default credentials on first boot. Windmill's first login uses `changeme`, and Huginn prints a generated admin password to its log.
- Don't copy quickstarts to production. Kestra's mounts the Docker socket as root; Activepieces' one-liner uses an embedded database you can't migrate to Enterprise.
- Subscribe to the project's GitHub security advisories and update on a schedule. For n8n, that means weekly at least, given 2026's advisory count.
- Back up the database and any encryption key together. Restoring one without the other loses every saved credential.

## FAQ

### Is n8n really open source?

No, not by the OSI definition. n8n uses the Sustainable Use License, which it calls fair-code. The source is public and self-hosting is free for internal business, personal or non-commercial use, but you can't resell n8n as a service without a commercial license. Activepieces (MIT core), Node-RED, Kestra, Sim and Trigger.dev (Apache-2.0) are OSI-licensed.

### What is the best free alternative to Zapier?

For a Zapier-style builder that's free to self-host, Activepieces or n8n's Community edition. Both run on a 4 GB VPS for about €17 to $24 a month with no task cap. If you don't want to run a server, Make's free plan gives 1,000 credits a month.

### Can I self-host Zapier?

No. Zapier is cloud-only, with plans from a 100-task free tier to Enterprise. To keep your workflows and data on your own server, you need one of the tools above.

### Is Activepieces better than n8n?

It depends on what matters to you. Activepieces has the more permissive license (MIT core) and a simpler builder. n8n has far more stars, integrations and community tutorials, plus mature AI agent nodes. For a solo developer automating their own business, n8n's license isn't a problem. For an agency that wants to embed or resell automation, Activepieces' license is easier to live with.

### How much RAM does a self-hosted Zapier alternative need?

For n8n, Activepieces or Node-RED, a 2 vCPU, 4 GB server is a sensible start for small teams. Sim is the outlier: its docs suggest 12 GiB of RAM just to evaluate it.

### Is Node-RED a good Zapier alternative?

For devices, MQTT and home or industrial automation, yes, and it's fully Apache-2.0. For SaaS-to-SaaS workflows like CRM to spreadsheet to email, its community connectors are thinner than n8n's or Activepieces', so you'll write more HTTP requests yourself.

Pick one, run it for a month next to your Zapier account, and move the expensive Zaps first.
