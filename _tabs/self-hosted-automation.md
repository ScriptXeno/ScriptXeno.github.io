---
title: "Self-Hosted Automation (n8n)"
layout: page
permalink: /self-hosted-automation/
author: oceanofanything
description: "Install, compare and extend self-hosted automation: n8n setup guides, n8n vs Zapier vs Make, and AI agent workflows."
icon: fas fa-stream
order: 3
toc: false
---

This hub covers self-hosted automation: installing and running n8n, how it compares with Zapier and Make, and when an autonomous agent such as OpenClaw, or PicoClaw on cheap hardware, fits better than a workflow tool. It is for developers and small business owners who want automations on a server they control instead of paying per task. The posts lean on published pricing and documentation, with dates, because plans and versions in this space changed often in 2026.

## Start here

- [How to Self-Host n8n](/posts/how-to-self-host-n8n-installation-guide/): the current three-container Docker Compose setup, hardware sizing, HTTPS, and the encryption key mistake that breaks every saved credential.
- [n8n vs Zapier vs Make](/posts/n8n-vs-zapier-vs-make-comparison/): pricing, billing units, self-hosting, integration counts and AI agent features, compared as of September 2026.
- [n8n vs OpenClaw vs a Custom Agent](/posts/n8n-vs-openclaw-vs-custom-agent/): when a visual workflow tool, a self-hosted autonomous agent, or a custom build is the right backbone for a small business.
- [n8n's August AI Agent Update](/posts/n8n-ai-agent-node-rebuild-august-2026/): what actually shipped in versions 2.32 to 2.36, and why human-in-the-loop approval is the first thing to turn on.
- [What It Costs to Run OpenClaw](/posts/openclaw-small-business-cost-breakdown/): a monthly budget built from vendor pricing, showing that LLM tokens, not hosting, decide the bill.

## How to choose

- **Self-hosted n8n or n8n Cloud?** A $10 to $20 a month VPS runs n8n with no execution cap, while Cloud plans hard-stop workflows when you pass your monthly limit. The trade is maintenance: self-hosted instances need patching, and n8n had a CVSS 10.0 remote code execution flaw disclosed in January 2026.
- **Compare billing units, not sticker prices.** n8n bills per workflow execution, Zapier per task (each action step), and Make per credit (each module call), so the same multi-step workflow can cost very different amounts on each.
- **Size the server for the job.** Plan 2 to 4 vCPU and 4 to 8 GB of RAM for production; 1 vCPU and 2 GB is for testing. Set `N8N_ENCRYPTION_KEY` before first boot and back it up. Skip queue mode until you are past tens of thousands of executions a month.
- **On a tight hardware budget?** PicoClaw runs on a $10 to $20 SG2002 board. OpenClaw needs a Raspberry Pi 4 or 5 with at least 4 GB of RAM, around $90 to $110 in 2026. The [PicoClaw vs OpenClaw comparison](/posts/picoclaw-vs-openclaw-raspberry-pi-hardware/) covers both.

## All guides in this hub

{% include hub-list.html hub="self-hosted-automation" %}
